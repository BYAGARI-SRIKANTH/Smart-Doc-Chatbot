import streamlit as st
from utils.pdf_loader import load_pdf, load_txt
from utils.embeddings import build_vectorstore, retrieve_chunks
from utils.qa_chain import get_answer

st.set_page_config(page_title="Smart Doc Chatbot", page_icon="📄", layout="centered")

st.title("📄 Smart Document Q&A Chatbot")
st.caption("Upload a PDF or TXT file — ask any question from it using RAG + Gemini AI")

# Session state
if "chunks" not in st.session_state:
    st.session_state.chunks = []
if "vectorstore" not in st.session_state:
    st.session_state.vectorstore = None
if "chat_history" not in st.session_state:
    st.session_state.chat_history = []
if "doc_name" not in st.session_state:
    st.session_state.doc_name = ""

# Sidebar - upload
with st.sidebar:
    st.header("📁 Upload Document")
    uploaded_file = st.file_uploader("Choose a file", type=["pdf", "txt"])

    if uploaded_file:
        with st.spinner("Reading and indexing document..."):
            if uploaded_file.type == "application/pdf":
                text = load_pdf(uploaded_file)
            else:
                text = load_txt(uploaded_file)

            st.session_state.vectorstore = build_vectorstore(text)
            st.session_state.doc_name = uploaded_file.name
            st.session_state.chat_history = []

        st.success(f"✅ {uploaded_file.name} loaded!")
        word_count = len(text.split())
        st.info(f"📊 {word_count} words indexed")

    st.divider()
    st.markdown("**Built with:**")
    st.markdown("- 🦜 LangChain")
    st.markdown("- 🤗 HuggingFace Embeddings")
    st.markdown("- 🔷 ChromaDB")
    st.markdown("- ✨ Google Gemini API")
    st.markdown("- 🌐 Streamlit")

    if st.button("🗑️ Clear Chat"):
        st.session_state.chat_history = []
        st.rerun()

# Main chat area
if not st.session_state.vectorstore:
    st.info("👈 Upload a document from the sidebar to get started!")
    st.markdown("""
    **How it works:**
    1. Upload any PDF or TXT file
    2. The app splits it into chunks and indexes them
    3. When you ask a question, it retrieves the most relevant chunks
    4. Google Gemini AI reads those chunks and answers your question
    
    This is called **RAG — Retrieval Augmented Generation** 🚀
    """)
else:
    st.markdown(f"**Document:** `{st.session_state.doc_name}`")
    st.divider()

    # Show chat history
    for msg in st.session_state.chat_history:
        with st.chat_message(msg["role"]):
            st.write(msg["content"])
            if "sources" in msg:
                with st.expander("📎 Sources used"):
                    for i, s in enumerate(msg["sources"]):
                        st.caption(f"Chunk {i+1}: {s[:200]}...")

    # Chat input
    question = st.chat_input("Ask a question about your document...")

    if question:
        # Show user message
        with st.chat_message("user"):
            st.write(question)
        st.session_state.chat_history.append({"role": "user", "content": question})

        # Get answer
        with st.chat_message("assistant"):
            with st.spinner("Retrieving relevant chunks and generating answer..."):
                relevant_chunks = retrieve_chunks(st.session_state.vectorstore, question)
                answer = get_answer(question, relevant_chunks)
            st.write(answer)
            with st.expander("📎 Sources used"):
                for i, chunk in enumerate(relevant_chunks):
                    st.caption(f"Chunk {i+1}: {chunk[:200]}...")

        st.session_state.chat_history.append({
            "role": "assistant",
            "content": answer,
            "sources": relevant_chunks
        })
