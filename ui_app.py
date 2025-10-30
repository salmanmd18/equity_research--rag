from __future__ import annotations

import streamlit as st
from dotenv import load_dotenv

from loader import build_vector_store_from_urls
from rag import answer_question

load_dotenv()

st.set_page_config(page_title="Equity RAG Basic")
st.sidebar.title("Equity / News RAG (LangChain)")

st.title("Equity RAG (Basic Prototype)")
st.write("Load news/article URLs about a company and ask questions about the content.")

st.header("1. Enter URLs")
urls_text = st.text_area(
    "Provide one or more URLs (one per line)",
    placeholder="https://example.com/article-1\nhttps://example.com/article-2",
)
urls = [line.strip() for line in urls_text.splitlines() if line.strip()]

st.header("2. Build Vector DB")
if st.button("Build knowledge base"):
    if not urls:
        st.warning("Please provide at least one URL before building the database.")
    else:
        with st.spinner("Building knowledge base..."):
            try:
                chunks_added = build_vector_store_from_urls(urls)
            except Exception as exc:
                st.error(f"Failed to build vector store: {exc}")
            else:
                st.success(f"Vector store updated with {chunks_added} chunks.")

st.header("3. Ask a Question")
question = st.text_input("What do you want to know about the company?")
if st.button("Ask"):
    if not question:
        st.warning("Please enter a question.")
    else:
        with st.spinner("Generating answer..."):
            try:
                answer, sources = answer_question(question)
            except Exception as exc:
                st.error(f"Failed to answer question: {exc}")
            else:
                st.subheader("Answer")
                st.write(answer)

                if sources:
                    st.subheader("Sources")
                    for ref in sources:
                        st.write(f"- [{ref['title']}]({ref['source']})")
