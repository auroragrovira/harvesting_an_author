import requests
from bs4 import BeautifulSoup
import re
import sys

if sys.platform == 'win32':
    sys.stdout.reconfigure(encoding='utf-8')

def get_wildcard_count(prefix):
    url = "http://sru.k10plus.de/opac-de-627"
    # Consulta: idioma japonés y año empieza por...
    query = f'pica.lan=jpn and pica.vj={prefix}'
    params = {"operation": "searchRetrieve", "version": "1.1", "query": query, "maximumRecords": 0}
    try:
        r = requests.get(url, params=params, timeout=30)
        soup = BeautifulSoup(r.text, 'xml')
        hits = soup.find(re.compile(r'numberOfRecords', re.I))
        return int(hits.text) if hits else 0
    except: return 0

if __name__ == "__main__":
    decades = ["188*", "189*", "190*", "191*"]
    for d in decades:
        print(f"K10plus {d}: {get_wildcard_count(d)}")
