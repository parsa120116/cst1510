import sqlite3

conn = sqlite3.connect("lab_week9.db")
conn.execute("""
    CREATE TABLE IF NOT EXISTS users (
        id            INTEGER PRIMARY KEY AUTOINCREMENT,
        username      TEXT NOT NULL UNIQUE,
        password_hash TEXT NOT NULL,
        role          TEXT DEFAULT 'user'
    )
""")
conn.commit()
print("users table created")
conn.close()
