import sqlite3
from pathlib import Path

import pandas as pd

raw_csv = Path(__file__).parent / "CST1510_CW2" / "DATA" / "raw.csv"

practice = sqlite3.connect(":memory:")
df = pd.read_csv(raw_csv)
df.to_sql("records", practice, if_exists="replace", index=False)

print(pd.read_sql("SELECT * FROM records LIMIT 5", practice))

# Exercise 1: count the rows
print(pd.read_sql("SELECT COUNT(*) AS rows FROM records", practice))

# Exercise 2: only the rows where cases is above the average
above = pd.read_sql(
    "SELECT country, continent, cases FROM records WHERE cases > (SELECT AVG(cases) FROM records) ORDER BY cases DESC",
    practice,
)
print(above)
practice.close()
