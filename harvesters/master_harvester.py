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

def fetch_k10plus_wide(surname):
    """Alemania (K10plus) - Búsqueda amplia"""
    print(f"  [K10plus] Buscando '{surname}'...")
    url = "https://sru.k10plus.de/gvk"
    params = {
        "operation": "searchRetrieve",
        "version": "1.1",
        "query": f"pica.per={surname}",
        "maximumRecords": 200,
        "recordSchema": "picaxml"
    }
    try:
        response = requests.get(url, params=params, timeout=30)
        soup = BeautifulSoup(response.text, 'xml')
        records = []
        for rec in soup.find_all('record'):
            # El XML de PICA es complejo, buscamos menciones en cualquier campo
            text = rec.get_text()
            if is_our_author(text):
                # Extraer título y año (simplificado para este log)
                title = rec.find('datafield', tag='021A').find('subfield', code='a').text if rec.find('datafield', tag='021A') else "Sin título"
                year_field = rec.find('datafield', tag='011@').find('subfield', code='a').text if rec.find('datafield', tag='011@') else ""
                year_match = re.search(r'(\d{4})', year_field)
                year = int(year_match.group(1)) if year_match else None
                
                if year and config.START_YEAR <= year <= config.END_YEAR:
                    records.append({
                        "source": "K10plus (DE)",
                        "title": title,
                        "year": year,
                        "author": surname
                    })
        return records
    except Exception as e:
        print(f"    Error K10plus: {e}")
        return []

def fetch_libris_wide(surname):
    """Suecia (LIBRIS) - Búsqueda amplia"""
    print(f"  [LIBRIS] Buscando '{surname}'...")
    url = "https://libris.kb.se/xsearch"
    params = {
        "query": f"pers:({surname})",
        "format": "json",
        "n": 200
    }
    try:
        response = requests.get(url, params=params, timeout=30)
        data = response.json()
        records = []
        for doc in data.get('xsearch', {}).get('list', []):
            author = doc.get('creator', '')
            if is_our_author(author) or is_our_author(doc.get('title')):
                date_raw = str(doc.get('date', ''))
                year_match = re.search(r'(\d{4})', date_raw)
                year = int(year_match.group(1)) if year_match else None
                
                if year and config.START_YEAR <= year <= config.END_YEAR:
                    records.append({
                        "source": "LIBRIS (SE)",
                        "title": doc.get('title'),
                        "year": year,
                        "author": author
                    })
        return records
    except Exception as e:
        print(f"    Error LIBRIS: {e}")
        return []

def main():
    surname = "Tsubouchi"
    all_results = []
    
    # 1. Alemania K10plus
    all_results.extend(fetch_k10plus_wide(surname))
    
    # 2. Suecia LIBRIS
    all_results.extend(fetch_libris_wide(surname))
    
    # 3. Agregadores Nacionales (Finna, lobid) - ya usan lógica similar en el otro script
    # Pero los incluimos aquí para consolidar
    import harvesters.national_aggregators as na
    all_results.extend(na.fetch_finna(surname))
    all_results.extend(na.fetch_lobid(surname))
    
    print(f"\nCosecha MAESTRA finalizada. Registros únicos totales: {len(all_results)}")
    
    output_path = os.path.join(config.RAW_DATA_DIR, "master_harvest.jsonl")
    seen_titles = set()
    with open(output_path, 'w', encoding='utf-8') as f:
        for item in all_results:
            key = (item['title'], item['year'])
            if key not in seen_titles:
                f.write(json.dumps(item, ensure_ascii=False) + '\n')
                seen_titles.add(key)
    
    print(f"Datos consolidados en: {output_path}")

if __name__ == "__main__":
    main()
