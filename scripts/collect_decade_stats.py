import requests
from bs4 import BeautifulSoup
import re
import sys
import json

if sys.platform == 'win32':
    sys.stdout.reconfigure(encoding='utf-8')

DECADES = [
    (1880, 1889, "1880s"),
    (1890, 1899, "1890s"),
    (1900, 1909, "1900s"),
    (1910, 1919, "1910s"),
    (1920, 1920, "1920 (año único)")
]

def get_k10plus_count(start, end):
    url = "http://sru.k10plus.de/opac-de-627"
    query = f'pica.lan=jpn and pica.vj >= {start} and pica.vj <= {end}'
    params = {"operation": "searchRetrieve", "version": "1.1", "query": query, "maximumRecords": 0}
    try:
        r = requests.get(url, params=params, timeout=30)
        soup = BeautifulSoup(r.text, 'xml')
        hits = soup.find(re.compile(r'numberOfRecords', re.I))
        return int(hits.text) if hits else 0
    except: return 0

def get_finna_count(start, end):
    url = "https://api.finna.fi/v1/search"
    params = {
        "lookfor": "language:jpn",
        "filter[]": [f"publishDate:[{start} TO {end}]"],
        "limit": 0
    }
    try:
        r = requests.get(url, params=params, timeout=30)
        data = r.json()
        return data.get("resultCount", 0)
    except: return 0

def get_libris_count(start, end):
    url = "http://libris.kb.se/xsearch"
    query = f"language:jpn date:{start}-{end}"
    if start == end: query = f"language:jpn date:{start}"
    params = {"query": query, "format": "json", "n": 1}
    try:
        r = requests.get(url, params=params, timeout=30)
        data = r.json()
        return int(data.get("xsearch", {}).get("count", 0))
    except: return 0

def generate_report():
    print("Recopilando datos por décadas...")
    results = {}
    
    for start, end, name in DECADES:
        print(f"  Procesando {name}...")
        results[name] = {
            "Alemania": get_k10plus_count(start, end),
            "Finlandia": get_finna_count(start, end),
            "Suecia": get_libris_count(start, end)
        }
        
    # Guardar temporalmente para construir el MD
    with open('decade_stats.json', 'w', encoding='utf-8') as f:
        json.dump(results, f, indent=4)
    
    print("\nDatos recopilados con éxito.")

if __name__ == "__main__":
    generate_report()
