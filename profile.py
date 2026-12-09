"""Look up user profiles from the profile service."""

from http_client import get_json


def fetch_profile(user_id: int) -> dict:
    """Return the profile for one user."""
    return get_json(f"/profiles/{user_id}")
