import streamlit as st
from api_utils import get_api_response

def display_chat_interface():
    """
    Displays the main chat interface, handles user input, and shows AI responses.
    """
    
    # Display the chat history from the session state
    for message in st.session_state.messages:
        with st.chat_message(message["role"]):
            st.markdown(message["content"])

    # Handle new user input
    if prompt := st.chat_input("Ask a question about your documents..."):
        # Add user's message to session state and display it
        st.session_state.messages.append({"role": "user", "content": prompt})
        with st.chat_message("user"):
            st.markdown(prompt)

        # Get and display the AI's response
        with st.spinner("Thinking..."):
            response = get_api_response(
                question=prompt, 
                session_id=st.session_state.session_id, 
                model=st.session_state.model
            )

            if response:
                # Update session_id if the API returns a new one
                st.session_state.session_id = response.get('session_id')
                
                # Add AI's response to session state and display it
                answer = response['answer']
                st.session_state.messages.append({"role": "assistant", "content": answer})
                with st.chat_message("assistant"):
                    st.markdown(answer)
            else:
                st.error("Failed to get a response from the API. Please ensure the backend is running and try again.")