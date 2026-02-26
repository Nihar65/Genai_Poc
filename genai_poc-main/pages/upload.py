import streamlit as st
import requests
import json
from auth import encrypt
st.title("Upload Document")

doc_access_type = st.selectbox("Document Access Type", ["0", "1", "2"])
company_id = st.text_input("Company ID")
user_ids_input = st.text_input("User IDs (comma-separated)")
uploaded_file = st.file_uploader("Choose a file", type=["pdf", "txt", "docx"])

# Authentication (Bearer Token or session token)
auth_token = st.text_input("Current User ID")
encrypted_token = encrypt(auth_token) if auth_token else ""
if st.button("Upload"):
    if not uploaded_file or not company_id or not user_ids_input or not auth_token:
        st.warning("Please fill all required fields.")
    else:
        user_ids = [u.strip() for u in user_ids_input.split(",") if u.strip()]
        
        headers = {
            "Authorization": f"Bearer {encrypted_token}"
        }

        # Prepare form data
        data = {
            "doc_access_type": doc_access_type,
            "company_id": company_id,
            "user_ids": json.dumps(user_ids)  # Send as JSON string
        }

        files = {
            "file": (uploaded_file.name, uploaded_file, uploaded_file.type)
        }

        with st.spinner("Uploading..."):
            try:
                response = requests.post(
                    "http://http://127.0.0.1:8000/document/upload/",
                    data=data,
                    files=files,
                    headers=headers
                )
                if response.status_code == 200:
                    st.success("Upload successful!")
                    st.json(response.json())
                else:
                    st.error("Upload failed.")
                    st.text(response.text)
            except Exception as e:
                st.error(f"Error: {e}")
