# OpenSearch's official Python library. "OpenSearch" is the client class we use to talk to it.
from opensearchpy import OpenSearch

# Our app settings (reads OPENSEARCH_URL from the environment or uses the default).
from app.config import settings


# Asks: "Can the API reach OpenSearch?" Answers True (yes) or False (no).
def check_opensearch() -> bool:
    """Return True if the API can reach OpenSearch, False otherwise."""
    # Wrap everything so that any error becomes "False" instead of crashing the API.
    try:
        # Create a connection to OpenSearch using the address from our settings.
        # timeout=3 means: give up after 3 seconds instead of waiting forever.
        client = OpenSearch(hosts=[settings.opensearch_url], timeout=3)
        # Inner try/finally: guarantees the connection is closed afterwards.
        try:
            # ping() asks OpenSearch "are you there?". It returns True or False.
            # bool() makes sure we always return a real True/False.
            return bool(client.ping())
        # Runs whether the ping worked or not.
        finally:
            # Close the connection so we don't leave it open.
            client.close()
    # If anything went wrong above (wrong address, network error, OpenSearch down)...
    except Exception:
        # ...report "not reachable".
        return False