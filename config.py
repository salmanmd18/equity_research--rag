"""Configuration utilities for the Equity RAG project."""

from __future__ import annotations

import logging
import os
from typing import Optional

from dotenv import load_dotenv

OPENAI_API_KEY_ENV = "OPENAI_API_KEY"
EMBEDDING_MODEL_NAME = "text-embedding-3-small"
PERSIST_DIRECTORY = "data/chroma"

_logger = logging.getLogger(__name__)
_key_loaded = False


def get_openai_key() -> str:
    """Return the OpenAI API key from the environment or raise a helpful error."""
    global _key_loaded
    load_dotenv()
    api_key: Optional[str] = os.getenv(OPENAI_API_KEY_ENV)
    if not api_key:
        raise EnvironmentError(
            f"OpenAI API key not found. Set {OPENAI_API_KEY_ENV} in your .env file."
        )
    if not _key_loaded:
        _logger.info("✅ OpenAI API key loaded from environment.")
        _key_loaded = True
    return api_key
