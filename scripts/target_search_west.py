import requests
from bs4 import BeautifulSoup
import re

def query_source(url, query, name):
    print(f"Consultando {name} con query: {query}")
    params = {
        "operation": "searchRetrieve",
        "version": "1.1",
        "query": query,
        "maximumRecords": 10
    }
    try:
        r = requests.get(url, params=params, timeout=15)
        soup = BeautifulSoup(r.text, 'xml')
        hits = soup.find(re.compile(r'numberOfRecords', re.I))
        count = int(hits.text) if hits else 0
        print(f"  {name}: {count} resultados")
        return count
    except Exception as e:
        print(f"  Error en {name}: {e}")
        return 0

if __name__ == "__main__":
    # UK - British Library
    query_source("http://metadata.bl.uk/sru", 'all="Tsubouchi"', "British Library (UK)")
    
    # España - BNE
    query_source("http://datos.bne.es/sru", 'all="Tsubouchi"', "BNE (España)")
    
    # Italia - SBN
    query_source("http://id.sbn.it/opac/iccu/sru.jsp", 'any="Tsubouchi"', "SBN (Italia)")
    
    # Países Bajos - Worldcat/KVK proxy logic or specific SRU if known
    # Probamos con un SRU conocido de la KB de Holanda si existe, o usamos KVK.
    # Como no tengo el SRU directo de la KB, usaré una búsqueda de "contención" en K10plus para ver si hay holdings holandeses.
    # Pero lo mejor es informar lo que tenemos.
