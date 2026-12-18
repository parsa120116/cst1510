import tempfile
from pathlib import Path

import bcrypt


def generate_hash(password):
    return bcrypt.hashpw(password.encode("utf-8"), bcrypt.gensalt()).decode("utf-8")


practice = Path(tempfile.mkdtemp()) / "practice_users.txt"
print("File exists yet?", practice.exists())

with open(practice, "a") as file:
    file.write(f"sam,{generate_hash('Magic1234')}\n")

with open(practice, "r") as file:
    for line in file:
        name, stored_hash = line.strip().split(",", 1)
        print(name, "->", stored_hash[:20] + "...")

# Exercise: add alex, then print only the usernames
with open(practice, "a") as file:
    file.write(f"alex,{generate_hash('Alex2024pass')}\n")

with open(practice, "r") as file:
    for line in file:
        name, _ = line.strip().split(",", 1)
        print(name)
