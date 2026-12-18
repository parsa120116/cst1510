import requests

response = requests.get(
    "https://jsonplaceholder.typicode.com/posts",
    params={"userId": 1},
    timeout=10,
)
posts = response.json()

print("User 1 has", len(posts), "posts:")
for post in posts:
    print("-", post["title"])
