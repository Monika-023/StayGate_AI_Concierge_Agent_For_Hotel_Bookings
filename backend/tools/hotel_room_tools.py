
from backend.database.connections import db
from backend.mcp_server import mcp

# Hotel and room tools
@mcp.tool()
def get_hotels():
    """Return the list of hotels."""
    with db() as conn:
        rows = conn.execute(
            "SELECT * FROM hotels ORDER BY hotel_id"
        ).fetchall()
    return {"success": True, "hotels": [dict(row) for row in rows]}


@mcp.tool()
def get_room_types():
    """Return room types, prices, and remaining stock."""
    with db() as conn:
        rows = conn.execute(
            "SELECT * FROM rooms ORDER BY room_id"
        ).fetchall()
    return {"success": True, "rooms": [dict(row) for row in rows]}
    print([dict(row) for row in rows])


@mcp.tool()
def check_room_availability(room_type: str):
    """Check current stock for a room type."""
    with db() as conn:
        row = conn.execute(
            "SELECT * FROM rooms WHERE LOWER(room_type) = LOWER(?)",
            (room_type.strip(),),
        ).fetchone()

    if row is None:
        return {"success": False, "message": "Room type not found."}

    return {"success": True, "room": dict(row)}
