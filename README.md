# Equity / News Research RAG (FastAPI + Streamlit)

Starter scaffold for a Retrieval Augmented Generation (RAG) tool that supports equity and news research workflows. The backend is built with FastAPI and instrumented for observability, while the frontend uses Streamlit for rapid iteration.

## Getting Started

### Prerequisites

- Python 3.11
- Optional: Docker & Docker Compose

### Local Development

```bash
python -m venv .venv
source .venv/bin/activate  # On Windows use: .venv\Scripts\activate
pip install -r requirements.txt
cp .env.example .env
make run-api  # starts FastAPI on http://localhost:8000
make run-ui   # starts Streamlit on http://localhost:8501
```

### Docker Compose

```bash
cp .env.example .env
docker compose up --build
```

This command launches both the FastAPI API (`localhost:8000`) and the Streamlit UI (`localhost:8501`).

### Tests & Linting

```bash
make test
make lint
```

## Inspiration

This project is inspired by the Codebasics LangChain news research tool: https://github.com/codebasics/langchain/tree/main/2_news_research_tool_project

## TODO

- Ingestion pipeline
- Query endpoint & orchestration
- Evaluation suite
