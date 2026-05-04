import requests
from bs4 import BeautifulSoup
import re

def test_germany_variations():
    url = "http://sru.k10plus.de/opac-de-627"
    queries = [
        'dc.language=jpn AND dc.date=1930',
        'dc.language=jpn AND pica.vj=1930',
        'pica.lan=jpn AND pica.vj=1930',
        'pica.spr=jpn AND pica.vj=1930',
        'pica.lan=jpn AND pica.dat=1930'
    ]
    for q in queries:
        params = {"operation": "searchRetrieve", "version": "1.1", "query": q, "maximumRecords": 0}
        r = requests.get(url, params=params, timeout=10)
        soup = BeautifulSoup(r.text, 'xml')
        hits = soup.find(re.compile(r'numberOfRecords', re.I))
        print(f"Germany [{q}]: {hits.text if hits else '0'}")

def test_italy_spain():
    # Italy SBN
    url_it = "http://id.sbn.it/opac/iccu/sru.jsp"
    q_it = 'dc.language=jpn'
    r_it = requests.get(url_it, params={"operation": "searchRetrieve", "version": "1.1", "query": q_it, "maximumRecords": 0}, timeout=10)
    soup_it = BeautifulSoup(r_it.text, 'xml')
    hits_it = soup_it.find(re.compile(r'numberOfRecords', re.I))
    print(f"Italy [dc.language=jpn]: {hits_it.text if hits_it else '0'}")

    # Spain BNE
    url_es = "http://datos.bne.es/sru"
    q_es = 'dc.language=jpn'
    r_es = requests.get(url_es, params={"operation": "searchRetrieve", "version": "1.1", "query": q_es, "maximumRecords": 0}, timeout=10)
    soup_es = BeautifulSoup(r_es.text, 'xml')
    hits_es = soup_es.find(re.compile(r'numberOfRecords', re.I))
    print(f"Spain [dc.language=jpn]: {hits_es.text if hits_es else '0'}")

if __name__ == "__main__":
    test_germany_variations()
    test_italy_spain()
