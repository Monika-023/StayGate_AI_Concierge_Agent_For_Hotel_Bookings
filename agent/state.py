import os
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parents[1]

DATA_DIR = Path(
    os.getenv("APP_DATA_DIR", str(PROJECT_ROOT / "data"))
)
DATA_DIR.mkdir(parents=True, exist_ok=True)

CHECKPOINT_DB = DATA_DIR / "checkpoints.sqlite"
