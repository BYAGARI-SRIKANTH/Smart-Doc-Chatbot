# 📄 Smart Document Q&A Chatbot

An AI-powered document question-answering chatbot that allows users to upload PDF or TXT files and ask questions about their content.

The application uses Retrieval-Augmented Generation (RAG) to retrieve relevant document content before generating answers using Google Gemini AI.

## 🚀 Live Demo
https://smrt-doc-chatbot.streamlit.app/

## ✨ Features

- 📄 Upload PDF and TXT documents
- 🔍 Extract text from documents
- ✂️ Split documents into smaller chunks
- 🤗 Generate semantic embeddings
- 🔷 Store embeddings using ChromaDB
- 🔎 Retrieve relevant document chunks
- ✨ Generate answers using Google Gemini AI
- 💬 Chat with uploaded documents
- 📎 Display retrieved source chunks
- 👋 Handle simple conversations like hi, hello, bye, and thanks

## 🏗️ Architecture

```text
User Uploads PDF/TXT
        ↓
Document Text Extraction
        ↓
Text Chunking
        ↓
HuggingFace Embeddings
        ↓
ChromaDB Vector Store
        ↓
User Question
        ↓
Similarity Search
        ↓
Relevant Document Chunks
        ↓
Google Gemini AI
        ↓
Final Answer
