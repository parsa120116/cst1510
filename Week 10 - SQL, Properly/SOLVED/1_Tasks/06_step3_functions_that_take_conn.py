import sqlite3


def create_pets_table(conn):
    cur = conn.cursor()
    cur.execute("CREATE TABLE IF NOT EXISTS pets2 (id INTEGER PRIMARY KEY AUTOINCREMENT, name TEXT NOT NULL UNIQUE, age INTEGER)")
    conn.commit()


def add_pet(conn, name, age):
    cur = conn.cursor()
    cur.execute("INSERT INTO pets2 (name, age) VALUES (?, ?)", (name, age))
    conn.commit()


def get_pet(conn, name):
    cur = conn.cursor()
    cur.execute("SELECT * FROM pets2 WHERE name = ?", (name,))
    return cur.fetchone()


conn = sqlite3.connect(":memory:")
create_pets_table(conn)
add_pet(conn, "Rex", 4)
print(get_pet(conn, "Rex"))
print(get_pet(conn, "Nobody"))

try:
    add_pet(conn, "Rex", 9)
except sqlite3.IntegrityError as error:
    print("Caught:", error)
conn.close()
