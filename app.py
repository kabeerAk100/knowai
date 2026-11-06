"""
KnowAI — AI-Powered PDF Q&A
Main Streamlit application.
"""

import streamlit as st
from pdf_utils import extract_text_from_pdf
from chunking import chunk_text
from vector_store import create_index, search_index, load_embedding_model
from llm import get_answer

# ─── Page Configuration ───────────────────────────────────────────────
st.set_page_config(
    page_title="KnowAI — PDF Q&A",
    page_icon="🧠",
    layout="centered",
    initial_sidebar_state="expanded"
)

# ─── Custom CSS ───────────────────────────────────────────────────────
st.markdown("""
<style>
    .stApp {
        max-width: 900px;
        margin: 0 auto;
    }
    .block-container {
        padding-top: 2rem;
    }
    div[data-testid="stSidebarContent"] {
        padding-top: 1.5rem;
    }
    .source-box {
        background-color: #1e1e2e;
        border-left: 3px solid #6c63ff;
        padding: 10px 14px;
        margin: 6px 0;
        border-radius: 4px;
        font-size: 0.85em;
    }
</style>
""", unsafe_allow_html=True)

# ─── Session State Initialization ─────────────────────────────────────
if "messages" not in st.session_state:
    st.session_state.messages = []
if "chunks" not in st.session_state:
    st.session_state.chunks = None
if "index" not in st.session_state:
    st.session_state.index = None
if "pdf_name" not in st.session_state:
    st.session_state.pdf_name = None

# ─── Sidebar ──────────────────────────────────────────────────────────
with st.sidebar:
    st.markdown("## 🧠 KnowAI")
    st.caption("AI-Powered PDF Question & Answer")
    st.divider()

    # PDF Upload
    st.markdown("### 📄 Upload a PDF")
    uploaded_file = st.file_uploader(
        "Choose a PDF file",
        type="pdf",
        help="Upload any PDF document to start asking questions about it.",
        label_visibility="collapsed"
    )

    if uploaded_file:
        process_btn = st.button(
            "⚡ Process PDF",
            use_container_width=True,
            type="primary"
        )

        if process_btn:
            with st.status("Processing your PDF...", expanded=True) as status:
                try:
                    st.write("📖 Extracting text from PDF...")
                    text = extract_text_from_pdf(uploaded_file)

                    if not text.strip():
                        st.error("Could not extract text from this PDF. It may be scanned/image-based.")
                        st.stop()

                    st.write("✂️ Splitting into smart chunks...")
                    chunks = chunk_text(text)

                    st.write(f"🧠 Creating embeddings for {len(chunks)} chunks...")
                    index = create_index(chunks)

                    # Save to session state
                    st.session_state.chunks = chunks
                    st.session_state.index = index
                    st.session_state.pdf_name = uploaded_file.name
                    st.session_state.messages = []  # Reset chat for new PDF

                    status.update(
                        label=f"✅ Done! {len(chunks)} chunks indexed.",
                        state="complete"
                    )

                except Exception as e:
                    status.update(label="❌ Error processing PDF", state="error")
                    st.error(f"Error: {str(e)}")

    # Show current PDF info
    if st.session_state.pdf_name:
        st.divider()
        st.markdown("### 📋 Current Document")
        st.info(f"📄 **{st.session_state.pdf_name}**")
        st.caption(f"📦 {len(st.session_state.chunks)} chunks indexed")

        if st.button("🗑️ Clear Chat History", use_container_width=True):
            st.session_state.messages = []
            st.rerun()

    # Footer
    st.divider()
    st.caption(
        "Built with ❤️ using Streamlit, FAISS, "
        "Sentence-Transformers & Groq"
    )

# ─── Main Content ─────────────────────────────────────────────────────
st.markdown("# 🧠 KnowAI")
st.markdown("*Upload a PDF and ask questions about it — powered by RAG*")

# Show instructions if no PDF is loaded
if not st.session_state.index:
    st.markdown("---")
    col1, col2, col3 = st.columns(3)

    with col1:
        st.markdown("### 1️⃣ Upload")
        st.markdown("Upload any PDF document using the sidebar")

    with col2:
        st.markdown("### 2️⃣ Process")
        st.markdown("Click **Process PDF** to index your document")

    with col3:
        st.markdown("### 3️⃣ Ask")
        st.markdown("Start asking questions in the chat below")

    st.markdown("---")
    st.info("👈 **Upload a PDF in the sidebar to get started!**")
    st.stop()

# ─── Chat Interface ───────────────────────────────────────────────────

# Display existing chat messages
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

        # Show sources for assistant messages
        if message["role"] == "assistant" and "sources" in message:
            with st.expander("📚 View Sources", expanded=False):
                for src in message["sources"]:
                    st.markdown(
                        f'<div class="source-box">'
                        f'<strong>Chunk #{src["chunk_index"]}</strong><br/>'
                        f'{src["text"][:300]}{"..." if len(src["text"]) > 300 else ""}'
                        f'</div>',
                        unsafe_allow_html=True
                    )

# Chat input
if prompt := st.chat_input("Ask a question about your PDF..."):

    # Display user message
    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.markdown(prompt)

    # Generate response
    with st.chat_message("assistant"):
        with st.spinner("Searching PDF and generating answer..."):
            try:
                # Search for relevant chunks
                results = search_index(
                    st.session_state.index,
                    prompt,
                    st.session_state.chunks,
                    top_k=3
                )

                # Build context from retrieved chunks
                context = "\n\n".join([r["text"] for r in results])

                # Build chat history (exclude sources metadata)
                chat_history = [
                    {"role": m["role"], "content": m["content"]}
                    for m in st.session_state.messages[:-1]  # Exclude current question
                ][-10:]  # Keep last 10 messages for context window

                # Get LLM answer
                answer = get_answer(prompt, context, chat_history)

                # Display answer
                st.markdown(answer)

                # Display sources
                with st.expander("📚 View Sources", expanded=False):
                    for src in results:
                        st.markdown(
                            f'<div class="source-box">'
                            f'<strong>Chunk #{src["chunk_index"]}</strong><br/>'
                            f'{src["text"][:300]}{"..." if len(src["text"]) > 300 else ""}'
                            f'</div>',
                            unsafe_allow_html=True
                        )

                # Save to session state
                st.session_state.messages.append({
                    "role": "assistant",
                    "content": answer,
                    "sources": results
                })

            except Exception as e:
                st.error(f"Error generating answer: {str(e)}")
                st.caption("Please check your API key and try again.")
