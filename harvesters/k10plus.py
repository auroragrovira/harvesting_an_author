import sys
import os
import requests
from bs4 import BeautifulSoup
import json
import time
import re

# Add parent directory to path to import config
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import config

# Fix for windows console printing unicode characters
if sys.platform == 'win32':
    sys.stdout.reconfigure(encoding='utf-8')

def fetch_all_k10plus_by_name(surname):
    base_url = "http://sru.k10plus.de/opac-de-627"
    all_records = []
    start_record = 1
    max_records = 50
    
    # Buscamos en el índice de personas (pica.per) para asegurar autoría/sujeto persona
    query = f'pica.per={surname}'
    
    while True:
        params = {
            "version": "1.1",
            "operation": "searchRetrieve",
            "query": query,
            "startRecord": start_record,
            "maximumRecords": max_records,
            "recordSchema": "dc"
        }
        
        try:
            print(f"  Consultando índice de personas para '{surname}' (desde registro {start_record})...")
            response = requests.get(base_url, params=params, timeout=30)
            if response.status_code != 200:
                print(f"    Error HTTP {response.status_code}")
                break
                
            records, total_hits = parse_k10plus_xml(response.text)
            all_records.extend(records)
            
            print(f"    Filtrados {len(all_records)} registros de autoría válidos de {total_hits} resultados.")
            
            if len(all_records) >= total_hits or start_record + max_records > total_hits:
                break
                
            start_record += max_records
            print(f"    Pausando 3 segundos por seguridad...")
            time.sleep(3) 
            
        except Exception as e:
            print(f"    Error: {e}")
            break
            
    return all_records

def parse_k10plus_xml(xml_string):
    records = []
    total_hits = 0
    try:
        soup = BeautifulSoup(xml_string, 'xml')
        
        num_hits_elem = soup.find('numberOfRecords')
        if num_hits_elem:
            total_hits = int(num_hits_elem.text)
            
        # Encontrar todos los bloques de registro
        # Usamos un selector que ignore el prefijo
        dc_blocks = soup.find_all(re.compile(r'dc$'))
        
        for dc in dc_blocks:
            # Extraer campos ignorando prefijos
            creators = [c.text for c in dc.find_all(re.compile(r'creator$'))]
            contributors = [c.text for c in dc.find_all(re.compile(r'contributor$'))]
            title = dc.find(re.compile(r'title$')).text if dc.find(re.compile(r'title$')) else "Sin título"
            date_raw = dc.find(re.compile(r'date$')).text if dc.find(re.compile(r'date$')) else "Sin fecha"
            lang = dc.find(re.compile(r'language$')).text if dc.find(re.compile(r'language$')) else "und"
            ids = [i.text for i in dc.find_all(re.compile(r'identifier$'))]
            
            # Buscamos 'Tsubouchi' y algo que indique 'Shoyo' o 'Yuzo'
            # para evitar otros Tsubouchi si los hubiera
            author_string = " ".join(creators + contributors).lower()
            
            # Variantes de nombres de pila a buscar en el campo autor
            pila_variants = ["shoyo", "shôyō", "shōyō", "shouyou", "yuzo", "yūzō", "逍遥", "雄蔵"]
            
            is_our_author = False
            if "tsubouchi" in author_string:
                if any(v in author_string for v in pila_variants):
                    is_our_author = True
                elif not creators and not contributors and "tsubouchi" in title.lower():
                    # Caso raro: autor en el título
                    is_our_author = True
                
            if not is_our_author:
                continue
                
            # Limpiar año
            year_match = re.search(r'(\d{4})', date_raw)
            year = int(year_match.group(1)) if year_match else None
            
            # Filtrar por rango (1880-1950)
            if year and (year < config.START_YEAR or year > config.END_YEAR):
                continue

            records.append({
                "source_catalog": "K10plus (Alemania)",
                "title": title,
                "author": " | ".join(creators + contributors),
                "year": year,
                "year_raw": date_raw,
                "language": lang,
                "id": " | ".join(ids)
            })
            
    except Exception as e:
        print(f"    Error parseando XML: {e}")
        
    return records, total_hits

def main():
    print(f"Iniciando recolección sistemática (1880-1950) en K10plus...")
    
    # Buscamos por el apellido principal
    all_final_results = fetch_all_k10plus_by_name("Tsubouchi")
            
    print(f"\nFinalizado. Total de registros de AUTOR Tsubouchi S. filtrados: {len(all_final_results)}")
    
    output_path = os.path.join(config.RAW_DATA_DIR, "k10plus_clean.jsonl")
    with open(output_path, 'w', encoding='utf-8') as f:
        for item in all_final_results:
            f.write(json.dumps(item, ensure_ascii=False) + '\n')
            
    print(f"Datos guardados en: {output_path}")

if __name__ == "__main__":
    main()
