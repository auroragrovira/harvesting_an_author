import requests
from bs4 import BeautifulSoup
import re

def test_single_year():
    url = "http://sru.k10plus.de/opac-de-627"
    query = 'pica.lan=jpn and pica.vj=1900'
    params = {"operation": "searchRetrieve", "version": "1.1", "query": query, "maximumRecords": 0}
    r = requests.get(url, params=params, timeout=30)
    soup = BeautifulSoup(r.text, 'xml')
    hits = soup.find(re.compile(r'numberOfRecords', re.I))
    print(f"Resultados para 1900: {hits.text if hits else '0'}")

if __name__ == "__main__":
    test_single_year()
