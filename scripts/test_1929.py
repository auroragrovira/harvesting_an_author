import requests
from bs4 import BeautifulSoup
import re

def test_1929():
    url = "http://sru.k10plus.de/opac-de-627"
    # Usamos dc.language y pica.vj=1929
    query = 'dc.language=jpn and pica.vj=1929'
    params = {"operation": "searchRetrieve", "version": "1.1", "query": query, "maximumRecords": 0}
    r = requests.get(url, params=params, timeout=30)
    soup = BeautifulSoup(r.text, 'xml')
    hits = soup.find(re.compile(r'numberOfRecords', re.I))
    print(f"Resultados para 1929: {hits.text if hits else '0'}")

if __name__ == "__main__":
    test_1929()
