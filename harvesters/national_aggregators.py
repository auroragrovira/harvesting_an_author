import requests
import json
import os
import sys
import re

# Add parent directory to path to import config
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import config

HEADERS = {
    'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36'
}

def fetch_finna(surname):
    """Finland National Aggregator"""
    print(f"  Consultando Finna (Finlandia) para '{surname}'...")
    url = "https://api.finna.fi/v1/search"
    params = {
        "lookfor": f'author:"{surname}"',
        "filter[]": [f'publishDate:[{config.START_YEAR} TO {config.END_YEAR}]'],
        "limit": 100
    }
    try:
        response = requests.get(url, params=params, timeout=30)
        data = response.json()
        records = []
        for doc in data.get('records', []):
            records.append({
                "source": "Finna (FI)",
                "title": doc.get('title'),
                "year": doc.get('year'),
                "author": doc.get('primaryAuthor')
            })
        return records
    except: return []

def fetch_lobid(surname):
    """lobid.org (North Rhine-Westphalia & more, Germany)"""
    print(f"  Consultando lobid (Alemania) para '{surname}'...")
    url = "https://lobid.org/resources/search"
    params = {
        "q": f"contribution.agent.label:\"{surname}\"",
        "format": "json",
        "size": 100
    }
    try:
        response = requests.get(url, params=params, timeout=30)
        data = response.json()
        records = []
        for item in data.get('member', []):
            date_raw = item.get('publication', [{}])[0].get('startDate', '')
            year_match = re.search(r'(\d{4})', date_raw)
            year = int(year_match.group(1)) if year_match else None
            
            if year and config.START_YEAR <= year <= config.END_YEAR:
                records.append({
                    "source": "lobid (DE)",
                    "title": item.get('title'),
                    "year": year,
                    "author": surname
                })
        return records
    except: return []

def fetch_sudoc(surname):
    """Sudoc (France Universities) via SRU"""
    print(f"  Consultando Sudoc (Francia) para '{surname}'...")
    url = "http://www.sudoc.abes.fr/cbs/sru/"
    params = {
        "operation": "searchRetrieve",
        "version": "1.1",
        "query": f"aut={surname}",
        "maximumRecords": 100,
        "recordSchema": "dc"
    }
    try:
        response = requests.get(url, params=params, timeout=30)
        from bs4 import BeautifulSoup
        soup = BeautifulSoup(response.text, 'xml')
        records = []
        for dc in soup.find_all(re.compile(r'dc$')):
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

def fetch_sbn_italy(surname):
    """SBN (Italy) via SRU"""
    print(f"  Consultando SBN (Italia) para '{surname}'...")
    url = "http://id.sbn.it/opac/iccu/sru.jsp"
    params = {
        "operation": "searchRetrieve",
        "version": "1.1",
        "query": f"dc.creator={surname}",
        "maximumRecords": 100,
        "recordSchema": "dc"
    }
    try:
        response = requests.get(url, params=params, timeout=30)
        from bs4 import BeautifulSoup
        soup = BeautifulSoup(response.text, 'xml')
        records = []
        for dc in soup.find_all(re.compile(r'dc$')):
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
    all_results = []
    
    # Solo usaremos apellido para evitar problemas de tildes o variantes
    surname = "Tsubouchi"
    
    # 1. Finlandia
    all_results.extend(fetch_finna(surname))
    
    # 2. Alemania (lobid)
    all_results.extend(fetch_lobid(surname))
    
    # 3. Francia (Sudoc)
    all_results.extend(fetch_sudoc(surname))
    
    # 4. Italia (SBN)
    all_results.extend(fetch_sbn_italy(surname))
    
    print(f"\nCosecha nacional finalizada. Registros encontrados: {len(all_results)}")
    
    output_path = os.path.join(config.RAW_DATA_DIR, "national_aggregators.jsonl")
    with open(output_path, 'w', encoding='utf-8') as f:
        for item in all_results:
            f.write(json.dumps(item, ensure_ascii=False) + '\n')
    
    print(f"Datos guardados en: {output_path}")

if __name__ == "__main__":
    main()
