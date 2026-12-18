import os

import bcrypt


def generate_hash(psw):
    return bcrypt.hashpw(psw.encode("utf-8"), bcrypt.gensalt()).decode("utf-8")


def is_valid_hash(psw, hash_str):
    return bcrypt.checkpw(psw.encode("utf-8"), hash_str.encode("utf-8"))


def register_user(name, password, filepath="lab_users.txt"):
    with open(filepath, "a") as file:
        file.write(f"{name},{generate_hash(password)}\n")


def login_user(name, password, filepath="lab_users.txt"):
    if not os.path.exists(filepath):
        return False
    with open(filepath, "r") as file:
        for line in file:
            stored_name, stored_hash = line.strip().split(",", 1)
            if stored_name == name and is_valid_hash(password, stored_hash):
                return True
    return False


# start from an empty file each time the test runs
if os.path.exists("lab_users.txt"):
    os.remove("lab_users.txt")

register_user("alice", "AlicePass1")
register_user("bob", "BobPass22")

print("alice, correct password:", login_user("alice", "AlicePass1"))
print("alice, wrong password:", login_user("alice", "wrong"))
print("unknown user:", login_user("charlie", "AlicePass1"))
