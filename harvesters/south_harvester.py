import requests
import json
import os
import sys
import re
from bs4 import BeautifulSoup

# Add parent directory to path to import config
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import config

VARIANTS = ['shoyo', 'yuzo', 'shōyō', 'shoyou', 'yuzou', 'shmyo', 'shôyō', '雄蔵', '逍遥']

def is_our_author(text):
    if not text: return False
    text_lower = text.lower()
    return any(v in text_lower for v in VARIANTS)

def fetch_sudoc_wide(surname):
    """Sudoc (Francia) - Búsqueda por apellido"""
    print(f"  [Sudoc] Buscando '{surname}'...")
    url = "http://www.sudoc.abes.fr/cbs/sru/"
    params = {
        "operation": "searchRetrieve",
        "version": "1.1",
        "query": f"aut={surname}",
        "maximumRecords": 200,
        "recordSchema": "dc"
    }
    try:
        response = requests.get(url, params=params, timeout=30)
        soup = BeautifulSoup(response.text, 'xml')
        records = []
        for dc in soup.find_all(re.compile(r'dc$')):
            text = dc.get_text()
            if is_our_author(text):
                title = dc.find(re.compile(r'title$')).text if dc.find(re.compile(r'title$')) else ""
                date_raw = dc.find(re.compile(r'date$')).text if dc.find(re.compile(r'date$')) else ""
                year_match = re.search(r'(\d{4})', date_raw)
                year = int(year_match.group(1)) if year_match else None
                
                if year and config.START_YEAR <= year <= config.END_YEAR:
                    records.append({
                        "source": "Sudoc (FR)",
                        "title": title,
                        "year": year,
                        "author": surname
                    })
        return records
    except: return []

def fetch_sbn_wide(surname):
    """SBN (Italia) - Búsqueda por apellido"""
    print(f"  [SBN] Buscando '{surname}'...")
    url = "http://id.sbn.it/opac/iccu/sru.jsp"
    params = {
        "operation": "searchRetrieve",
        "version": "1.1",
        "query": f"dc.creator={surname}",
        "maximumRecords": 200,
        "recordSchema": "dc"
    }
    try:
        response = requests.get(url, params=params, timeout=30)
        soup = BeautifulSoup(response.text, 'xml')
        records = []
        for dc in soup.find_all(re.compile(r'dc$')):
            text = dc.get_text()
            if is_our_author(text):
                title = dc.find(re.compile(r'title$')).text if dc.find(re.compile(r'title$')) else ""
                date_raw = dc.find(re.compile(r'date$')).text if dc.find(re.compile(r'date$')) else ""
                year_match = re.search(r'(\d{4})', date_raw)
                year = int(year_match.group(1)) if year_match else None
                
                if year and config.START_YEAR <= year <= config.END_YEAR:
                    records.append({
                        "source": "SBN (IT)",
                        "title": title,
                        "year": year,
                        "author": surname
                    })
        return records
    except: return []

def main():
    surname = "Tsubouchi"
    all_results = []
    
    # 1. Francia
    all_results.extend(fetch_sudoc_wide(surname))
    
    # 2. Italia
    all_results.extend(fetch_sbn_wide(surname))
    
    print(f"\nCosecha Sur finalizada. Registros encontrados: {len(all_results)}")
    
    output_path = os.path.join(config.RAW_DATA_DIR, "south_harvest.jsonl")
    with open(output_path, 'w', encoding='utf-8') as f:
        for item in all_results:
            f.write(json.dumps(item, ensure_ascii=False) + '\n')

if __name__ == "__main__":
    main()
