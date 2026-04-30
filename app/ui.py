import streamlit as st
import requests

st.title("🐧 Linux AI Assistant")

query = st.text_input("Ask a Linux question")

if query:
    res = requests.get("http://127.0.0.1:8000/ask", params={"query": query})
    st.write(res.json()["answer"])