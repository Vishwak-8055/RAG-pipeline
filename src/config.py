# Configuration utilities for the RAG pipeline
import os
from pathlib import Path
from dotenv import load_dotenv

load_dotenv()

BASE_DIR = Path(__file__).resolve().parent.parent

# Environment variables
PROJECT_ID = os.getenv("GCP_PROJECT_ID")
REGION = os.getenv("GCP_REGION", "us-central1")
EMBEDDING_MODEL = os.getenv("EMBEDDING_MODEL", "text-embedding-004")
LLM_MODEL = os.getenv("LLM_MODEL", "gemini-pro")

def get_storage_bucket() -> str:
    """Return the Cloud Storage bucket name for persisting indexes."""
    return os.getenv("FAISS_BUCKET", f"{PROJECT_ID}-faiss-index")
