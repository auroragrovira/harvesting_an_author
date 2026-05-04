import requests
import json
import time

DECADES = [
    (1880, 1889, "1880s"),
    (1890, 1899, "1890s"),
    (1900, 1909, "1900s"),
    (1910, 1919, "1910s"),
    (1920, 1929, "1920s"),
    (1930, 1939, "1930s"),
    (1940, 1950, "1940s-50")
]

def get_finna_top_authors_unfiltered(start, end):
    url = "https://api.finna.fi/v1/search"
    params = {
        "lookfor": "language:jpn",
        "filter[]": [f"publishDate:[{start} TO {end}]"],
        "limit": 0,
        "facet[]": ["author"],
        "facetLimit": 20
    }
    try:
        r = requests.get(url, params=params, timeout=20)
        data = r.json()
        authors = data.get("facets", {}).get("author", [])
        return authors
    except: return []

if __name__ == "__main__":
    results = {}
    for start, end, name in DECADES:
        results[name] = get_finna_top_authors_unfiltered(start, end)
        time.sleep(0.1)
    print(json.dumps(results, indent=2, ensure_ascii=False))
