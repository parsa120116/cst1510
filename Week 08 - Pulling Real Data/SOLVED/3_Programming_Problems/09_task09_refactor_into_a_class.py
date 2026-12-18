import requests


class PostClient:
    def __init__(self, base_url):
        self.base_url = base_url

    def _get(self, path, params=None):
        try:
            response = requests.get(self.base_url + path, params=params, timeout=10)
            response.raise_for_status()
            return response.json()
        except requests.exceptions.Timeout:
            print("The request timed out.")
        except requests.exceptions.RequestException as error:
            print("The request failed:", error)
        return None

    def get_post(self, post_id):
        return self._get(f"/posts/{post_id}")

    def get_user_posts(self, user_id):
        return self._get("/posts", params={"userId": user_id})


client = PostClient("https://jsonplaceholder.typicode.com")

post = client.get_post(1)
if post is not None:
    print("Post 1:", post["title"])

posts = client.get_user_posts(3)
if posts is not None:
    print("User 3 has", len(posts), "posts")
