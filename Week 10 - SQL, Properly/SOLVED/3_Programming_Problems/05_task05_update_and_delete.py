# Run 03_task03_insert_add_user.py first.
import sqlite3


def update_role(conn, username, new_role):
    conn.execute("UPDATE users SET role = ? WHERE username = ?", (new_role, username))
    conn.commit()


def delete_user(conn, username):
    conn.execute("DELETE FROM users WHERE username = ?", (username,))
    conn.commit()


conn = sqlite3.connect("lab_week9.db")
update_role(conn, "bob", "moderator")
delete_user(conn, "charlie")

print("Remaining users:")
for user in conn.execute("SELECT * FROM users").fetchall():
    print("   ", user)
conn.close()
