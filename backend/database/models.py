from backend.database.connections import db


def init_db():
    with db() as conn:
        conn.executescript("""
            CREATE TABLE IF NOT EXISTS hotels (
                hotel_id TEXT PRIMARY KEY,
                name TEXT NOT NULL,
                location TEXT NOT NULL,
                rating INTEGER NOT NULL,
                description TEXT NOT NULL
            );

            CREATE TABLE IF NOT EXISTS rooms (
                room_id TEXT PRIMARY KEY,
                room_type TEXT UNIQUE NOT NULL,
                price REAL NOT NULL,
                available INTEGER NOT NULL
            );

            CREATE TABLE IF NOT EXISTS bookings (
                booking_id TEXT PRIMARY KEY,
                customer_name TEXT NOT NULL,
                room_id TEXT NOT NULL,
                room_type TEXT NOT NULL,
                check_in_date TEXT NOT NULL,
                check_out_date TEXT NOT NULL,
                number_of_nights INTEGER NOT NULL,
                amount REAL NOT NULL,
                status TEXT NOT NULL,
                created_at TEXT NOT NULL,
                FOREIGN KEY(room_id) REFERENCES rooms(room_id)
            );

            CREATE TABLE IF NOT EXISTS refunds (
                refund_id TEXT PRIMARY KEY,
                booking_id TEXT NOT NULL,
                amount REAL NOT NULL,
                status TEXT NOT NULL,
                created_at TEXT NOT NULL,
                FOREIGN KEY(booking_id) REFERENCES bookings(booking_id)
            );
        """)
        columns = [
            row["name"]
            for row in conn.execute("PRAGMA table_info(bookings)").fetchall()
    ]

        if "room_number" not in columns:
            conn.execute("ALTER TABLE bookings ADD COLUMN room_number INTEGER")

        conn.executemany(
            "INSERT OR IGNORE INTO hotels VALUES (?, ?, ?, ?, ?)",
            [
                ("HT101", "Grand Palace Hotel", "Hyderabad", 5,
                 "Luxury hotel with premium facilities"),
                ("HT102", "City Comfort Inn", "Hyderabad", 4,
                 "Comfortable and affordable accommodation"),
            ],
        )

        conn.executemany(
            "INSERT OR IGNORE INTO rooms VALUES (?, ?, ?, ?)",
            [
                ("RM101", "Standard", 1500, 5),
                ("RM102", "Deluxe", 3000, 5),
                ("RM103", "Suite", 5000, 3),
            ],
        )
      