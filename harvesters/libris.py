import os
import requests
import json
import sys
import re

# Add parent directory to path to import config
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import config

# Fix for windows console
if sys.platform == 'win32':
    sys.stdout.reconfigure(encoding='utf-8')

def fetch_libris(query_name):
    """
    Fetch records from Swedish LIBRIS xsearch API.
    """
    url = "http://libris.kb.se/xsearch"
    params = {
        "query": query_name,
        "format": "json",
        "n": 100 
    }
    
    try:
        print(f"  Consultando Suecia (LIBRIS) para '{query_name}'...")
        response = requests.get(url, params=params, timeout=30)
        if response.status_code != 200:
            print(f"    Error HTTP {response.status_code}")
            return []
            
        data = response.json()
        raw_records = data.get("xsearch", {}).get("list", [])
        
        processed = []
        for r in raw_records:
            creator_val = r.get("creator", "")
            if isinstance(creator_val, list):
                creator_val = " ".join(map(str, creator_val))
            creator = str(creator_val).lower()
            
            title = str(r.get("title", "")).lower()
            
            # Simple check for Tsubouchi
            if "tsubouchi" not in creator and "tsubouchi" not in title:
                continue
                
            # Limpiar año
            date_raw = r.get("date", "Sin fecha")
            if isinstance(date_raw, list):
                date_raw = " ".join(map(str, date_raw))
            else:
                date_raw = str(date_raw)
                
            year_match = re.search(r'(\d{4})', date_raw)
            year = int(year_match.group(1)) if year_match else None
            
            # Filtrar por rango (1880-1950)
            if year and (year < config.START_YEAR or year > config.END_YEAR):
                continue
                
            processed.append({
                "source_catalog": "LIBRIS (Suecia)",
                "title": r.get("title"),
                "author": creator_val,
                "year": year,
                "year_raw": date_raw,
                "language": r.get("language"),
                "id": r.get("identifier")
            })
            
        return processed
        
    except Exception as e:
        print(f"    Error: {e}")
        return []

def main():
    all_results = []
    seen_ids = set()
    
    results = fetch_libris("Tsubouchi")
    for r in results:
        rid = r.get("id")
        if rid and rid in seen_ids:
            continue
        if rid:
            seen_ids.add(rid)
        all_results.append(r)
    
    print(f"\nFinalizado. Total de registros filtrados en Suecia: {len(all_results)}")
    
    output_path = os.path.join(config.RAW_DATA_DIR, "libris_clean.jsonl")
    with open(output_path, 'w', encoding='utf-8') as f:
        for item in all_results:
            f.write(json.dumps(item, ensure_ascii=False) + '\n')
            
    print(f"Datos guardados en: {output_path}")

if __name__ == "__main__":
    main()
