# Shows exactly what the AI is told about the data.
import os
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent / "CST1510_CW2"))

from app_model.ai import ask_ai, build_data_summary
from app_model.db import connect_database
from app_model.records import get_all_records, load_csv

conn = connect_database()
try:
    data = get_all_records(conn)
except Exception:          # no records table yet: load raw.csv first (what load_data.py does)
    load_csv(conn, Path(__file__).parent / "CST1510_CW2" / "DATA" / "raw.csv")
    data = get_all_records(conn)
conn.close()
print(build_data_summary(data))

api_key = os.environ.get("AI_API_KEY", "")
if api_key:
    print(ask_ai("What is the average of the first numeric column?", data, api_key))
else:
    print("\nNo key in AI_API_KEY: the real question was skipped.")
