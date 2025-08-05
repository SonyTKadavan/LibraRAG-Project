# LibraRAG: A Conversational RAG Chatbot

![LibraRAG GIF](placeholder.png)
*(Suggestion: Replace `placeholder.png` with a real screenshot of your application)*

This project is a fully functional, production-style conversational AI chatbot built for a 3rd-semester MCA Mini Project. The application, named LibraRAG, allows users to upload their documents and ask questions based on the content, using a Retrieval-Augmented Generation (RAG) architecture. It transforms a static set of documents into an interactive, searchable knowledge base.

## Key Features

* **Conversational Chat**: The system supports conversational history, allowing for natural follow-up questions by reformulating queries based on context.
* **Document Management**: Users can upload new documents (`.pdf`, `.docx`, `.txt`), view the current list, and delete them through a user-friendly interface.
* **Full-Stack Architecture**: Built with a separate FastAPI backend for the AI logic and a Streamlit frontend for interaction.
* **Free & Open-Source Core**: Utilizes free, open-source models like Llama 3 and Hugging Face embeddings, making it cost-effective and accessible.
* **New Chat Functionality**: A "New Chat" button allows users to clear the conversation history and start a fresh session, as specified in the project requirements.

## Technology Stack

The technology stack was carefully chosen to be modern, scalable, and cost-effective.

* **Backend**: FastAPI, LangChain, Uvicorn
* **Frontend**: Streamlit
* **LLM**: `meta-llama/Llama-3-8b-chat-hf` (via Together AI)
* **Embedding Model**: `all-MiniLM-L6-v2` (via Hugging Face)
* **Vector Store**: ChromaDB (Persistent local storage)
* **History Logging**: SQLite

## Architecture Overview

The application follows a professional client-server model:

1.  **FastAPI Backend**: A robust backend API handles all the heavy lifting. This includes the RAG chain logic, document processing, embedding generation, and all interactions with the ChromaDB vector store and SQLite database.
2.  **Streamlit Frontend**: A separate, lightweight frontend application provides the user interface. It communicates with the backend via HTTP requests to send user queries, upload files, and display results.

This separation of concerns makes the application modular, scalable, and easier to maintain.

## Setup and Local Installation

To run this project locally, please follow these steps:

1.  **Clone the repository:**
    ```bash
    git clone [Your GitHub Repository URL]
    cd [Your-Repo-Name]
    ```

2.  **Install dependencies:**
    Make sure you have Python 3.8+ installed. Then, install all required packages.
    ```bash
    pip install -r requirements.txt
    ```

3.  **Set up API Keys:**
    You will need to provide API keys for the Together AI and LangSmith services. In the `main.py` file, find the "API & Services Configuration" section and replace the placeholders with your actual keys.
    * `OPENAI_API_KEY`: Your key from Together AI.
    * `LANGCHAIN_API_KEY`: Your key from LangSmith.

4.  **Run the Backend API:**
    Open a terminal and run the FastAPI server:
    ```bash
    uvicorn main:app --reload
    ```
    The API will be running at `http://127.0.0.1:8000`.

5.  **Run the Frontend Interface:**
    Open a **second** terminal and run the Streamlit app:
    ```bash
    streamlit run streamlit_app.py
    ```
    The application will open in your web browser at `http://localhost:8501`.
