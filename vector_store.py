"""Vector store management using FAISS and sentence-transformers."""

import numpy as np
import faiss
import streamlit as st
from sentence_transformers import SentenceTransformer


@st.cache_resource(show_spinner=False)
def load_embedding_model():
    """Load and cache the sentence-transformer embedding model."""
    return SentenceTransformer("all-MiniLM-L6-v2")


def create_index(chunks):
    """
    Create a FAISS index from text chunks.

    Args:
        chunks: List of text chunks to embed and index.

    Returns:
        faiss.IndexFlatL2: The FAISS index containing all chunk embeddings.
    """
    model = load_embedding_model()
    embeddings = model.encode(chunks, show_progress_bar=False)
    embeddings = np.array(embeddings).astype("float32")

    index = faiss.IndexFlatL2(embeddings.shape[1])
    index.add(embeddings)

    return index


def search_index(index, query, chunks, top_k=3):
    """
    Search the FAISS index for chunks most relevant to the query.

    Args:
        index: The FAISS index to search.
        query: The user's question string.
        chunks: The original text chunks (for retrieving text by index).
        top_k: Number of top results to return.

    Returns:
        list[dict]: List of results with 'text', 'chunk_index', and 'distance'.
    """
    model = load_embedding_model()
    query_embedding = model.encode([query])
    query_embedding = np.array(query_embedding).astype("float32")

    distances, results = index.search(query_embedding, top_k)

    relevant_chunks = []
    for i, idx in enumerate(results[0]):
        if idx != -1:
            relevant_chunks.append({
                "text": chunks[idx],
                "chunk_index": int(idx),
                "distance": float(distances[0][i])
            })

    return relevant_chunks
