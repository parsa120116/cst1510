import requests

urls = ["https://httpbin.org/status/404", "https://httpbin.org/status/500"]

for url in urls:
    try:
        response = requests.get(url, timeout=10)
        response.raise_for_status()
        print("OK:", url)
    except requests.exceptions.HTTPError:
        print(f"Sorry, the request to {url} failed with status code {response.status_code}.")
