import requests
from bs4 import BeautifulSoup
import re

def test_queries():
    # Alemania
    url_de = "http://sru.k10plus.de/opac-de-627"
    queries_de = [
        'pica.lan="jpn" and pica.vj="1930"',
        'dc.language="jpn" and dc.date="1930"',
        'language="jpn" and date="1930"',
        'pica.spr="jpn" and pica.vj="1930"',
        'dc.language=jpn AND pica.vj=1930'
    ]
    
    # Suecia
    url_se = "http://libris.kb.se/xsearch"
    queries_se = [
        "language:jpn year:1930",
        "lang:jpn date:1930",
        "q=language:jpn date:1930",
        "language:jpn 1930"
    ]
    
    print("--- ALEMANIA ---")
    for q in queries_de:
        r = requests.get(url_de, params={"operation": "searchRetrieve", "version": "1.1", "query": q, "maximumRecords": 0}, timeout=10)
        soup = BeautifulSoup(r.text, 'xml')
        hits = soup.find(re.compile(r'numberOfRecords', re.I))
        print(f"[{q}]: {hits.text if hits else '0'}")

    print("\n--- SUECIA ---")
    for q in queries_se:
        r = requests.get(url_se, params={"query": q, "format": "json", "n": 1}, timeout=10)
        try:
            data = r.json()
            count = data.get("xsearch", {}).get("count", 0)
            print(f"[{q}]: {count}")
        except:
            print(f"[{q}]: Error")

if __name__ == "__main__":
    test_queries()
