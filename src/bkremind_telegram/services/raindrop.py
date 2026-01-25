import json
import os
from typing import Any

import requests
from dotenv import load_dotenv


class RaindropClient:
    def __init__(self) -> None:
        load_dotenv()
        self.token = os.getenv("RAINDROP_PERSONAL_TEST_TOKEN")
        if self.token is None:
            raise ValueError("Raindrop.io token required")

    def get_latest_raindrops(
        self,
        perpage: int = 5,
        page: int = 0,
    ) -> list[dict[str, Any]]:
        url = "https://api.raindrop.io/rest/v1/raindrops/0"
        headers = {"Authorization": f"Bearer {self.token}"}
        params = {"page": page, "perpage": perpage}
        response = requests.get(url, params=params, headers=headers, timeout=10)
        response.raise_for_status()
        raindrops = response.json()["items"]
        print(json.dumps(raindrops[0], indent=4))
        return raindrops


raindrop_client = RaindropClient()

if __name__ == "__main__":
    print(raindrop_client.get_latest_raindrops())
