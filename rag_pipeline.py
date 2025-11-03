from sentence_transformers import SentenceTransformer
import numpy as np
import faiss
import pickle
import requests
import os
from dotenv import load_dotenv
load_dotenv()

# --- Load Embedding Model & FAISS Index ---
model = SentenceTransformer("all-MiniLM-L6-v2")
index = faiss.read_index("rag_index/nvidia.index")

with open("rag_index/nvidia_texts.pkl", "rb") as f:
    texts = pickle.load(f)

# --- Helper Functions ---
def retrieve_similar_chunks(query, k=5):
    query_embedding = model.encode([query], normalize_embeddings=True)
    distances, indices = index.search(query_embedding, k)
    return [texts[i] for i in indices[0]]

def generate_rag_answer(query, context_chunks):
    context = "\n\n".join(context_chunks)
    prompt = f"""

    You are an expert analyst. Carefully review the provided context and think step-by-step to derive a comprehensive answer to the user's query.

    Context:
    {context}

    Question:
    {query}

    Let's think step by step.

    """

    headers = {
        "Authorization": f"Bearer {os.getenv('GROQ_API_KEY')}",
        "Content-Type": "application/json"
    }

    payload = {
        "model": "llama3-8b-8192",  # Change if needed
        "messages": [
            {"role": "user", "content": prompt}
        ]
    }

    response = requests.post(
        "https://api.groq.com/openai/v1/chat/completions",
        headers=headers,
        json=payload
    )

    try:
        return response.json()["choices"][0]["message"]["content"]
    except Exception as e:
        return f"API Error: {response.text}" 