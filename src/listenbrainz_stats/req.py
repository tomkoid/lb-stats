
import requests
from requests.adapters import HTTPAdapter
from urllib3.util.retry import Retry

from .config import TOKEN


# ListenBrainz politely requests developers identify their scripts
USER_AGENT: str = "ListenBrainzPythonStats/1.0 (https://github.com/tomkoid)"


def get_requests_session() -> requests.Session:
    """Creates a requests Session with automatic retries and custom headers."""
    session = requests.Session()
    
    # Configure automatic retries for dropped connections and rate limits
    retries = Retry(
        total=5,
        backoff_factor=2,  # 2, 4, 8, 16, 32 seconds between retries
        status_forcelist=[429, 500, 502, 503, 504],
        allowed_methods=["GET"]
    )
    
    adapter = HTTPAdapter(max_retries=retries)
    session.mount("http://", adapter)
    session.mount("https://", adapter)
    
    # Apply required headers globally to the session
    session.headers.update({"User-Agent": USER_AGENT})
    if TOKEN:
        session.headers.update({"Authorization": f"Token {TOKEN}"})
        
    return session
