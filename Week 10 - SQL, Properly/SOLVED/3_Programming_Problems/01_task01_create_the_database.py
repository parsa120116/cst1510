import os
import sqlite3

DB_FILE = "lab_week9.db"

if os.path.exists(DB_FILE):
    os.remove(DB_FILE)          # recreate it fresh

conn = sqlite3.connect(DB_FILE)
print("Connected to", DB_FILE)
conn.close()
