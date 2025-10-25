# app.py
import streamlit as st
import os
from dotenv import load_dotenv
from utils.extractor import extract_content
from utils.classifier import summarize_meta
from utils.ai_handler import generate_ai_response

load_dotenv()

st.set_page_config(page_title="🧠 The Living Memory Vault", page_icon="💭", layout="wide")

st.title("🧠 The Living Memory Vault")
st.write("Upload your personal files and let AI reimagine your memories.")

uploaded_files = st.file_uploader("Upload files (PDF, TXT, JPG, PNG)", accept_multiple_files=True)
memories = []

if uploaded_files:
    for file in uploaded_files:
        text = extract_content(file)
        if text:
            meta = summarize_meta(text)
            memories.append({
                "filename": file.name,
                "content": text,
                "meta": meta
            })
    st.success(f"✅ {len(memories)} memories uploaded and analyzed!")

if memories:
    st.write("### 📂 Uploaded Memories Summary:")
    for m in memories:
        st.markdown(f"**{m['filename']}** — {m['meta']['emotion']} mood, {len(m['content'].split())} words")
        if m['meta']['dates']:
            st.markdown(f"🗓️ Dates Detected: {', '.join(m['meta']['dates'])}")
        st.divider()

mode = st.sidebar.selectbox("Choose Mode", ["Memory Analysis", "Chat with Memory", "Reimagine (Poem/Story/Dialogues)"])
user_query = st.text_area("💬 Ask or create something with your memories:")

if st.button("Generate Response"):
    if not user_query:
        st.warning("Please type your query first.")
    else:
        combined = "\n\n".join([m["content"] for m in memories])
        with st.spinner("Thinking..."):
            response = generate_ai_response(mode, combined, user_query)
        st.subheader("🧠 Memory Vault Says:")
        st.markdown(response)

