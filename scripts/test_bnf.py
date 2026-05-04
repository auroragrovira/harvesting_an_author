import requests
from bs4 import BeautifulSoup
import re

def get_bnf_count(year_start, year_end):
    url = "https://catalogue.bnf.fr/api/SRU"
    # BNF usa bib.language y bib.date
    query = f'bib.language all "jpn" and bib.date all "{year_start}"'
    if year_start != year_end:
        # BNF no soporta rangos fácilmente en SRU, probamos con un año
        pass
    params = {
        "operation": "searchRetrieve",
        "version": "1.2",
        "query": f'bib.language all "jpn" and bib.date adj "{year_start}"',
        "maximumRecords": 0
    }
    try:
        r = requests.get(url, params=params, timeout=30)
        soup = BeautifulSoup(r.text, 'xml')
        hits = soup.find(re.compile(r'numberOfRecords', re.I))
        return int(hits.text) if hits else 0
    except: return 0

if __name__ == "__main__":
    print(f"BNF 1880: {get_bnf_count(1880, 1880)}")
    print(f"BNF 1900: {get_bnf_count(1900, 1900)}")
