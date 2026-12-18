import requests

response = requests.get("https://jsonplaceholder.typicode.com/posts/1", timeout=10)
print("Status code:", response.status_code)

post = response.json()
print("Title:", post["title"])
