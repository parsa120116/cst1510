# Runs the lab's checks on CST1510_CW2/auth.py, using a temporary users file.
import sys
import tempfile
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent / "CST1510_CW2"))
import auth

test_file = Path(tempfile.mkdtemp()) / "users.txt"

checks = [
    (auth.login_user("nobody", "whatever1", test_file)[0] is False, "login before any user exists does not crash"),
    (auth.register_user("anna", "short", test_file)[0] is False, "a password under 8 characters is refused"),
    (auth.register_user("anna", "longenough1", test_file)[0] is True, "register works"),
    (auth.register_user("Anna", "longenough1", test_file)[0] is False, "a duplicate username is refused (even with a capital)"),
    (auth.login_user("anna", "longenough1", test_file)[0] is True, "the right password is accepted"),
    (auth.login_user("anna", "wrong-password", test_file)[0] is False, "the wrong password is refused"),
    ("longenough1" not in test_file.read_text(), "the plain password is not in the file"),
]
for passed, description in checks:
    print("PASS" if passed else "FAIL", "-", description)
