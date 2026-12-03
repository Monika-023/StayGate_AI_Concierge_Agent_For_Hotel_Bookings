import sqlite3
from datetime import date, datetime
from backend.utils import logger, make_id
from backend.database.connections import db
from backend.mcp_server import mcp

@mcp.tool()
def get_booking(booking_id: str):
    """Find booking details using a booking ID."""
    with db() as conn:
        row = conn.execute(
            "SELECT * FROM bookings WHERE UPPER(booking_id) = UPPER(?)",
            (booking_id.strip(),),
        ).fetchone()
    if row is None:
        return {"success": False, "message": "Booking ID not found."}
    return {"success": True, "booking": dict(row)}


@mcp.tool()
def check_in(booking_id: str):
    """Check in a guest on the booking's check-in date."""
    try:
        with db() as conn:
            conn.execute("BEGIN IMMEDIATE")
            booking = conn.execute(
                "SELECT * FROM bookings WHERE UPPER(booking_id) = UPPER(?)",
                (booking_id.strip(),),
            ).fetchone()

            if booking is None:
                return {"success": False, "message": "Booking not found."}
            if booking["status"] == "checked_in":
                return {"success": False, "message": "Guest is already checked in."}
            if booking["status"] != "confirmed":
                return {"success": False, "message": "Booking is not eligible for check-in."}
            if date.today().isoformat() != booking["check_in_date"]:
                return {
                    "success": False,
                    "message": f"Check-in is allowed only on {booking['check_in_date']}.",
                }

            conn.execute(
                "UPDATE bookings SET status = 'checked_in' WHERE booking_id = ?",
                (booking["booking_id"],),
            )
            updated = conn.execute(
                "SELECT * FROM bookings WHERE booking_id = ?",
                (booking["booking_id"],),
            ).fetchone()

        return {
            "success": True,
            "message": "Hotel check-in successful.",
            "booking": dict(updated),
        }
    except sqlite3.Error:
        logger.exception("Check-in database error")
        return {"success": False, "message": "Database error during check-in."}

@mcp.tool()
def cancel_booking(booking_id: str):
    """Cancel an existing hotel booking."""

    with db() as conn:
        conn.execute("BEGIN IMMEDIATE")

        booking = conn.execute(
            "SELECT * FROM bookings WHERE UPPER(booking_id) = UPPER(?)",
            (booking_id.strip(),),
        ).fetchone()

        if booking is None:
            return {
                "success": False,
                "message": "Booking ID not found."
            }

        if booking["status"] == "cancelled":
            return {
                "success": False,
                "message": "Booking is already cancelled."
            }

        if booking["status"] == "checked_in":
            return {
                "success": False,
                "message": "Cannot cancel a booking after check-in."
            }

        conn.execute(
            "UPDATE bookings SET status = 'cancelled' WHERE booking_id = ?",
            (booking["booking_id"],),
        )

        conn.execute(
            "UPDATE rooms SET available = available + 1 WHERE room_id = ?",
            (booking["room_id"],),
        )

    logger.info("Booking cancelled: %s", booking_id)

    return {
        "success": True,
        "message": "Booking cancelled successfully.",
        "booking_id": booking_id,
        "status": "cancelled"
    }
