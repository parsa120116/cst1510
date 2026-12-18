import requests

# Part 1: one slow request with a short timeout
try:
    requests.get("https://httpbin.org/delay/5", timeout=2)
except requests.exceptions.Timeout:
    print("The request took longer than 2 seconds, so it was stopped.")


# Part 2: try again after a timeout
def get_with_retry(url, attempts=3):
    for attempt in range(1, attempts + 1):
        try:
            response = requests.get(url, timeout=2)
            print(f"Attempt {attempt}: worked")
            return response
        except requests.exceptions.Timeout:
            print(f"Attempt {attempt}: timed out")
    print(f"Gave up after {attempts} attempts.")
    return None


get_with_retry("https://httpbin.org/delay/5")
