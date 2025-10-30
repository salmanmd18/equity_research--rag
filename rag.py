"""RAG utilities for querying the persisted Chroma vector store."""

from __future__ import annotations

import os
from typing import Dict, List, Tuple

from dotenv import load_dotenv
from langchain.chains import RetrievalQA
from langchain_openai import ChatOpenAI, OpenAIEmbeddings
from langchain_community.vectorstores import Chroma

import config

load_dotenv()

LLM_MODEL_NAME = "gpt-3.5-turbo"


def _get_embeddings() -> OpenAIEmbeddings:
    api_key = os.getenv(config.OPENAI_API_KEY_ENV)
    if not api_key:
        raise EnvironmentError(
            f"Missing OpenAI API key. Set {config.OPENAI_API_KEY_ENV} in your environment."
        )
    return OpenAIEmbeddings(
        model=config.EMBEDDING_MODEL_NAME,
        openai_api_key=api_key,
    )


def _get_vectorstore() -> Chroma:
    embeddings = _get_embeddings()
    return Chroma(
        embedding_function=embeddings,
        persist_directory=config.PERSIST_DIRECTORY,
    )


def answer_question(query: str) -> Tuple[str, List[Dict[str, str]]]:
    """Generate an answer and return supporting sources."""
    if not query:
        raise ValueError("Query must not be empty.")

    vectorstore = _get_vectorstore()
    retriever = vectorstore.as_retriever(search_kwargs={"k": 4})

    llm = ChatOpenAI(
        model_name=LLM_MODEL_NAME,
        temperature=0.2,
        openai_api_key=os.getenv(config.OPENAI_API_KEY_ENV),
    )

    chain = RetrievalQA.from_chain_type(
        llm=llm,
        retriever=retriever,
        return_source_documents=True,
    )
    result = chain({"query": query})

    answer = result["result"]
    sources = []
    for doc in result.get("source_documents", []):
        metadata = doc.metadata or {}
        sources.append(
            {
                "source": metadata.get("source", "unknown"),
                "title": metadata.get("title", "Untitled"),
            }
        )

    return answer, sources


if __name__ == "__main__":
    try:
        response, references = answer_question(
            "Summarize the key points from the latest article."
        )
        print("Answer:")
        print(response)
        print("\nSources:")
        for ref in references:
            print(f"- {ref['title']} ({ref['source']})")
    except Exception as exc:
        print(f"Query failed: {exc}")
