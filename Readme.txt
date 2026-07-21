# 🤖 AI Customer Support Chatbot (RAG)

An AI-powered Customer Support Chatbot built using **Retrieval-Augmented Generation (RAG)**. The application retrieves relevant information from a vector database using semantic search before generating accurate responses to customer queries.

---

## 📌 Overview

This project implements a Retrieval-Augmented Generation (RAG) pipeline for customer support. Instead of relying solely on a Large Language Model (LLM), the chatbot first retrieves the most relevant information from a preprocessed knowledge base using vector embeddings stored in a FAISS index. The retrieved context is then used to generate more accurate and context-aware responses.

---

## ✨ Features

- 🔍 Semantic search using vector embeddings
- 📚 Retrieval-Augmented Generation (RAG)
- ⚡ Fast similarity search with FAISS
- 💬 AI-powered customer support assistant
- 📦 Precomputed embeddings for faster responses
- 🧠 Efficient knowledge retrieval

---

## 📂 Project Structure

```
.
├── app.py                     # Main application
├── requirements.txt           # Project dependencies
├── customer_support.pkl       # Serialized knowledge base / metadata
├── customer_support.index     # FAISS vector index
├── row_ids.npy                # Mapping between vectors and original documents
└── README.md
```

---

## 📁 File Description

| File | Description |
|------|-------------|
| `app.py` | Main application that runs the chatbot |
| `requirements.txt` | Python dependencies |
| `customer_support.pkl` | Serialized customer support data or metadata |
| `customer_support.index` | FAISS vector database used for semantic retrieval |
| `row_ids.npy` | NumPy array mapping vector IDs to source documents |

---

## 🛠 Tech Stack

- Python
- FAISS
- NumPy
- Pickle
- Large Language Models (LLMs)
- Retrieval-Augmented Generation (RAG)

---

## 🚀 Installation

### 1. Clone the repository

```bash
git clone https://github.com/yourusername/ai-customer-support-rag.git
cd ai-customer-support-rag
```

### 2. Create a virtual environment

```bash
python -m venv venv
```

### 3. Activate the environment

**Windows**

```bash
venv\Scripts\activate
```

**Linux / macOS**

```bash
source venv/bin/activate
```

### 4. Install dependencies

```bash
pip install -r requirements.txt
```

---

## ▶️ Run the Project

```bash
python app.py
```

The application will start and allow users to ask customer support questions.

---

## 🔄 How It Works

```
User Question
      │
      ▼
Generate Query Embedding
      │
      ▼
FAISS Vector Search
      │
      ▼
Retrieve Relevant Context
      │
      ▼
Large Language Model
      │
      ▼
Generate Final Response
```

---

## 📦 Requirements

Install all required packages with:

```bash
pip install -r requirements.txt
```

---

## 💡 Example Questions

- How do I reset my password?
- How can I track my order?
- What is your refund policy?
- How do I contact customer support?
- How long does shipping take?

---

## 📈 Future Improvements

- Multi-document support
- Chat history
- Streaming responses
- Hybrid search (BM25 + Vector Search)
- Source citation
- Web interface using Streamlit or Flask

---

## 🤝 Contributing

Contributions are welcome!

1. Fork the repository
2. Create a new branch
3. Commit your changes
4. Open a Pull Request

---

## 📄 License

This project is licensed under the MIT License.

---

## 👨‍💻 Author

Samuel olaoye

GitHub: https://github.com/yourusername

---

⭐ If you found this project useful, consider giving it a star!