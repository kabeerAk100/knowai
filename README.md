# KnowAI 🧠

AI-powered PDF Question & Answer chatbot built with **RAG** (Retrieval-Augmented Generation).

Upload any PDF document and ask questions about it — KnowAI will find the relevant sections and generate accurate answers grounded in your document.

![Python](https://img.shields.io/badge/Python-3.10+-blue?logo=python)
![Streamlit](https://img.shields.io/badge/Streamlit-1.40+-FF4B4B?logo=streamlit)
![License](https://img.shields.io/badge/License-MIT-green)

**🚀 Live Demo:** [knowai-with-k.streamlit.app](https://knowai-with-k.streamlit.app/)

## ✨ Features

- 📄 **Upload any PDF** — drag and drop your document
- 🧠 **Smart chunking** — splits text intelligently with overlap for better retrieval
- 🔍 **Semantic search** — finds the most relevant passages using FAISS vector search
- 💬 **Conversational chat** — remembers your chat history for follow-up questions
- 📚 **Source citations** — shows which PDF chunks were used to generate each answer
- ⚡ **Fast responses** — powered by Groq's ultra-fast LLM inference

## 🛠️ Tech Stack

| Component | Technology |
|-----------|-----------|
| Frontend | [Streamlit](https://streamlit.io/) |
| PDF Parsing | [pypdf](https://github.com/py-pdf/pypdf) |
| Text Chunking | [LangChain Text Splitters](https://python.langchain.com/) |
| Embeddings | [Sentence-Transformers](https://www.sbert.net/) (all-MiniLM-L6-v2) |
| Vector Search | [FAISS](https://github.com/facebookresearch/faiss) |
| LLM | [Groq](https://groq.com/) (Qwen 3.8 27B) |
| Hosting | [Streamlit Community Cloud](https://streamlit.io/cloud) |

## 🚀 Quick Start

### Prerequisites

- Python 3.10+
- A [Groq API key](https://console.groq.com/keys) (free)

### Installation

```bash
# Clone the repository
git clone https://github.com/kabeerAk100/knowai.git
cd knowai

# Create virtual environment
python -m venv venv
venv\Scripts\activate  # Windows
# source venv/bin/activate  # macOS/Linux

# Install dependencies
pip install -r requirements.txt
```

### Configuration

Create a `.streamlit/secrets.toml` file:

```toml
GROQ_API_KEY = "gsk_your_api_key_here"
```

Or set it as an environment variable:

```bash
export GROQ_API_KEY="gsk_your_api_key_here"
```

### Run

```bash
streamlit run app.py
```

The app will open at `http://localhost:8501`.

## 📁 Project Structure

```
knowai/
├── app.py              # Main Streamlit web application
├── pdf_utils.py        # PDF text extraction
├── chunking.py         # Text chunking with RecursiveCharacterTextSplitter
├── vector_store.py     # FAISS index creation and search
├── llm.py              # Groq LLM client and RAG prompting
├── requirements.txt    # Python dependencies
├── .streamlit/
│   └── config.toml     # Streamlit theme configuration
├── data/
│   └── python_notes.pdf  # Sample PDF for testing
└── README.md
```

## 🏗️ How It Works

```
PDF Upload → Text Extraction → Smart Chunking → Embedding → FAISS Index
                                                                  ↓
User Question → Question Embedding → Semantic Search → Top 3 Chunks
                                                                  ↓
                                          Groq LLM (with context) → Answer
```

1. **Upload**: User uploads a PDF document
2. **Extract**: Text is extracted from all pages using pypdf
3. **Chunk**: Text is split into overlapping 1000-character chunks
4. **Embed**: Each chunk is converted to a 384-dim vector using all-MiniLM-L6-v2
5. **Index**: Vectors are stored in a FAISS index for fast similarity search
6. **Query**: User's question is embedded and the 3 most similar chunks are retrieved
7. **Answer**: The question + retrieved chunks are sent to Groq's Llama 3.3 70B for a grounded answer

## 📜 License

MIT License — feel free to use, modify, and distribute.
