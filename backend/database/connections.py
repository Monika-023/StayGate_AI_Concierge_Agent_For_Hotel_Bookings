import sqlite3
from contextlib import contextmanager
from pathlib import Path


# Database configuration
BASE_DIR = Path(__file__).resolve().parents[1]
DB_PATH = BASE_DIR / "hotel_database.db"


@contextmanager
def db():
    conn = sqlite3.connect(DB_PATH, timeout=30)
    conn.row_factory = sqlite3.Row
    conn.execute("PRAGMA foreign_keys = ON")

    try:
        yield conn
        conn.commit()

    except Exception:
        conn.rollback()
        raise

    finally:
        conn.close()