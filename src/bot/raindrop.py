import os
import requests
from dotenv import load_dotenv

if __name__ == "__main__":
    load_dotenv()
    client_id = os.getenv("RAINDROP_CLIENT_ID")
    test_token = os.getenv("RAINDROP_PERSONAL_TEST_TOKEN")

    url = "https://api.raindrop.io/rest/v1/raindrops/0"
    headers = {"Authorization": f"Bearer {test_token}"}
    params = {"page": 0, "perpage": 10}
    response = requests.get(url, params=params, headers=headers)
    print(response.json())
