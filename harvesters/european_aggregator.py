import requests
from bs4 import BeautifulSoup
import json
import os
import sys
import re
import time

# Add parent directory to path to import config
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import config

# Fix for windows console
if sys.platform == 'win32':
    sys.stdout.reconfigure(encoding='utf-8')

HEADERS = {
    'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36'
}

def fetch_europeana(query):
    """
    Usa el portal de Europeana para encontrar registros en bibliotecas de la UE.
    """
    print(f"  Consultando Europeana para '{query}'...")
    # Europeana tiene un portal de búsqueda que podemos consultar
    url = "https://www.europeana.eu/en/search"
    params = {
        "query": f'who:"{query}"',
        "view": "grid"
    }
    
    try:
        # Nota: En un entorno de producción usaríamos la API con KEY, 
        # aquí simulamos una consulta de búsqueda pública si no tenemos KEY.
        # Por ahora, intentaremos la vía de búsqueda simplificada.
        response = requests.get(url, params=params, headers=HEADERS, timeout=30)
        if response.status_code != 200:
            print(f"    Error Europeana: {response.status_code}")
            return []
            
        soup = BeautifulSoup(response.text, 'html.parser')
        # Extraer registros (esto depende del DOM actual de Europeana)
        # Como Europeana es muy dinámica, este es un método de respaldo.
        return [] # Placeholder si el scraping de Europeana falla por JS
        
    except Exception as e:
        print(f"    Error en Europeana: {e}")
        return []

def fetch_bne_spain(surname):
    """
    Consulta la Biblioteca Nacional de España (BNE) usando solo el apellido.
    """
    print(f"  Consultando BNE (España) para '{surname}'...")
    url = "https://bne.alma.exlibrisgroup.com/view/sru/34BNE_INST"
    params = {
        "version": "1.2",
        "operation": "searchRetrieve",
        "query": f'alma.creator="{surname}"',
        "maximumRecords": 100,
        "recordSchema": "dc"
    }
    
    try:
        response = requests.get(url, params=params, headers=HEADERS, timeout=30)
        if response.status_code != 200:
            return []
            
        soup = BeautifulSoup(response.text, 'xml')
        records = []
        dc_blocks = soup.find_all(re.compile(r'dc$'))
        
        for dc in dc_blocks:
            title = dc.find(re.compile(r'title$')).text if dc.find(re.compile(r'title$')) else "Sin título"
            date_raw = dc.find(re.compile(r'date$')).text if dc.find(re.compile(r'date$')) else ""
            
            # Limpiar año
            year_match = re.search(r'(\d{4})', date_raw)
            year = int(year_match.group(1)) if year_match else None
            
            if year and config.START_YEAR <= year <= config.END_YEAR:
                records.append({
                    "source_catalog": "BNE (España)",
                    "title": title,
                    "author": query,
                    "year": year,
                    "year_raw": date_raw,
                    "language": "spa",
                    "id": "BNE"
                })
        return records
    except Exception as e:
        print(f"    Error BNE: {e}")
        return []

def fetch_viaf(query):
    """
    Consulta VIAF para ver qué bibliotecas nacionales tienen registros vinculados.
    """
    print(f"  Consultando VIAF para '{query}'...")
    url = "https://viaf.org/viaf/search"
    params = {
        "query": f'local.personalNames all "{query}"',
        "httpAccept": "application/json"
    }
    try:
        response = requests.get(url, params=params, headers=HEADERS, timeout=30)
        if response.status_code != 200:
            return []
        data = response.json()
        # VIAF devuelve un resumen de qué bibliotecas tienen el registro
        return data
    except Exception as e:
        print(f"    Error VIAF: {e}")
        return []

def main():
    all_results = []
    
    # 1. España (BNE) - Usar apellido para mayor alcance
    bne_results = fetch_bne_spain("Tsubouchi")
    all_results.extend(bne_results)
    
    # 2. VIAF (Para diagnóstico)
    viaf_data = fetch_viaf("Tsubouchi Shoyo")
    # Si VIAF funciona, nos dirá qué países tienen el registro
    # (Lo guardaremos como log)
    
    print(f"\nFinalizado Cosechador Agregado. Registros nuevos: {len(all_results)}")
    
    output_path = os.path.join(config.RAW_DATA_DIR, "aggregated_europe.jsonl")
    with open(output_path, 'w', encoding='utf-8') as f:
        for item in all_results:
            f.write(json.dumps(item, ensure_ascii=False) + '\n')
            
    print(f"Datos guardados en: {output_path}")

if __name__ == "__main__":
    main()
