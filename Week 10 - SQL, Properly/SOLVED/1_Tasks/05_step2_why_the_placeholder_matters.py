import sqlite3

conn = sqlite3.connect(":memory:")
cur = conn.cursor()
cur.execute("CREATE TABLE pets (id INTEGER PRIMARY KEY AUTOINCREMENT, name TEXT NOT NULL, kind TEXT, age INTEGER)")
cur.executemany("INSERT INTO pets (name, kind, age) VALUES (?, ?, ?)", [("Rex", "dog", 4), ("Mia", "cat", 2)])
conn.commit()

typed = "nobody' OR '1'='1"

cur.execute(f"SELECT * FROM pets WHERE name = '{typed}'")          # f-string: DANGEROUS
print("f-string returned:    ", cur.fetchall())

cur.execute("SELECT * FROM pets WHERE name = ?", (typed,))         # placeholder: safe
print("placeholder returned: ", cur.fetchall())
conn.close()
