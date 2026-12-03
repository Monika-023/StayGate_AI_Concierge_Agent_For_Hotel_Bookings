from backend.database.connections import db

with db() as conn:
    conn.execute("BEGIN IMMEDIATE")

    # Cancel all bookings
    conn.execute("""
        UPDATE bookings
        SET status = 'cancelled'
    """)

    # Restore original room inventory
    conn.execute("""
        UPDATE rooms SET available = 5
        WHERE room_type IN ('Standard')
    """)

    conn.execute("""
            UPDATE rooms SET available = 5
            WHERE room_type IN ('Deluxe')
        """)

    conn.execute("""
        UPDATE rooms SET available = 3
        WHERE room_type = 'Suite'
    """)

print("All bookings cancelled and room inventory restored.")