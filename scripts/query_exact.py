import requests
from bs4 import BeautifulSoup
import re

def get_exact_k10plus():
    url = "http://sru.k10plus.de/opac-de-627"
    # Consulta: idioma japonés y años 1880-1950
    # Usamos pica.lan para idioma y pica.vj para año
    # Sintaxis de rango en SRU de K10plus suele ser vj > 1879 and vj < 1951
    query = 'pica.lan=jpn and pica.vj > 1879 and pica.vj < 1951'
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
            return hits.text
    except: pass
    return "No se pudo obtener exacto"

if __name__ == "__main__":
    print(get_exact_k10plus())
