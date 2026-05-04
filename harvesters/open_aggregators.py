import requests
import json
import os
import sys
import re

# Add parent directory to path to import config
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import config

def fetch_open_library(query):
    """
    Consulta Open Library para ediciones de Tsubouchi.
    """
    print(f"Consultando Open Library para '{query}'...")
    url = "https://openlibrary.org/search.json"
    params = {
        "author": query,
        "limit": 100
    }
    
    try:
        response = requests.get(url, params=params, timeout=30)
        if response.status_code != 200:
            return []
            
        data = response.json()
        docs = data.get('docs', [])
        
        results = []
        for doc in docs:
            title = doc.get('title', 'Sin título')
            # Open Library a veces da varios años
            publish_years = doc.get('publish_year', [])
            languages = doc.get('language', [])
            
            for yr in publish_years:
                if config.START_YEAR <= yr <= config.END_YEAR:
                    results.append({
                        "source_catalog": "Open Library",
                        "title": title,
                        "author": query,
                        "year": yr,
                        "languages": languages,
                        "id": doc.get('key')
                    })
        return results
    except Exception as e:
        print(f"Error en Open Library: {e}")
        return []

def fetch_wikidata():
    """
    Consulta Wikidata para ediciones de Tsubouchi Shoyo (Q1067758).
    """
    print("Consultando Wikidata (SPARQL)...")
    url = "https://query.wikidata.org/sparql"
    query = """
    SELECT ?item ?itemLabel ?date ?langLabel WHERE {
      ?item wdt:P50 wd:Q1067758.
      OPTIONAL { ?item wdt:P577 ?date. }
      OPTIONAL { ?item wdt:P407 ?lang. }
      SERVICE wikibase:label { bd:serviceParam wikibase:language "[AUTO_LANGUAGE],en,es,fr,de,ja". }
    }
    """
    
    headers = {
        'User-Agent': 'HarvestingAuthorBot/1.0 (auroragrovira@gmail.com)',
        'Accept': 'application/sparql-results+json'
    }
    
    try:
        response = requests.get(url, params={'query': query}, headers=headers, timeout=30)
        if response.status_code != 200:
            return []
            
        data = response.json()
        bindings = data.get('results', {}).get('bindings', [])
        
        results = []
        for b in bindings:
            title = b.get('itemLabel', {}).get('value', 'Desconocido')
            date_str = b.get('date', {}).get('value', '')
            lang = b.get('langLabel', {}).get('value', 'Desconocido')
            
            year_match = re.search(r'(\d{4})', date_str)
            year = int(year_match.group(1)) if year_match else None
            
            if year and config.START_YEAR <= year <= config.END_YEAR:
                results.append({
                    "source_catalog": "Wikidata",
                    "title": title,
                    "author": "Tsubouchi Shoyo",
                    "year": year,
                    "language": lang,
                    "id": b.get('item', {}).get('value')
                })
        return results
    except Exception as e:
        print(f"Error en Wikidata: {e}")
        return []

def main():
    all_results = []
    
    # 1. Open Library
    ol_results = fetch_open_library("Tsubouchi Shoyo")
    all_results.extend(ol_results)
    
    # 2. Wikidata
    wd_results = fetch_wikidata()
    all_results.extend(wd_results)
    
    print(f"\nCosecha abierta finalizada. Total registros nuevos: {len(all_results)}")
    
    output_path = os.path.join(config.RAW_DATA_DIR, "open_aggregators.jsonl")
    with open(output_path, 'w', encoding='utf-8') as f:
        for item in all_results:
            f.write(json.dumps(item, ensure_ascii=False) + '\n')
            
    print(f"Datos guardados en: {output_path}")

if __name__ == "__main__":
    main()
