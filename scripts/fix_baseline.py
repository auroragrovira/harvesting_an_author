import requests
from bs4 import BeautifulSoup
import re
import sys

if sys.platform == 'win32':
    sys.stdout.reconfigure(encoding='utf-8')

def get_k10plus_exact():
    url = "http://sru.k10plus.de/opac-de-627"
    # Intentamos con el formato de rango oficial de K10plus: vj=YYYY-YYYY
    # Y dc.language para el idioma
    queries = [
        'dc.language=jpn and pica.vj=1880-1950',
        'pica.lan=jpn and pica.vj=1880-1950',
        'dc.language=jpn and dc.date=1880-1950'
    ]
    
    for q in queries:
        print(f"Probando K10plus con: {q}")
        params = {"operation": "searchRetrieve", "version": "1.1", "query": q, "maximumRecords": 0}
        try:
            r = requests.get(url, params=params, timeout=30)
            soup = BeautifulSoup(r.text, 'xml')
            hits = soup.find(re.compile(r'numberOfRecords', re.I))
            if hits and int(hits.text) > 0:
                return int(hits.text)
        except: continue
    return "Error/No encontrado"

def get_libris_exact():
    url = "http://libris.kb.se/xsearch"
    # En Libris xsearch, el filtro de fecha se hace con date:YYYY
    # Para rangos, a veces se usa date:>=1880 date:<=1950
    queries = [
        "language:jpn date:1880-1950",
        "lang:jpn date:>=1880 date:<=1950",
        "jpn 1880 1950"
    ]
    for q in queries:
        print(f"Probando LIBRIS con: {q}")
        params = {"query": q, "format": "json", "n": 1}
        try:
            r = requests.get(url, params=params, timeout=30)
            data = r.json()
            count = int(data.get("xsearch", {}).get("count", 0))
            if count > 0:
                return count
        except: continue
    return "Error/No encontrado"

if __name__ == "__main__":
    k10 = get_k10plus_exact()
    lib = get_libris_exact()
    print(f"\nRESULTADOS REALES:")
    print(f"K10plus (1880-1950): {k10}")
    print(f"LIBRIS (1880-1950): {lib}")
