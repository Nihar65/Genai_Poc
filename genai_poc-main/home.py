import streamlit as st

st.set_page_config(page_title="RAG App", layout="centered")

st.title("Chatbot")
st.write("Welcome! What would you like to do?")

# Two buttons: Upload and Chat
col1, col2 = st.columns(2)

with col1:
    if st.button("Upload Document"):
        st.switch_page("pages/upload.py")  # Navigates to upload page

with col2:
    if st.button("Start Chat"):
        st.switch_page("pages/chat.py")  # Navigates to chat page
