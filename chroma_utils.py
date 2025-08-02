import os
from typing import List

from langchain_community.document_loaders import (Docx2txtLoader, PyPDFLoader,
                                                    TextLoader, UnstructuredHTMLLoader)
from langchain_community.embeddings import HuggingFaceEmbeddings
from langchain_chroma import Chroma
from langchain_core.documents import Document
from langchain_text_splitters import RecursiveCharacterTextSplitter

# --- Constants ---
CHROMA_DB_PATH = "./chroma_db"
EMBEDDING_MODEL_NAME = "all-MiniLM-L6-v2"

# --- Initialization ---
text_splitter = RecursiveCharacterTextSplitter(
    chunk_size=1000, 
    chunk_overlap=200, 
    length_function=len
)
embedding_function = HuggingFaceEmbeddings(model_name=EMBEDDING_MODEL_NAME)
vectorstore = Chroma(
    persist_directory=CHROMA_DB_PATH, 
    embedding_function=embedding_function
)

# --- Functions ---
def load_and_split_document(file_path: str) -> List[Document]:
    """Loads a document and splits it into chunks based on its file type."""
    file_ext = os.path.splitext(file_path)[1].lower()
    
    loader_map = {
        '.pdf': PyPDFLoader,
        '.docx': Docx2txtLoader,
        '.html': UnstructuredHTMLLoader,
        '.txt': TextLoader,
    }

    if file_ext not in loader_map:
        raise ValueError(f"Unsupported file type: {file_path}")

    loader = loader_map[file_ext](file_path)
    documents = loader.load()
    return text_splitter.split_documents(documents)

def index_document_to_chroma(file_path: str, file_id: int) -> bool:
    """Indexes a document's content into the Chroma vector store."""
    try:
        splits = load_and_split_document(file_path)

        # Add the database file_id to the metadata of each chunk
        for split in splits:
            split.metadata['file_id'] = file_id

        vectorstore.add_documents(splits)
        return True
    except Exception as e:
        print(f"Error indexing document: {e}")
        return False

def delete_doc_from_chroma(file_id: int) -> bool:
    """Deletes all document chunks associated with a file_id from Chroma."""
    try:
        # Note: The way to delete by metadata can be version-specific in Chroma.
        # This approach uses the collection object directly for robustness.
        vectorstore._collection.delete(where={"file_id": file_id})
        print(f"Deleted all documents with file_id {file_id} from Chroma.")
        return True
    except Exception as e:
        print(f"Error deleting document with file_id {file_id} from Chroma: {str(e)}")
        return False