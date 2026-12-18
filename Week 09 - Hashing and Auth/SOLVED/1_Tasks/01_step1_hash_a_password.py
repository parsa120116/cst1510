import bcrypt

password = "Magic1234"
byte_password = password.encode("utf-8")
salt = bcrypt.gensalt()
hashed = bcrypt.hashpw(byte_password, salt)

print("Bytes:  ", byte_password)
print("Hash:   ", hashed)
print("As text:", hashed.decode("utf-8"))

# Exercise: hash the same password three times.
# The hash is different every time because gensalt() makes a new random salt each time.
for _ in range(3):
    print(bcrypt.hashpw(byte_password, bcrypt.gensalt()).decode("utf-8"))

# Exercise: a different password
print(bcrypt.hashpw("Hello5678".encode("utf-8"), bcrypt.gensalt()).decode("utf-8"))
