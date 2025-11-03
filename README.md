# 🧠 NVIDIA RAG Chatbot

This project is a Retrieval-Augmented Generation (RAG) chatbot that answers questions based on NVIDIA’s earnings reports, news articles, and Reddit discussions. It uses a FAISS-based vector store, Sentence Transformers for embeddings, and the Groq API with LLaMA 3 for fast and accurate response generation. The app is deployed as a Streamlit UI.

## 🔍 Problem Statement

Investors, analysts, and enthusiasts often need to synthesize information from diverse sources to understand a company’s strategic direction. Manually reading through earnings calls, news, and Reddit sentiment is time-consuming.

**This chatbot streamlines that process** by allowing users to ask free-form questions and get answers grounded in official and community-generated content.

---

## 🧱 Tech Stack

| Component            | Description                                         |
|----------------------|-----------------------------------------------------|
| `SentenceTransformers` | To embed all documents into dense vector format     |
| `FAISS`              | For fast similarity search across embedded chunks   |
| `Groq API (LLaMA 3)` | To generate answers based on retrieved context      |
| `Streamlit`          | For user-friendly chatbot UI                        |
| `Python`             | Core development language                          |

---

## 🗂️ Data Sources

- **Earnings Report**: NVIDIA's PDF earnings presentation converted to text.
- **News Articles**: Scraped and cleaned into `news.json` format.
- **Reddit Posts**: Manually extracted insights from relevant Reddit threads.






