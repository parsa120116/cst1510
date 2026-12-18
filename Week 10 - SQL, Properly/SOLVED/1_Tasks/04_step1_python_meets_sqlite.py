import sqlite3

conn = sqlite3.connect(":memory:")
cur = conn.cursor()
cur.execute("CREATE TABLE pets (id INTEGER PRIMARY KEY AUTOINCREMENT, name TEXT NOT NULL, kind TEXT, age INTEGER)")
cur.execute("INSERT INTO pets (name, kind, age) VALUES (?, ?, ?)", ("Rex", "dog", 4))
cur.execute("INSERT INTO pets (name, kind, age) VALUES (?, ?, ?)", ("Mia", "cat", 2))
conn.commit()

cur.execute("SELECT * FROM pets WHERE age > ?", (3,))
print(cur.fetchall())

# Exercise: add a third pet, then show only the cats
cur.execute("INSERT INTO pets (name, kind, age) VALUES (?, ?, ?)", ("Luna", "cat", 5))
conn.commit()
cur.execute("SELECT * FROM pets WHERE kind = ?", ("cat",))
print(cur.fetchall())
conn.close()
