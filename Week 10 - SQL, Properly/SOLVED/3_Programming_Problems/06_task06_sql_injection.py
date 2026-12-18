# Run 03_task03_insert_add_user.py first.
import sqlite3


def get_user(conn, username):
    return conn.execute("SELECT * FROM users WHERE username = ?", (username,)).fetchall()


def get_user_unsafe(conn, username):
    sql = f"SELECT * FROM users WHERE username = '{username}'"      # DANGEROUS
    return conn.execute(sql).fetchall()


conn = sqlite3.connect("lab_week9.db")
attack = "' OR '1'='1"

print("Unsafe, normal input 'alice':", get_user_unsafe(conn, "alice"))
print("Unsafe, attack input:        ", get_user_unsafe(conn, attack))
print("Safe,   attack input:        ", get_user(conn, attack))
conn.close()

# Why: the unsafe version pastes the input into the SQL text. The quote ends the string and
# OR '1'='1' becomes part of the query. That is always true, so every user comes back.
# With a ? placeholder the input is only ever data: nobody is called "' OR '1'='1", so nothing comes back.
