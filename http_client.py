"""A small wrapper around requests for the profile service."""

import requests

BASE_URL = "https://profiles.example.com"
TIMEOUT_SECONDS = 10


def get_json(path: str) -> dict:
    response = requests.get(BASE_URL + path, timeout=TIMEOUT_SECONDS)
    response.raise_for_status()
    return response.json()
