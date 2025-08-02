import requests
import streamlit as st

# Define the base URL of your FastAPI application
BASE_URL = "http://localhost:8000"

def get_api_response(question: str, session_id: str, model: str):
    """Sends a chat query to the FastAPI backend and gets a response."""
    headers = {'accept': 'application/json', 'Content-Type': 'application/json'}
    data = {"question": question, "model": model}
    if session_id:
        data["session_id"] = session_id

    try:
        response = requests.post(f"{BASE_URL}/chat", headers=headers, json=data)
        if response.status_code == 200:
            return response.json()
        else:
            st.error(f"API Error: {response.status_code} - {response.text}")
            return None
    except requests.exceptions.RequestException as e:
        st.error(f"Connection Error: {e}")
        return None

def upload_document(file):
    """Uploads a document to the FastAPI backend."""
    try:
        files = {"file": (file.name, file, file.type)}
        response = requests.post(f"{BASE_URL}/upload-doc", files=files)
        if response.status_code == 200:
            return response.json()
        else:
            st.error(f"File Upload Failed: {response.status_code} - {response.text}")
            return None
    except requests.exceptions.RequestException as e:
        st.error(f"Connection Error while uploading: {e}")
        return None

def list_documents():
    """Retrieves the list of uploaded documents from the backend."""
    try:
        response = requests.get(f"{BASE_URL}/list-docs")
        if response.status_code == 200:
            return response.json()
        else:
            st.error(f"Failed to fetch document list: {response.status_code} - {response.text}")
            return []
    except requests.exceptions.RequestException as e:
        st.error(f"Connection Error while fetching documents: {e}")
        return []

def delete_document(file_id: int):
    """Sends a request to delete a specific document."""
    headers = {'accept': 'application/json', 'Content-Type': 'application/json'}
    data = {"file_id": file_id}

    try:
        response = requests.post(f"{BASE_URL}/delete-doc", headers=headers, json=data)
        if response.status_code == 200:
            return response.json()
        else:
            st.error(f"Failed to delete document: {response.status_code} - {response.text}")
            return None
    except requests.exceptions.RequestException as e:
        st.error(f"Connection Error while deleting document: {e}")
        return None