"""Look up user profiles from the profile service."""

import copy
from functools import lru_cache

from http_client import get_json

PROFILE_CACHE_SIZE = 256


@lru_cache(maxsize=PROFILE_CACHE_SIZE)
def _fetch_profile_cached(user_id: int) -> dict:
    return get_json(f"/profiles/{user_id}")


def fetch_profile(user_id: int) -> dict:
    """Return the profile for one user.

    Results are kept in an in-process LRU cache of up to 256 entries.
    A copy is returned so callers can't mutate the cached profile.
    """
    return copy.deepcopy(_fetch_profile_cached(user_id))
