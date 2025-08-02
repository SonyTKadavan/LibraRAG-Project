import os
import shutil
import uuid
import logging

from fastapi import FastAPI, File, HTTPException, UploadFile
from pydantic_models import (DeleteFileRequest, DocumentInfo, QueryInput,
                             QueryResponse)

# Import our utility functions from the other files
from chroma_utils import delete_doc_from_chroma, index_document_to_chroma
from db_utils import (delete_document_record, get_all_documents,
                      get_chat_history, insert_application_logs,
                      insert_document_record)
from langchain_utils import get_rag_chain

# --- API & Services Configuration ---
# Paste your actual keys here
# --- API & Services Configuration ---
# Paste your actual keys here for local testing, but use placeholders for GitHub
os.environ["OPENAI_API_KEY"] = "YOUR_TOGETHER_AI_API_KEY_HERE"
os.environ["LANGCHAIN_API_KEY"] = "YOUR_LANGSMITH_API_KEY_HERE"

# ... rest of the configuration

# This URL tells the code to use Together AI's servers
os.environ["OPENAI_API_BASE"] = "https://api.together.xyz/v1"

# These are for LangSmith tracing
os.environ["LANGCHAIN_TRACING_V2"] = "true"
os.environ["LANGCHAIN_PROJECT"] = "LibraRAG"


# --- Application Setup ---

# Set up basic logging to a file named 'app.log'
logging.basicConfig(filename='app.log', level=logging.INFO)

# Initialize FastAPI app
app = FastAPI(title="LibraRAG API", description="API for a Retrieval-Augmented Generation system.")


# --- API Endpoints ---

@app.post("/chat", response_model=QueryResponse)
def chat(query_input: QueryInput):
    """
    Handles chat interactions, processes queries using the RAG system,
    and logs the conversation.
    """
    session_id = query_input.session_id or str(uuid.uuid4())
    logging.info(f"Session ID: {session_id}, User Query: {query_input.question}, Model: {query_input.model.value}")

    # Retrieve chat history and create the RAG chain
    chat_history = get_chat_history(session_id)
    rag_chain = get_rag_chain(query_input.model.value)
    
    # Invoke the RAG chain to get an answer
    answer = rag_chain.invoke({
        "input": query_input.question,
        "chat_history": chat_history
    })['answer']

    # Log the interaction to the database
    insert_application_logs(session_id, query_input.question, answer, query_input.model.value)
    logging.info(f"Session ID: {session_id}, AI Response: {answer}")
    
    return QueryResponse(answer=answer, session_id=session_id, model=query_input.model)


@app.post("/upload-doc")
def upload_and_index_document(file: UploadFile = File(...)):
    """
    Handles document uploads, indexes them in Chroma, and updates the database.
    """
    allowed_extensions = ['.pdf', '.docx', '.html', '.txt']
    file_extension = os.path.splitext(file.filename)[1].lower()

    if file_extension not in allowed_extensions:
        raise HTTPException(status_code=400, detail=f"Unsupported file type. Allowed types are: {', '.join(allowed_extensions)}")

    temp_file_path = f"temp_{file.filename}"

    try:
        # Save the uploaded file temporarily
        with open(temp_file_path, "wb") as buffer:
            shutil.copyfileobj(file.file, buffer)

        # Record the document in the database and get its ID
        file_id = insert_document_record(file.filename)
        
        # Index the document content in the Chroma vector store
        success = index_document_to_chroma(temp_file_path, file_id)

        if success:
            return {"message": f"File '{file.filename}' has been successfully uploaded and indexed.", "file_id": file_id}
        else:
            # If indexing fails, roll back the database record
            delete_document_record(file_id)
            raise HTTPException(status_code=500, detail=f"Failed to index '{file.filename}'.")
    finally:
        # Clean up the temporary file
        if os.path.exists(temp_file_path):
            os.remove(temp_file_path)


@app.get("/list-docs", response_model=list[DocumentInfo])
def list_documents():
    """Returns a list of all indexed documents."""
    return get_all_documents()


@app.post("/delete-doc")
def delete_document(request: DeleteFileRequest):
    """Deletes a document from the Chroma vector store and the database."""
    # Delete from Chroma first
    chroma_delete_success = delete_doc_from_chroma(request.file_id)

    if chroma_delete_success:
        # Then delete from the database
        db_delete_success = delete_document_record(request.file_id)
        if db_delete_success:
            return {"message": f"Successfully deleted document with file_id {request.file_id}."}
        else:
            # This case (deleted from Chroma but not DB) should be handled with care in a real system
            return {"error": f"Deleted from vector store but failed to delete from the database. File ID: {request.file_id}"}
    else:
        return {"error": f"Failed to delete document with file_id {request.file_id} from the vector store."}