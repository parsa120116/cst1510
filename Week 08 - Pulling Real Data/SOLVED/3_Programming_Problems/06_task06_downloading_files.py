import os

import requests

image = requests.get("https://httpbin.org/image/png", timeout=10)
with open("downloaded.png", "wb") as file:
    file.write(image.content)

text = requests.get("https://httpbin.org/robots.txt", timeout=10)
with open("robots.txt", "wb") as file:
    file.write(text.content)

print("downloaded.png:", os.path.getsize("downloaded.png"), "bytes")
print("robots.txt:", os.path.getsize("robots.txt"), "bytes")
