import requests
from bs4 import BeautifulSoup
import re
import sys

if sys.platform == 'win32':
    sys.stdout.reconfigure(encoding='utf-8')

def get_k10plus_total():
    print("Consultando K10plus (Alemania)...")
    url = "http://sru.k10plus.de/opac-de-627"
    # Probando con dc.language que es estándar en SRU/DC
    query = 'dc.language=jpn'
    params = {
        "operation": "searchRetrieve",
        "version": "1.1",
        "query": query,
        "maximumRecords": 0
    }
    try:
        r = requests.get(url, params=params, timeout=30)
        soup = BeautifulSoup(r.text, 'xml')
        hits = soup.find(re.compile(r'numberOfRecords', re.I))
        if hits:
            return int(hits.text)
        return 0
    except: return 0

def get_libris_total():
    print("Consultando LIBRIS (Suecia)...")
    url = "http://libris.kb.se/xsearch"
    # Intentando con query simple de idioma
    params = {
        "query": "jpn", # Búsqueda de texto si falla el filtro
        "format": "json",
        "n": 0
    }
    try:
        r = requests.get(url, params=params, timeout=30)
        data = r.json()
        return int(data.get("xsearch", {}).get("count", 0))
    except: return 0

if __name__ == "__main__":
    k10 = get_k10plus_total()
    lib = get_libris_total()
    print(f"K10plus: {k10}")
    print(f"LIBRIS: {lib}")
