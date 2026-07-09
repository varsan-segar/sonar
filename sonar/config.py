import os
from pathlib import Path
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# Base directories
BASE_DIR = Path(__file__).resolve().parent.parent
DATA_DIR = BASE_DIR / "data"
RAW_DATA_DIR = DATA_DIR / "raw"
PROCESSED_DATA_DIR = DATA_DIR / "processed"
VERIFIED_DATA_DIR = DATA_DIR / "verified"
CACHE_DIR = DATA_DIR / "cache"

# Ensure directories exist
for d in [RAW_DATA_DIR, PROCESSED_DATA_DIR, VERIFIED_DATA_DIR, CACHE_DIR]:
    d.mkdir(parents=True, exist_ok=True)

# API Keys
COMPOSIO_API_KEY = os.getenv("COMPOSIO_API_KEY")
OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")

# Other config
LLM_MODEL = os.getenv("LLM_MODEL", "gpt-4o")
MAX_CONCURRENT_RESEARCH = int(os.getenv("MAX_CONCURRENT_RESEARCH", "5"))
