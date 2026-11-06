"""LLM client for Groq API integration."""

import os
import streamlit as st
from openai import OpenAI


def get_client():
    """
    Get the Groq API client.

    Reads the API key from Streamlit secrets (for deployment)
    or from environment variables / .env (for local dev).
    """
    # Try Streamlit secrets first (for Streamlit Cloud deployment)
    api_key = None
    try:
        api_key = st.secrets["GROQ_API_KEY"]
    except (KeyError, FileNotFoundError):
        pass

    # Fall back to environment variable (for local development)
    if not api_key:
        api_key = os.getenv("GROQ_API_KEY")

    if not api_key:
        raise ValueError(
            "GROQ_API_KEY not found. "
            "Set it in .streamlit/secrets.toml or as an environment variable."
        )

    return OpenAI(
        api_key=api_key,
        base_url="https://api.groq.com/openai/v1"
    )


def get_answer(question, context, chat_history=None):
    """
    Get an answer from the LLM using RAG context.

    Args:
        question: The user's question.
        context: Retrieved PDF context chunks joined as text.
        chat_history: Optional list of previous chat messages.

    Returns:
        str: The LLM's answer.
    """
    client = get_client()

    messages = [
        {
            "role": "system",
            "content": (
                "You are KnowAI, a helpful assistant that answers questions "
                "based on PDF documents. Answer using the provided PDF context. "
                "If the answer is not in the context, say you could not find it "
                "in the PDF. Be concise but thorough. Use markdown formatting "
                "when helpful."
            )
        }
    ]

    if chat_history:
        messages.extend(chat_history)

    messages.append({
        "role": "user",
        "content": f"PDF Context:\n{context}\n\nQuestion:\n{question}"
    })

    response = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=messages,
        temperature=0.3,
        max_tokens=1024
    )

    return response.choices[0].message.content
