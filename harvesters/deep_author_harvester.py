import requests
from bs4 import BeautifulSoup
import re
import json
import os
import time
import sys

if sys.platform == 'win32':
    sys.stdout.reconfigure(encoding='utf-8')

VARIANTS = [
    "Tsubouchi, Shoyo", "Tsubouchi, Shōyō", "Tsubouchi, Yuzo", 
    "Shoyo Tsubouchi", "Shōyō Tsubouchi", "坪内逍遥", "坪内雄蔵"
]

RAW_DATA_DIR = "data/raw"

def fetch_deep_k10plus(variant):
    print(f"Buscando '{variant}' en K10plus (Campo ALL)...")
    url = "http://sru.k10plus.de/opac-de-627"
    query = f'pica.all="{variant}"'
    params = {
        "operation": "searchRetrieve",
        "version": "1.1",
        "query": query,
        "maximumRecords": 100,
        "recordSchema": "dc"
    }
    try:
        r = requests.get(url, params=params, timeout=30)
        soup = BeautifulSoup(r.text, 'xml')
        records = []
        for rec in soup.find_all('record'):
            title = rec.find('dc:title').text if rec.find('dc:title') else "Sin título"
            creators = [c.text for c in rec.find_all(re.compile(r'(creator|contributor|publisher)$'))]
            date_raw = rec.find('dc:date').text if rec.find('dc:date') else ""
            year_match = re.search(r'(\d{4})', date_raw)
            year = int(year_match.group(1)) if year_match else None
            
            records.append({
                "source": "K10plus (DE) - DEEP",
                "title": title,
                "author_raw": creators,
                "year": year,
                "variant_used": variant
            })
        return records
    except: return []

def main():
    if not os.path.exists(RAW_DATA_DIR):
        os.makedirs(RAW_DATA_DIR)
        
    all_results = []
    for variant in VARIANTS:
        results = fetch_deep_k10plus(variant)
        all_results.extend(results)
        time.sleep(1)
        
    output_path = os.path.join(RAW_DATA_DIR, "deep_harvest.jsonl")
    with open(output_path, 'w', encoding='utf-8') as f:
        for item in all_results:
            f.write(json.dumps(item, ensure_ascii=False) + '\n')
            
    print(f"\nCosecha profunda finalizada. Total registros: {len(all_results)}")

if __name__ == "__main__":
    main()
