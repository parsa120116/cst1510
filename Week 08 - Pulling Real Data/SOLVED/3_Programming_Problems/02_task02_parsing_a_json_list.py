import requests

response = requests.get("https://jsonplaceholder.typicode.com/users", timeout=10)
users = response.json()

for user in users:
    print(f"{user['name']} - {user['email']}")

print("Total users:", len(users))
