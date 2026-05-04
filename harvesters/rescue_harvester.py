import requests
import json
import os
import sys
import re
from bs4 import BeautifulSoup

# Add parent directory to path to import config
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import config

VARIANTS = ['shoyo', 'yuzo', 'shōyō', 'shoyou', 'yuzou', 'shmyo', 'shôyō']

def is_our_author(text):
    if not text: return False
    text_lower = text.lower()
    return any(v in text_lower for v in VARIANTS)

def fetch_british_library(surname):
    """British Library via SRU 1.2"""
    print(f"  [British Library] Buscando '{surname}'...")
    url = "http://metadata.bl.uk/sru"
    params = {
        "operation": "searchRetrieve",
        "version": "1.2",
        "query": f'alma.creator="{surname}"',
        "maximumRecords": 100
    }
    try:
        # La BL a veces bloquea requests simples, añadimos headers de navegador
        headers = {'User-Agent': 'Mozilla/5.0'}
        response = requests.get(url, params=params, headers=headers, timeout=30)
        soup = BeautifulSoup(response.text, 'xml')
        records = []
        for rec in soup.find_all('record'):
            text = rec.get_text()
            if is_our_author(text):
                year_match = re.search(r'(\d{4})', text)
                year = int(year_match.group(1)) if year_match else None
                if year and config.START_YEAR <= year <= config.END_YEAR:
                    records.append({
                        "source": "British Library (UK)",
                        "title": "Registro BL (Verificar)",
                        "year": year,
                        "author": surname
                    })
        return records
    except Exception as e:
        print(f"    Error BL: {e}")
        return []

def fetch_hispana(surname):
    """Hispana (España) via OAI-PMH"""
    print(f"  [Hispana] Buscando '{surname}'...")
    url = "https://hispana.mcu.es/i18n/oai/oai.cmd"
    params = {
        "verb": "ListRecords",
        "metadataPrefix": "oai_dc",
        "set": f"author:{surname}"
    }
    try:
        response = requests.get(url, params=params, timeout=30)
        soup = BeautifulSoup(response.text, 'xml')
        records = []
        for rec in soup.find_all('record'):
            text = rec.get_text()
            if is_our_author(text):
                title = rec.find('dc:title').text if rec.find('dc:title') else "Sin título"
                date_raw = rec.find('dc:date').text if rec.find('dc:date') else ""
                year_match = re.search(r'(\d{4})', date_raw)
                year = int(year_match.group(1)) if year_match else None
                if year and config.START_YEAR <= year <= config.END_YEAR:
                    records.append({
                        "source": "Hispana (ES)",
                        "title": title,
                        "year": year,
                        "author": surname
                    })
        return records
    except: return []

def main():
    surname = "Tsubouchi"
    results = []
    
    # 1. UK (British Library)
    results.extend(fetch_british_library(surname))
    
    # 2. España (Hispana)
    results.extend(fetch_hispana(surname))
    
    print(f"\nCosecha de Rescate finalizada. Registros: {len(results)}")
    
    output_path = os.path.join(config.RAW_DATA_DIR, "rescue_harvest.jsonl")
    with open(output_path, 'w', encoding='utf-8') as f:
        for item in results:
            f.write(json.dumps(item, ensure_ascii=False) + '\n')

if __name__ == "__main__":
    main()
