# Run 02_task02_create_table.py first.
import sqlite3


def add_user(conn, username, password_hash, role="user"):
    conn.execute(
        "INSERT INTO users (username, password_hash, role) VALUES (?, ?, ?)",
        (username, password_hash, role),
    )
    conn.commit()


conn = sqlite3.connect("lab_week9.db")
conn.execute("DELETE FROM users")       # empty it so this file can be run again
conn.commit()

add_user(conn, "alice", "hash_a", "admin")
add_user(conn, "bob", "hash_b")
add_user(conn, "charlie", "hash_c")
print("Added alice, bob and charlie")
conn.close()
