import bcrypt


def generate_hash(password):
    byte_password = password.encode("utf-8")
    salt = bcrypt.gensalt()
    hashed = bcrypt.hashpw(byte_password, salt)
    return hashed.decode("utf-8")


def is_valid_hash(password, hashed):
    return bcrypt.checkpw(password.encode("utf-8"), hashed.encode("utf-8"))


h1 = generate_hash("Magic1234")
h2 = generate_hash("Magic1234")
print("Same hash twice?", h1 == h2)
print("Right password:", is_valid_hash("Magic1234", h1))
print("Wrong password:", is_valid_hash("Wrong1234", h1))
