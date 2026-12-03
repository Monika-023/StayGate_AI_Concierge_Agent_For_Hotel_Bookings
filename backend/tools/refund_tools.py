from backend.database.connections import db
from backend.utils import logger, make_id
from backend.mcp_server import mcp
from datetime import datetime
import sqlite3

MAX_REFUND_LIMIT = 5000


def refund_validation(amount: float):
    if isinstance(amount, bool):
        return {"success": False, "message": "Refund amount must be a valid number."}
    try:
        amount = float(amount)
    except (TypeError, ValueError):
        return {"success": False, "message": "Refund amount must be a valid number."}
    if amount <= 0:
        return {"success": False, "message": "Refund amount must be greater than zero."}
    if amount > MAX_REFUND_LIMIT:
        return {
            "success": False,
            "message": f"Maximum permitted refund is Rs. {MAX_REFUND_LIMIT}.",
        }
    return {"success": True, "validated_amount": amount}


@mcp.tool()
def validate_refund_amount(amount: float):
    """Validate a refund amount. Maximum allowed is Rs. 5000."""
    return refund_validation(amount)


@mcp.tool()
def raise_refund(booking_id: str, amount: float):
    """Create a pending refund request for an existing booking."""
    result = refund_validation(amount)
    if not result["success"]:
        return result
    amount = result["validated_amount"]
    refund_id = make_id("RF")

    try:
        with db() as conn:
            conn.execute("BEGIN IMMEDIATE")
            booking = conn.execute(
                "SELECT * FROM bookings WHERE UPPER(booking_id) = UPPER(?)",
                (booking_id.strip(),),
            ).fetchone()

            if booking is None:
                return {"success": False, "message": "Booking ID not found."}
            if amount > booking["amount"]:
                return {
                    "success": False,
                    "message": "Refund cannot exceed the original booking amount.",
                }

            already_requested = conn.execute(
                """SELECT COALESCE(SUM(amount), 0) FROM refunds
                   WHERE booking_id = ?
                   AND status IN ('pending', 'approved', 'processed')""",
                (booking["booking_id"],),
            ).fetchone()[0]
            remaining = booking["amount"] - already_requested

            if amount > remaining:
                return {
                    "success": False,
                    "message": "Refund exceeds the remaining refundable balance.",
                    "remaining_refundable": remaining,
                }

            conn.execute(
                "INSERT INTO refunds VALUES (?, ?, ?, ?, ?)",
                (
                    refund_id, booking["booking_id"], amount, "pending",
                    datetime.now().isoformat(timespec="seconds"),
                ),
            )
            refund = conn.execute(
                "SELECT * FROM refunds WHERE refund_id = ?", (refund_id,)
            ).fetchone()

        logger.info("Refund created: %s", refund_id)
        return {
            "success": True,
            "message": "Refund request submitted successfully.",
            "refund": dict(refund),
        }
    except sqlite3.Error:
        logger.exception("Refund database error")
        return {"success": False, "message": "Database error while raising refund."}


@mcp.tool()
def check_refund_status(refund_id: str):
    """Check a refund using its refund ID."""
    with db() as conn:
        row = conn.execute(
            "SELECT * FROM refunds WHERE UPPER(refund_id) = UPPER(?)",
            (refund_id.strip(),),
        ).fetchone()
    if row is None:
        return {"success": False, "message": "Refund ID not found."}
    return {"success": True, "refund": dict(row)}
