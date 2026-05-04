import requests
from bs4 import BeautifulSoup
import re

def query_uk_universities(variant):
    # Intentamos con Oxford y Cambridge (puntos de entrada SRU conocidos o proxies)
    # Oxford SOLO SRU
    oxford_url = "http://solo.bodleian.ox.ac.uk/sru/"
    # Cambridge SRU
    cambridge_url = "https://search.lib.cam.ac.uk/sru"
    
    # Probamos también con el agregador nacional si responde a SRU
    jisc_url = "http://discover.libraryhub.jisc.ac.uk/sru"

    sources = [
        (oxford_url, "Oxford (UK)"),
        (cambridge_url, "Cambridge (UK)"),
        (jisc_url, "Jisc National (UK)")
    ]

    for url, name in sources:
        print(f"Consultando {name} para '{variant}'...")
        params = {
            "operation": "searchRetrieve",
            "version": "1.1",
            "query": f'dc.title all "{variant}" or dc.creator all "{variant}"',
            "maximumRecords": 10
        }
        try:
            r = requests.get(url, params=params, timeout=15)
            soup = BeautifulSoup(r.text, 'xml')
            hits = soup.find(re.compile(r'numberOfRecords', re.I))
            count = int(hits.text) if hits else 0
            print(f"  {name}: {count} resultados")
        except Exception as e:
            print(f"  {name}: Error de conexión o no disponible.")

if __name__ == "__main__":
    query_uk_universities("Tsubouchi")
