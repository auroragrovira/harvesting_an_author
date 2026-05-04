import requests
import json
import os
import sys
import re
from bs4 import BeautifulSoup

# Add parent directory to path to import config
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import config

VARIANTS = ['shoyo', 'yuzo', 'shōyō', 'shoyou', 'yuzou', 'shmyo', 'shôyō', '坪内', '逍遥']

def is_our_author(text):
    if not text: return False
    text_lower = text.lower()
    return any(v in text_lower for v in VARIANTS)

def fetch_bnf(surname):
    """Biblioteca Nacional de Francia (BNF)"""
    print(f"  [BNF] Buscando '{surname}'...")
    url = "https://catalogue.bnf.fr/api/SRU"
    params = {
        "operation": "searchRetrieve",
        "version": "1.2",
        "query": f'aut.any "{surname}"',
        "maximumRecords": 100,
        "recordSchema": "dublincore"
    }
    try:
        response = requests.get(url, params=params, timeout=30)
        soup = BeautifulSoup(response.text, 'xml')
        records = []
        for dc in soup.find_all(re.compile(r'dc$')):
            text = dc.get_text()
            if is_our_author(text):
                title = dc.find(re.compile(r'title$')).text if dc.find(re.compile(r'title$')) else "Sin título"
                date_raw = dc.find(re.compile(r'date$')).text if dc.find(re.compile(r'date$')) else ""
                year_match = re.search(r'(\d{4})', date_raw)
                year = int(year_match.group(1)) if year_match else None
                
                if year and config.START_YEAR <= year <= config.END_YEAR:
                    records.append({
                        "source": "BNF (FR)",
                        "title": title,
                        "year": year,
                        "author": surname
                    })
        return records
    except Exception as e:
        print(f"    Error BNF: {e}")
        return []

def fetch_bne(surname):
    """Biblioteca Nacional de España (BNE)"""
    print(f"  [BNE] Buscando '{surname}'...")
    url = "http://datos.bne.es/sru"
    params = {
        "operation": "searchRetrieve",
        "version": "1.1",
        "query": f'aut all "{surname}"',
        "maximumRecords": 100
    }
    try:
        response = requests.get(url, params=params, timeout=30)
        soup = BeautifulSoup(response.text, 'xml')
        records = []
        for rec in soup.find_all('record'):
            text = rec.get_text()
            if is_our_author(text):
                year_match = re.search(r'(\d{4})', text)
                year = int(year_match.group(1)) if year_match else None
                if year and config.START_YEAR <= year <= config.END_YEAR:
                    records.append({
                        "source": "BNE (ES)",
                        "title": "Registro BNE (Verificar)",
                        "year": year,
                        "author": surname
                    })
        return records
    except Exception as e:
        print(f"    Error BNE: {e}")
        return []

def main():
    surname = "Tsubouchi"
    results = []
    results.extend(fetch_bnf(surname))
    results.extend(fetch_bne(surname))
    print(f"\nCosecha Nacionales (FR/ES) finalizada. Registros: {len(results)}")
    
    output_path = os.path.join(config.RAW_DATA_DIR, "bnf_bne_harvest.jsonl")
    with open(output_path, 'w', encoding='utf-8') as f:
        for item in results:
            f.write(json.dumps(item, ensure_ascii=False) + '\n')

if __name__ == "__main__":
    main()
