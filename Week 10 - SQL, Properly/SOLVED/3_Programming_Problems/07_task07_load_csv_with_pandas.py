import sqlite3

import pandas as pd

# 1. a small CSV file
pd.DataFrame({
    "incident_id": [1, 2, 3],
    "severity": ["High", "Critical", "Low"],
    "category": ["Phishing", "Ransomware", "Policy"],
    "status": ["Open", "In Progress", "Closed"],
    "description": [
        "Staff member clicked a fake login link",
        "File server encrypted by ransomware",
        "Password written on a sticky note",
    ],
}).to_csv("sample_incidents.csv", index=False)

# 2. CSV -> DataFrame
data = pd.read_csv("sample_incidents.csv")
print(data)

# 3. DataFrame -> SQLite table
conn = sqlite3.connect("lab_week9.db")
data.to_sql("cyber_incidents", conn, if_exists="replace", index=False)

# 4. table -> DataFrame
back = pd.read_sql("SELECT * FROM cyber_incidents", conn)
print(back)
conn.close()
