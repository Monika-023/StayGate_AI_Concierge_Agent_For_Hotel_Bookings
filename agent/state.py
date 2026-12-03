
from pathlib import Path

# Project root directory
PROJECT_ROOT = Path(__file__).resolve().parents[1]

# Separate database for LangGraph checkpoints
CHECKPOINT_DB = PROJECT_ROOT / "checkpoints.sqlite"
