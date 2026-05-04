import requests
from bs4 import BeautifulSoup
import re

def test_jah():
    url = "http://sru.k10plus.de/opac-de-627"
    # El Explain dice que el índice es pica.jah
    query = 'pica.spr=jpn and pica.jah=1930'
    params = {"operation": "searchRetrieve", "version": "1.1", "query": query, "maximumRecords": 0}
    r = requests.get(url, params=params, timeout=10)
    soup = BeautifulSoup(r.text, 'xml')
    hits = soup.find(re.compile(r'numberOfRecords', re.I))
    print(f"K10plus [pica.spr=jpn and pica.jah=1930]: {hits.text if hits else '0'}")

if __name__ == "__main__":
    test_jah()
