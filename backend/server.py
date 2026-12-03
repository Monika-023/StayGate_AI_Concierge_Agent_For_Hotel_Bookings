import logging
import sys
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(PROJECT_ROOT))

from backend.database.models import init_db
from backend.mcp_server import mcp
from backend.utils import logger


BASE_DIR = Path(__file__).resolve().parent

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s | %(levelname)s | %(message)s",
    handlers=[
        logging.FileHandler(
            BASE_DIR / "hotel_backend.log",
            encoding="utf-8"
        ),
        logging.StreamHandler(sys.stderr),
    ],
    force=True,
)
init_db()

# Importing these modules registers their decorated functions on the shared MCP server.
from backend.tools import booking_tools, checkin_cancel_tools, hotel_room_tools, refund_tools  # noqa: E402,F401

# Start server
if __name__ == "__main__":
    logger.info("Starting Hotel Booking MCP Server")
    mcp.run(transport="stdio")
