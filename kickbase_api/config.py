import time
import requests

BASE_URL = "https://api.kickbase.com/v4"

def get_json_with_token(url, token):
    """Fetch JSON data from a given URL using token for authorization."""

    headers = {"Authorization": f"Bearer {token}"}
    # The API answers 429 when too many requests arrive; wait and retry
    for attempt in range(6):
        resp = requests.get(url, headers=headers)
        if resp.status_code != 429:
            break
        wait = resp.headers.get("Retry-After", "")
        time.sleep(float(wait) if wait.isdigit() else 2 ** attempt)
    resp.raise_for_status()
    return resp.json()