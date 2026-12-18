import bcrypt

hashed = bcrypt.hashpw("Magic1234".encode("utf-8"), bcrypt.gensalt())

print(bcrypt.checkpw("Magic1234".encode("utf-8"), hashed))      # right password -> True
print(bcrypt.checkpw("Wrong1234".encode("utf-8"), hashed))      # wrong password -> False

# Exercise: swap the two arguments (hash first, password second)
try:
    print(bcrypt.checkpw(hashed, "Magic1234".encode("utf-8")))
except ValueError as error:
    print("Error when swapped:", error)       # ValueError: Invalid salt
