from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_community.embeddings import HuggingFaceEmbeddings
from langchain_community.vectorstores import Chroma
import uuid


def build_vectorstore(text: str):
    """
    Split text into chunks, embed them using HuggingFace,
    and store in ChromaDB vectorstore.
    """
    # Step 1: Split text into overlapping chunks
    splitter = RecursiveCharacterTextSplitter(
        chunk_size=500,
        chunk_overlap=100,
        separators=["\n\n", "\n", ".", " "]
    )
    chunks = splitter.split_text(text)

    # Step 2: Load a free HuggingFace embedding model (no API key needed)
    embeddings = HuggingFaceEmbeddings(
        model_name="sentence-transformers/all-MiniLM-L6-v2"
    )

    # Step 3: Build ChromaDB vectorstore with a unique collection per session
    collection_name = f"doc_{uuid.uuid4().hex[:8]}"
    vectorstore = Chroma.from_texts(
        texts=chunks,
        embedding=embeddings,
        collection_name=collection_name
    )
    return vectorstore


def retrieve_chunks(vectorstore, query: str, top_k: int = 3) -> list[str]:
    """
    Retrieve the top_k most relevant chunks for the given query
    using semantic similarity search.
    """
    results = vectorstore.similarity_search(query, k=top_k)
    return [doc.page_content for doc in results]
