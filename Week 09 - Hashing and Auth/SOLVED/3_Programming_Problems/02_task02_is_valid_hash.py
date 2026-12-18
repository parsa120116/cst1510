import bcrypt


def generate_hash(psw):
    return bcrypt.hashpw(psw.encode("utf-8"), bcrypt.gensalt()).decode("utf-8")


def is_valid_hash(psw, hash_str):
    return bcrypt.checkpw(psw.encode("utf-8"), hash_str.encode("utf-8"))


stored = generate_hash("Magic123")
print("Correct password:", is_valid_hash("Magic123", stored))
print("Wrong password:", is_valid_hash("magic123", stored))
