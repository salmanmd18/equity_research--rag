# Equity / News RAG (LangChain)

A user-friendly news research tool designed for effortless information retrieval. Paste article URLs, build a local knowledge base, and ask questions to surface key insights from equity and finance news.

## Features

- Load one or many URLs and fetch article content with Requests + BeautifulSoup.
- Clean and split text with LangChain’s `RecursiveCharacterTextSplitter`.
- Build OpenAI embedding vectors and store them locally using Chroma for fast similarity search.
- Ask natural-language questions and receive answers with supporting source URLs.

## Installation

1. **Clone the repository**
   ```bash
   git clone <your-repo-url>
   cd equity_research -rag
   ```

2. **Create and activate a virtual environment**
   ```bash
   python -m venv .venv
   .\.venv\Scripts\activate          # PowerShell on Windows
   # source .venv/bin/activate       # macOS / Linux
   ```

3. **Install the required dependencies**
   ```bash
   pip install --upgrade pip
   pip install -r requirements.txt
   ```

4. **Configure OpenAI access**
   Create a `.env` file in the project root and add your API key:
   ```
   OPENAI_API_KEY=your_api_key_here
   ```
   The helper `config.get_openai_key()` loads this value (via `python-dotenv`) and logs a confirmation when the key is available.

## Usage

1. **Launch the Streamlit app**
   ```bash
   streamlit run ui_app.py
   ```
   Streamlit will open the app in your browser.

2. **In the sidebar**
   - Paste one or more news/article URLs (one per line).
   - Click **Build knowledge base** to fetch, split, embed, and store the content locally (Chroma persists under `data/chroma`).

3. **After ingestion**
   - Ask a question in the input box and click **Ask**.
   - The app will query the vector store, run the RAG chain, and display the answer along with the source URLs it referenced.

The stored embeddings let you reuse the knowledge base on future runs without re-ingesting the same URLs.

### Example `.env`

```
OPENAI_API_KEY=sk-your-secret-key
```

### Example usage of the helper

```python
import config

def some_function():
    api_key = config.get_openai_key()
    # Use api_key with OpenAI client, LangChain embeddings, etc.
```

## Example Articles

- https://www.moneycontrol.com/news/business/tata-motors-mahindra-gain-certificates-for-production-linked-payouts-11281691.html
- https://www.moneycontrol.com/news/business/tata-motors-launches-punch-icng-price-starts-at-rs-7-1-lakh-11098751.html
- https://www.moneycontrol.com/news/business/stocks/buy-tata-motors-target-of-rs-743-kr-choksey-11080811.html

## Project Structure

- `loader.py` – Fetches URLs, cleans text, chunks content, and persists embeddings in Chroma.
- `rag.py` – Loads the persisted vector store and answers questions with OpenAI + LangChain RetrievalQA.
- `ui_app.py` – Streamlit front-end tying ingestion and Q&A together.
- `config.py` – Central place for environment variable names and model/persist settings.
- `requirements.txt` – Python dependencies.
