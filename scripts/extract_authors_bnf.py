import requests
from bs4 import BeautifulSoup
import re
from collections import Counter
import sys

if sys.platform == 'win32':
    sys.stdout.reconfigure(encoding='utf-8')

def get_bnf_authors_raw(year):
    url = "https://catalogue.bnf.fr/api/SRU"
    query = f'bib.language all "jpn" and bib.date adj "{year}"'
    params = {
        "operation": "searchRetrieve",
        "version": "1.2",
        "query": query,
        "maximumRecords": 100
    }
    try:
        r = requests.get(url, params=params, timeout=30)
        soup = BeautifulSoup(r.text, 'xml')
        authors = []
        for tag in soup.find_all(re.compile(r'(creator|author|contributor)$', re.I)):
            name = tag.text.strip()
            if name and len(name) > 3:
                authors.append(name)
        return authors
    except: return []

if __name__ == "__main__":
    for year in [1890, 1910, 1930]:
        print(f"\n--- FRANCIA ({year}s) ---")
        authors = get_bnf_authors_raw(year)
        top = Counter(authors).most_common(15)
        for auth, count in top:
            print(f"{auth}: {count}")
