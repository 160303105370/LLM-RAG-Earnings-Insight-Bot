import streamlit as st
from rag_pipeline import retrieve_similar_chunks,generate_rag_answer




# --- Streamlit UI ---
st.set_page_config(page_title="NVIDIA RAG Chatbot", page_icon="🧠")
st.title("🧠 NVIDIA Knowledge Chatbot")
st.markdown("Ask a question based on NVIDIA's earnings, Reddit, or news articles.")

query = st.text_input("Enter your question:", placeholder="e.g. What did Nvidia say about AI?")

if st.button("Get Answer") and query:
    with st.spinner("Retrieving context and generating answer..."):
        context_chunks = retrieve_similar_chunks(query)
        answer = generate_rag_answer(query, context_chunks)

        st.subheader("🧠 Answer")
        st.markdown(answer)

        st.subheader("🔍 Retrieved Context")
        for i, chunk in enumerate(context_chunks):
            st.markdown(f"**Chunk {i+1}:**\n{chunk}")

        

st.markdown("---")
st.caption("Built with SentenceTransformers, FAISS, and Groq API.")


