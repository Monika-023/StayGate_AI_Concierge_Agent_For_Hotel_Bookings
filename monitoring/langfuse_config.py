from pathlib import Path
from dotenv import load_dotenv
from langfuse import get_client

PROJECT_ROOT = Path(__file__).resolve().parents[1]

load_dotenv(PROJECT_ROOT / ".env")

langfuse = get_client()