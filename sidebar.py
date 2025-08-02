import streamlit as st
from api_utils import upload_document, list_documents, delete_document
from pydantic_models import ModelName

def display_sidebar():
    """Displays the sidebar with model selection and document management."""
    
    # --- Model Selection ---
    model_options = [model.value for model in ModelName]
    st.sidebar.selectbox("Select Model", options=model_options, key="model")

    st.sidebar.divider()

    # --- New Chat Button (ADD THIS SECTION) ---
    if st.sidebar.button("New Chat"):
        st.session_state.messages = []
        st.session_state.session_id = None
        st.rerun()
    
    st.sidebar.divider()

    # --- Document Upload ---
    st.sidebar.header("Upload a Document")
    uploaded_file = st.sidebar.file_uploader(
        "Choose a file", 
        type=["pdf", "docx", "html", "txt"]
    )
    if uploaded_file and st.sidebar.button("Upload"):
        with st.spinner("Uploading and indexing document..."):
            upload_response = upload_document(uploaded_file)
            if upload_response:
                st.sidebar.success(f"File uploaded successfully. File ID: {upload_response['file_id']}")
                st.session_state.documents = list_documents()

    st.sidebar.divider()

    # --- Document Management ---
    st.sidebar.header("Uploaded Documents")
    
    if st.sidebar.button("Refresh Document List"):
        st.session_state.documents = list_documents()

    if "documents" not in st.session_state:
        st.session_state.documents = list_documents()

    if st.session_state.documents:
        doc_options = {f"{doc['filename']} (ID: {doc['id']})": doc['id'] for doc in st.session_state.documents}
        
        if doc_options:
            selected_doc_label = st.sidebar.selectbox(
                "Select a document to delete", 
                options=list(doc_options.keys())
            )
            selected_file_id = doc_options[selected_doc_label]

            if st.sidebar.button("Delete Selected Document"):
                with st.spinner("Deleting document..."):
                    delete_response = delete_document(selected_file_id)
                    if delete_response:
                        st.sidebar.success("Document deleted successfully.")
                        st.session_state.documents = list_documents()
        else:
            st.sidebar.info("No documents available to delete.")
    else:
        st.sidebar.info("No documents uploaded yet.")