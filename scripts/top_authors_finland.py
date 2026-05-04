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

def get_finna_top_authors(start, end):
    url = "https://api.finna.fi/v1/search"
    params = {
        "lookfor": "language:jpn",
        "filter[]": [f"publishDate:[{start} TO {end}]"],
        "limit": 0,
        "facet[]": ["author"],
        "facetFilter[]": ["topic:Literature"] # Filtro por literatura si es posible
    }
    try:
        r = requests.get(url, params=params, timeout=20)
        data = r.json()
        authors = data.get("facets", {}).get("author", [])
        return authors[:15]
    except: return []

def main():
    print("Obteniendo Top 15 autores en Finlandia (Finna)...")
    results = {}
    for start, end, name in DECADES:
        print(f"  Procesando {name}...")
        results[name] = get_finna_top_authors(start, end)
        time.sleep(0.5)
    
    with open('data/processed/top_authors_finland.json', 'w', encoding='utf-8') as f:
        json.dump(results, f, indent=4, ensure_ascii=False)
    print("Listo.")

if __name__ == "__main__":
    main()
