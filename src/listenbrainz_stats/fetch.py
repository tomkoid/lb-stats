import time
from typing import Any

import requests

from .req import get_requests_session

def fetch_all_listens(
    username: str, 
    limit: int | None = None
) -> list[dict[str, Any]]:
    """Fetches listening history from the ListenBrainz API."""
    url: str = f"https://api.listenbrainz.org/1/user/{username}/listens"
    all_listens: list[dict[str, Any]] = []
    max_ts: int | None = None
    session: requests.Session = get_requests_session()
    
    print(f"Fetching listening history for '{username}'...")
    
    while True:
        params: dict[str, int] = {"count": 100}
        if max_ts:
            params["max_ts"] = max_ts
            
        try:
            response: requests.Response = session.get(url, params=params, timeout=10)
            response.raise_for_status()
        except requests.exceptions.RequestException as e:
            print(f"Error fetching data after retries: {e}")
            continue
            
        data: dict[str, Any] = response.json()
        listens: list[dict[str, Any]] = data.get("payload", {}).get("listens", [])
        
        if not listens:
            break
            
        all_listens.extend(listens)
        print(f"Fetched {len(all_listens)} listens...")
        
        max_ts = listens[-1]["listened_at"]
        
        if limit and len(all_listens) >= limit:
            all_listens = all_listens[:limit]
            break
            
        # Base rate limiting padding (Adapter handles 429s automatically)
        time.sleep(0.5)
        
    return all_listens

