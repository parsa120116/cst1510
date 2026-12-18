import bcrypt


def generate_hash(psw):
    byte_psw = psw.encode("utf-8")
    salt = bcrypt.gensalt()
    hashed = bcrypt.hashpw(byte_psw, salt)
    return hashed.decode("utf-8")


first = generate_hash("Magic123")
second = generate_hash("Magic123")
print(first)
print(second)
print("Are they the same?", first == second)     # False: each one has a different salt
