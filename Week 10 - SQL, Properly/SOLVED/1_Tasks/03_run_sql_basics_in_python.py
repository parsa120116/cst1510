# Runs 01_sql_basics.sql and 02_sql_basics_exercises.sql in a temporary database and prints every result.
import sqlite3
from pathlib import Path

folder = Path(__file__).parent
conn = sqlite3.connect(":memory:")

for name in ["01_sql_basics.sql", "02_sql_basics_exercises.sql"]:
    print("=====", name)
    script = (folder / name).read_text()
    for statement in script.split(";"):
        lines = [line for line in statement.splitlines() if not line.strip().startswith("--")]
        sql = "\n".join(lines).strip()
        if not sql:
            continue
        rows = conn.execute(sql).fetchall()
        conn.commit()
        if sql.upper().startswith("SELECT"):
            print(sql.splitlines()[0])
            for row in rows:
                print("   ", row)
