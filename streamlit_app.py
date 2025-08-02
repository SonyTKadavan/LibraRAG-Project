import streamlit as st
from sidebar import display_sidebar
from chat_interface import display_chat_interface

# Set the page title and a wider layout
st.set_page_config(page_title="LibraRAG", layout="wide")

st.title("LibraRAG: Your Document Chatbot 📚")

# Initialize session state variables if they don't exist
if "messages" not in st.session_state:
    st.session_state.messages = []
if "session_id" not in st.session_state:
    st.session_state.session_id = None

# Display the sidebar and the chat interface
display_sidebar()
display_chat_interface()