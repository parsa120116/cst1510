# The lab's checks on the app_model package, using a temporary database.
import sys
import tempfile
from pathlib import Path

PROJECT = Path(__file__).parent / "CST1510_CW2"
sys.path.insert(0, str(PROJECT))

from app_model.db import connect_database
from app_model.records import add_record, count_records, delete_record, get_all_records, get_columns, load_csv, search_records, update_record
from app_model.schema import create_user_table
from app_model.users import get_user, login_user, register_user

test_db = connect_database(Path(tempfile.mkdtemp()) / "test.db")
create_user_table(test_db)

rows = load_csv(test_db, PROJECT / "DATA" / "raw.csv")
columns = get_columns(test_db)
text_col = get_all_records(test_db).select_dtypes(exclude="number").columns[0]
sample = str(get_all_records(test_db)[text_col].dropna().iloc[0])[:3]
number_col = [c for c in get_all_records(test_db).select_dtypes("number").columns if c != "row_id"][0]

add_record(test_db, {text_col: "TEST ROW"})
new_id = int(get_all_records(test_db).iloc[-1]["row_id"])
update_record(test_db, new_id, number_col, 123)
changed = get_all_records(test_db).query("row_id == @new_id").iloc[0][number_col]
delete_record(test_db, new_id)

try:
    search_records(test_db, "not_a_column; DROP TABLE users", "x")
    blocked = False
except ValueError:
    blocked = True

checks = [
    (register_user(test_db, "anna", "short")[0] is False, "a short password is refused"),
    (register_user(test_db, "anna", "longenough1")[0] is True, "register works"),
    (register_user(test_db, "Anna", "longenough1")[0] is False, "a duplicate username is refused"),
    (login_user(test_db, "anna", "longenough1")[0] is True, "the right password is accepted"),
    (login_user(test_db, "anna", "wrong-password")[0] is False, "the wrong password is refused"),
    (get_user(test_db, "anna")[2] != "longenough1", "the stored value is a hash, not the password"),
    (rows == count_records(test_db) and rows >= 50, f"{rows} rows loaded from raw.csv"),
    (len(search_records(test_db, text_col, sample)) >= 1, f"search found rows with '{sample}' in {text_col}"),
    (changed == 123, f"update changed {number_col}"),
    (count_records(test_db) == rows, "delete put the row count back"),
    (blocked, "a made-up column name is refused"),
]
for passed, description in checks:
    print("PASS" if passed else "FAIL", "-", description)
