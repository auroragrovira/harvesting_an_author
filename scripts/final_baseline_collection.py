import requests
from bs4 import BeautifulSoup
import re
import time
import json
import sys

if sys.platform == 'win32':
    sys.stdout.reconfigure(encoding='utf-8')

YEARS = list(range(1880, 1951))

def fetch_germany_exact():
    print("Obteniendo ALEMANIA (K10plus) por años...")
    url = "http://sru.k10plus.de/opac-de-627"
    results = {}
    for year in YEARS:
        query = f'pica.spr=jpn and pica.jah={year}'
        params = {"operation": "searchRetrieve", "version": "1.1", "query": query, "maximumRecords": 0}
        try:
            r = requests.get(url, params=params, timeout=15)
            soup = BeautifulSoup(r.text, 'xml')
            hits = soup.find(re.compile(r'numberOfRecords', re.I))
            results[year] = int(hits.text) if hits else 0
        except: results[year] = 0
        time.sleep(0.1)
    return results

def fetch_italy_total():
    print("Consultando ITALIA (SBN)...")
    url = "http://id.sbn.it/opac/iccu/sru.jsp"
    # Probamos con filtros comunes de SBN
    query = 'dc.language=jpn and dc.date=1880-1950'
    params = {"operation": "searchRetrieve", "version": "1.1", "query": query, "maximumRecords": 0}
    try:
        r = requests.get(url, params=params, timeout=15)
        soup = BeautifulSoup(r.text, 'xml')
        hits = soup.find(re.compile(r'numberOfRecords', re.I))
        return int(hits.text) if hits else 0
    except: return 0

def fetch_spain_total():
    print("Consultando ESPAÑA (BNE)...")
    url = "http://datos.bne.es/sru"
    query = 'dc.language=jpn' # Total global primero
    params = {"operation": "searchRetrieve", "version": "1.1", "query": query, "maximumRecords": 0}
    try:
        r = requests.get(url, params=params, timeout=15)
        soup = BeautifulSoup(r.text, 'xml')
        hits = soup.find(re.compile(r'numberOfRecords', re.I))
        return int(hits.text) if hits else 0
    except: return 0

if __name__ == "__main__":
    germany = fetch_germany_exact()
    italy = fetch_italy_total()
    spain = fetch_spain_total()
    
    # Combinar con los datos previos que ya teníamos de Francia y Finlandia (del JSON anterior)
    with open('data/processed/deep_baseline_stats.json', 'r', encoding='utf-8') as f:
        data = json.load(f)
    
    data["Germany"] = germany
    data["Italy_Total"] = italy
    data["Spain_Total"] = spain
    
    with open('data/processed/final_baseline_stats.json', 'w', encoding='utf-8') as f:
        json.dump(data, f, indent=4)
    print("\nProceso completado.")
