import requests
from bs4 import BeautifulSoup
import re
from collections import Counter
import sys

if sys.platform == 'win32':
    sys.stdout.reconfigure(encoding='utf-8')

def get_k10plus_top_authors_sample(start_year, end_year, num_records=500):
    url = "http://sru.k10plus.de/opac-de-627"
    # Buscamos en el rango usando jah
    # Como jah no soporta rangos en una sola query (vimos que fallaba), 
    # buscaremos el año central o haremos un par de años.
    year = (start_year + end_year) // 2
    print(f"Muestreando autores en K10plus para el año {year}...")
    query = f'pica.spr=jpn and pica.jah={year}'
    params = {
        "operation": "searchRetrieve",
        "version": "1.1",
        "query": query,
        "maximumRecords": num_records,
        "recordSchema": "dc"
    }
    try:
        r = requests.get(url, params=params, timeout=30)
        soup = BeautifulSoup(r.text, 'xml')
        authors = []
        for creator in soup.find_all(re.compile(r'(creator|author)$')):
            name = creator.text.strip()
            if name and not any(x in name.lower() for x in ["editor", "comp.", "et al."]):
                authors.append(name)
        
        top = Counter(authors).most_common(15)
        return top
    except Exception as e:
        print(f"Error: {e}")
        return []

if __name__ == "__main__":
    # Prueba para los años 30 (1935)
    top_30s = get_k10plus_top_authors_sample(1930, 1939)
    print("\nTop 15 Autores en Alemania (Muestra 1935):")
    for auth, count in top_30s:
        print(f"{auth}: {count}")
