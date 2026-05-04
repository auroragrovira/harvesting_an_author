import requests
import json

def get_finna_topics():
    url = "https://api.finna.fi/v1/search"
    params = {
        "lookfor": "language:jpn",
        "filter[]": ["publishDate:[1880 TO 1920]"],
        "limit": 0,
        "facet[]": ["topic"]
    }
    try:
        r = requests.get(url, params=params, timeout=30)
        data = r.json()
        facets = data.get("facets", {}).get("topic", [])
        return facets
    except: return []

if __name__ == "__main__":
    topics = get_finna_topics()
    print(json.dumps(topics, indent=2))
