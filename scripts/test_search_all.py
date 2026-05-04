import requests
from bs4 import BeautifulSoup
import re

def test_all_vs_per():
    url = "http://sru.k10plus.de/opac-de-627"
    
    # 1. Búsqueda por pica.per (la que usamos)
    q_per = 'pica.per="Tsubouchi, Shoyo"'
    r_per = requests.get(url, params={"operation": "searchRetrieve", "version": "1.1", "query": q_per, "maximumRecords": 0})
    hits_per = BeautifulSoup(r_per.text, 'xml').find(re.compile(r'numberOfRecords', re.I)).text

    # 2. Búsqueda por pica.all (campo general)
    q_all = 'pica.all="Tsubouchi, Shoyo"'
    r_all = requests.get(url, params={"operation": "searchRetrieve", "version": "1.1", "query": q_all, "maximumRecords": 0})
    hits_all = BeautifulSoup(r_all.text, 'xml').find(re.compile(r'numberOfRecords', re.I)).text

    print(f"Resultados por PER (Persona): {hits_per}")
    print(f"Resultados por ALL (Todo): {hits_all}")

if __name__ == "__main__":
    test_all_vs_per()
