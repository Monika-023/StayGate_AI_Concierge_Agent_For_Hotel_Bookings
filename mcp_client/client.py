import sys
from pathlib import Path

from langchain_mcp_adapters.client import MultiServerMCPClient

SERVER_PATH = Path(__file__).resolve().parents[1] / "backend" / "server.py"

mcp_client = MultiServerMCPClient(
    {
        "hotel": {
            "transport": "stdio",
            "command": sys.executable,
            "args": [str(SERVER_PATH)]
        }
    }
)