"""Utilities for fetching article content and building the local vector store."""

from __future__ import annotations

import os
from pathlib import Path
from typing import Iterable, List

import requests
from bs4 import BeautifulSoup
from dotenv import load_dotenv
from langchain.docstore.document import Document
from langchain.text_splitter import RecursiveCharacterTextSplitter
from langchain_community.vectorstores import Chroma
from langchain_openai import OpenAIEmbeddings

import config

load_dotenv()

USER_AGENT = "equity-rag-basic/0.1"


def _fetch_html(url: str) -> str:
    headers = {"User-Agent": USER_AGENT}
    response = requests.get(url, headers=headers, timeout=15)
    response.raise_for_status()
    return response.text


def _clean_html_to_text(html: str) -> str:
    soup = BeautifulSoup(html, "html.parser")
    for tag in soup(["script", "style", "noscript"]):
        tag.extract()
    text = soup.get_text(separator="\n")
    lines = [line.strip() for line in text.splitlines() if line.strip()]
    return "\n".join(lines)


def _documents_from_urls(urls: Iterable[str]) -> List[Document]:
    documents: List[Document] = []
    for url in urls:
        html = _fetch_html(url)
        cleaned = _clean_html_to_text(html)
        if not cleaned:
            continue
        documents.append(
            Document(
                page_content=cleaned,
                metadata={"source": url},
            )
        )
    return documents


def _get_splitter() -> RecursiveCharacterTextSplitter:
    return RecursiveCharacterTextSplitter(
        chunk_size=1000,
        chunk_overlap=200,
        separators=["\n\n", "\n", " ", ""],
    )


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


def build_vector_store(urls: List[str]) -> int:
    """Fetch URLs, create chunks, and persist them into the local Chroma store."""
    if not urls:
        raise ValueError("No URLs provided for ingestion.")

    documents = _documents_from_urls(urls)
    if not documents:
        raise ValueError("No documents could be created from the provided URLs.")

    splitter = _get_splitter()
    chunks = splitter.split_documents(documents)

    persist_path = Path(config.PERSIST_DIRECTORY)
    persist_path.mkdir(parents=True, exist_ok=True)

    embeddings = _get_embeddings()
    vectorstore = Chroma(
        embedding_function=embeddings,
        persist_directory=str(persist_path),
    )
    vectorstore.add_documents(chunks)
    vectorstore.persist()

    total_chunks = len(chunks)
    print(f"Added {total_chunks} chunks to {persist_path}.")
    return total_chunks


def build_vector_store_from_urls(urls: List[str]) -> int:
    """Convenience wrapper for Streamlit integration."""
    return build_vector_store(urls)


if __name__ == "__main__":
    sample_urls = [
        "https://www.reuters.com/world/us/tesla-cuts-prices-major-markets-2024-04-19/",
        "https://www.cnbc.com/2024/03/01/tesla-stock-moves-higher-after-latest-delivery-update.html",
    ]
    try:
        chunks_added = build_vector_store_from_urls(sample_urls)
        print(f"Demo ingestion completed: {chunks_added} chunks stored.")
    except Exception as exc:
        print(f"Ingestion failed: {exc}")
