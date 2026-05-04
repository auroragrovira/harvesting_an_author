import requests
from bs4 import BeautifulSoup
import re
import json
import os
import time
import sys

if sys.platform == 'win32':
    sys.stdout.reconfigure(encoding='utf-8')

VARIANTS = ["Tsubouchi, Shoyo", "Tsubouchi, Shōyō", "坪内逍遥"]
RAW_DATA_DIR = "data/raw"

def fetch_sru(url, query, source_name, version="1.1"):
    print(f"Consultando {source_name}...")
    params = {
        "operation": "searchRetrieve",
        "version": version,
        "query": query,
        "maximumRecords": 50,
        "recordSchema": "dc"
    }
    try:
        r = requests.get(url, params=params, timeout=20)
        soup = BeautifulSoup(r.text, 'xml')
        records = []
        for rec in soup.find_all('record'):
            title = rec.find('dc:title').text if rec.find('dc:title') else "Sin título"
            creators = [c.text for c in rec.find_all(re.compile(r'(creator|contributor|publisher)$'))]
            date_raw = rec.find('dc:date').text if rec.find('dc:date') else ""
            year_match = re.search(r'(\d{4})', date_raw)
            year = int(year_match.group(1)) if year_match else None
            
            records.append({
                "source": source_name,
                "title": title,
                "author_raw": creators,
                "year": year
            })
        return records
    except: return []

def fetch_finna_deep(variant):
    print(f"Consultando Finna para '{variant}'...")
    url = "https://api.finna.fi/v1/search"
    params = {
        "lookfor": variant,
        "limit": 50,
        "field[]": ["title", "author", "publishDate"]
    }
    try:
        r = requests.get(url, params=params, timeout=20)
        data = r.json()
        records = []
        for item in data.get("records", []):
            records.append({
                "source": "Finna (FI)",
                "title": item.get("title"),
                "author_raw": item.get("author"),
                "year": item.get("publishDate")
            })
        return records
    except: return []

def main():
    all_results = []
    
    for var in VARIANTS:
        # 1. Sudoc (Francia - Universidades)
        all_results.extend(fetch_sru("http://www.sudoc.abes.fr/cbs/sru/", f'all="{var}"', "Sudoc (FR)"))
        
        # 2. Swisscovery (Suiza)
        all_results.extend(fetch_sru("https://slsp.alma.exlibrisgroup.com/view/sru/41SLSP_NETWORK", f'dc.title all "{var}" or dc.creator all "{var}"', "Swisscovery (CH)"))
        
        # 3. REBIUN (España - Universidades)
        all_results.extend(fetch_sru("http://rebiun.baratz.es/rebiun/sru", f'all="{var}"', "REBIUN (ES)"))
        
        # 4. Finna (Finlandia)
        all_results.extend(fetch_finna_deep(var))
        
        # 5. British Library (UK) - vía SRU si es posible
        all_results.extend(fetch_sru("http://metadata.bl.uk/sru", f'all="{var}"', "British Library (UK)"))
        
        time.sleep(1)

    output_path = os.path.join(RAW_DATA_DIR, "global_deep_harvest.jsonl")
    with open(output_path, 'w', encoding='utf-8') as f:
        for item in all_results:
            f.write(json.dumps(item, ensure_ascii=False) + '\n')
            
    print(f"\nCosecha global finalizada. Registros capturados: {len(all_results)}")

if __name__ == "__main__":
    main()
