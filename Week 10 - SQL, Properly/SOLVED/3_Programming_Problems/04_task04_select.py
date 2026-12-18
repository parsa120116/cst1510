# Run 03_task03_insert_add_user.py first.
import sqlite3


def get_all_users(conn):
    return conn.execute("SELECT * FROM users").fetchall()


def get_user(conn, username):
    return conn.execute("SELECT * FROM users WHERE username = ?", (username,)).fetchone()


conn = sqlite3.connect("lab_week9.db")
print("All users:", get_all_users(conn))
print("bob:", get_user(conn, "bob"))
print("unknown:", get_user(conn, "nobody"))
conn.close()
