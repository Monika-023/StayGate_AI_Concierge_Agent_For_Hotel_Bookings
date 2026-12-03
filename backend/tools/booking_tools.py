import sqlite3
from datetime import date, datetime
from backend.utils import logger, make_id
from backend.database.connections import db
from backend.mcp_server import mcp

@mcp.tool()
def create_booking(
    customer_name: str,
    room_type: str,
    check_in_date: str,
    check_out_date: str,
):
    """Create a booking. Dates must be YYYY-MM-DD."""
    if not customer_name or not customer_name.strip():
        return {"success": False, "message": "Customer name cannot be empty."}

    try:
        check_in = date.fromisoformat(check_in_date)
        check_out = date.fromisoformat(check_out_date)
    except (TypeError, ValueError):
        return {"success": False, "message": "Dates must use YYYY-MM-DD format."}

    if check_in < date.today() or check_out <= check_in:
        return {"success": False, "message": "Invalid check-in or check-out dates."}

    nights = (check_out - check_in).days
    booking_id = make_id("BK")

    try:
        with db() as conn:
            conn.execute("BEGIN IMMEDIATE")
            room = conn.execute(
                "SELECT * FROM rooms WHERE LOWER(room_type) = LOWER(?)",
                (room_type.strip(),),
            ).fetchone()

            if room is None:
                return {"success": False, "message": "Room type not found."}
            if room["available"] < 1:
                return {"success": False, "message": "No rooms currently available."}
            
            active_rooms = conn.execute("""
                SELECT room_number
                FROM bookings
                WHERE room_id = ?
                AND status IN ('confirmed', 'checked_in')
            """, (room["room_id"],)).fetchall()

            used_numbers = {row["room_number"] for row in active_rooms}

            total_rooms = room["available"] + len(active_rooms)

            room_number = next(
                (n for n in range(1, total_rooms + 1) if n not in used_numbers),
                None
            )

            if room_number is None:
                return {"success": False, "message": "No rooms currently available."}

            conn.execute(
                "UPDATE rooms SET available = available - 1 WHERE room_id = ?",
                (room["room_id"],),
            )
            conn.execute(
                """INSERT INTO bookings (
                    booking_id, customer_name, room_id, room_type,
                    check_in_date, check_out_date, number_of_nights,
                    amount, status, created_at, room_number
                ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)""",
                (
                    booking_id, customer_name.strip(), room["room_id"],
                    room["room_type"], check_in.isoformat(), check_out.isoformat(),
                    nights, room["price"] * nights, "confirmed",
                    datetime.now().isoformat(timespec="seconds"),
                    room_number,
                ),
            )
            booking = conn.execute(
                "SELECT * FROM bookings WHERE booking_id = ?", (booking_id,)
            ).fetchone()

        logger.info("Booking created: %s", booking_id)
        return {
            "success": True,
            "message": "Hotel booking created successfully.",
            "booking": dict(booking),
        }
    except sqlite3.Error:
        logger.exception("Booking database error")
        return {"success": False, "message": "Database error while creating booking."}
