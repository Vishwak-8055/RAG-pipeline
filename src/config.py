"""Reliable configuration utilities for the RAG pipeline."""

import os
from pathlib import Path
from dotenv import load_dotenv

BASE_DIR = Path(__file__).resolve().parent.parent
load_dotenv(BASE_DIR / ".env")


class ConfigurationError(ValueError):
    """Raised when required configuration is invalid."""


def read_setting(name, default=None):
    value = os.getenv(name, default)
    return value.strip() if value is not None else None


PROJECT_ID = read_setting("GCP_PROJECT_ID")
REGION = read_setting("GCP_REGION", "us-central1")
EMBEDDING_MODEL = read_setting(
    "EMBEDDING_MODEL", "text-embedding-004"
)
LLM_MODEL = read_setting("LLM_MODEL", "gemini-pro")


def validate_config():
    """Validate required cloud configuration."""
    settings = {
        "GCP_PROJECT_ID": PROJECT_ID,
        "GCP_REGION": REGION,
        "EMBEDDING_MODEL": EMBEDDING_MODEL,
        "LLM_MODEL": LLM_MODEL,
    }

    missing = [
        name for name, value in settings.items()
        if not value
    ]

    if missing:
        raise ConfigurationError(
            "Missing configuration: " + ", ".join(missing)
        )


def get_storage_bucket() -> str:
    """Return the configured or derived storage bucket."""
    bucket = read_setting("FAISS_BUCKET")

    if bucket:
        return bucket

    if not PROJECT_ID:
        raise ConfigurationError(
            "Set FAISS_BUCKET or GCP_PROJECT_ID."
        )

    return f"{PROJECT_ID}-faiss-index"
