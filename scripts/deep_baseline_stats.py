import requests
from bs4 import BeautifulSoup
import re
import time
import json
import sys

# Manejar UTF-8 en Windows
if sys.platform == 'win32':
    sys.stdout.reconfigure(encoding='utf-8')

YEARS = list(range(1880, 1951))
DECADES = [
    (1880, 1889, "1880s"),
    (1890, 1899, "1890s"),
    (1900, 1909, "1900s"),
    (1910, 1919, "1910s"),
    (1920, 1929, "1920s"),
    (1930, 1939, "1930s"),
    (1940, 1949, "1940s"),
    (1950, 1950, "1950")
]

def get_sru_count(url, query, version="1.1"):
    params = {
        "operation": "searchRetrieve",
        "version": version,
        "query": query,
        "maximumRecords": 0
    }
    try:
        r = requests.get(url, params=params, timeout=20)
        soup = BeautifulSoup(r.text, 'xml')
        hits = soup.find(re.compile(r'numberOfRecords', re.I))
        return int(hits.text) if hits else 0
    except:
        return 0

def fetch_germany_by_years():
    print("Iniciando consulta año por año para ALEMANIA (K10plus)...")
    url = "http://sru.k10plus.de/opac-de-627"
    results = {}
    for year in YEARS:
        # Consulta: idioma japonés y año exacto
        query = f'pica.lan=jpn and pica.vj={year}'
        count = get_sru_count(url, query)
        results[year] = count
        if year % 10 == 0:
            print(f"  Procesado hasta {year}...")
        time.sleep(0.1) # Muy breve para no saturar pero avanzar rápido
    return results

def fetch_france_by_years():
    print("Iniciando consulta año por año para FRANCIA (BNF)...")
    url = "https://catalogue.bnf.fr/api/SRU"
    results = {}
    for year in YEARS:
        query = f'bib.language all "jpn" and bib.date adj "{year}"'
        count = get_sru_count(url, query, version="1.2")
        results[year] = count
        if year % 10 == 0:
            print(f"  Procesado hasta {year}...")
        time.sleep(0.2)
    return results

def fetch_italy_total(start, end):
    print(f"Consultando ITALIA (SBN) para {start}-{end}...")
    url = "http://id.sbn.it/opac/iccu/sru.jsp"
    # SBN es caprichoso con los filtros. Probamos con búsqueda de texto de idioma si no hay filtro directo.
    query = f'dc.language=jpn and dc.date={start}-{end}'
    # Si falla, probaremos año por año en una muestra
    return get_sru_count(url, query)

def fetch_spain_total(start, end):
    print(f"Consultando ESPAÑA (BNE) para {start}-{end}...")
    url = "http://datos.bne.es/sru"
    query = f'dc.language=jpn and dc.date >= {start} and dc.date <= {end}'
    return get_sru_count(url, query)

def fetch_finland_by_years():
    print("Consultando FINLANDIA (Finna) vía API REST...")
    url = "https://api.finna.fi/v1/search"
    results = {}
    for year in YEARS:
        params = {
            "lookfor": "language:jpn",
            "filter[]": [f"publishDate:[{year} TO {year}]"],
            "limit": 0
        }
        try:
            r = requests.get(url, params=params, timeout=10)
            data = r.json()
            results[year] = data.get("resultCount", 0)
        except:
            results[year] = 0
    return results

def main():
    final_report_data = {
        "Germany": fetch_germany_by_years(),
        "France": fetch_france_by_years(),
        "Finland": fetch_finland_by_years(),
        "Italy_Total": fetch_italy_total(1880, 1950),
        "Spain_Total": fetch_spain_total(1880, 1950)
    }
    
    with open('data/processed/deep_baseline_stats.json', 'w', encoding='utf-8') as f:
        json.dump(final_report_data, f, indent=4)
    
    print("\nRecolección profunda finalizada. Datos guardados.")

if __name__ == "__main__":
    main()
