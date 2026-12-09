"""Look up user profiles from the profile service."""

from functools import lru_cache

from http_client import get_json


@lru_cache(maxsize=256)
def fetch_profile(user_id: int) -> dict:
    """Return the profile for one user.

    Results are cached in-process (LRU, 256 entries). Callers share the
    cached dict, so they must not mutate it.
    """
    return get_json(f"/profiles/{user_id}")
