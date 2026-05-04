import requests
from bs4 import BeautifulSoup
import re
from collections import Counter
import sys

if sys.platform == 'win32':
    sys.stdout.reconfigure(encoding='utf-8')

DECADES = [
    (1890, "1890s"),
    (1910, "1910s"),
    (1930, "1930s"),
    (1949, "1940s")
]

def get_k10plus_authors_raw(year):
    url = "http://sru.k10plus.de/opac-de-627"
    query = f'pica.spr=jpn and pica.jah={year}'
    params = {
        "operation": "searchRetrieve",
        "version": "1.1",
        "query": query,
        "maximumRecords": 100,
        "recordSchema": "dc"
    }
    try:
        r = requests.get(url, params=params, timeout=30)
        soup = BeautifulSoup(r.text, 'xml')
        authors = []
        # Buscamos cualquier tag que contenga 'creator', 'author' o 'contributor'
        for tag in soup.find_all(re.compile(r'(creator|author|contributor)$', re.I)):
            name = tag.text.strip()
            if name and len(name) > 3:
                authors.append(name)
        return authors
    except: return []

if __name__ == "__main__":
    for year, name in DECADES:
        print(f"\n--- ALEMANIA ({name}) ---")
        authors = get_k10plus_authors_raw(year)
        top = Counter(authors).most_common(15)
        for auth, count in top:
            print(f"{auth}: {count}")
