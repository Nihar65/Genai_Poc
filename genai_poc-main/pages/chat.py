import streamlit as st
import requests

st.title("RAG Chat Interface")

if "chat_history" not in st.session_state:
    st.session_state.chat_history = []

user_input = st.text_input("You:", "")

if user_input:
    # Append user input
    st.session_state.chat_history.append({"role": "user", "content": user_input})

    with st.spinner("Generating response..."):
        try:
            response = requests.post("http://your-backend-api.com/chat", json={"query": user_input})
            bot_reply = response.json().get("answer", "No response.")
        except Exception as e:
            bot_reply = f"Error: {e}"

        st.session_state.chat_history.append({"role": "assistant", "content": bot_reply})

# Display chat
for msg in st.session_state.chat_history:
    st.chat_message(msg["role"]).write(msg["content"])
