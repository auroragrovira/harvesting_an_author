import requests
from bs4 import BeautifulSoup
import re
import time

def get_bnf_decade(start_year, end_year):
    total = 0
    url = "https://catalogue.bnf.fr/api/SRU"
    for year in range(start_year, end_year + 1):
        params = {
            "operation": "searchRetrieve",
            "version": "1.2",
            "query": f'bib.language all "jpn" and bib.date adj "{year}"',
            "maximumRecords": 0
        }
        try:
            r = requests.get(url, params=params, timeout=30)
            soup = BeautifulSoup(r.text, 'xml')
            hits = soup.find(re.compile(r'numberOfRecords', re.I))
            if hits:
                total += int(hits.text)
            time.sleep(0.5) # Respeto a la API
        except: pass
    return total

if __name__ == "__main__":
    print("Obteniendo datos BNF por décadas...")
    print(f"1880s: {get_bnf_decade(1880, 1889)}")
    print(f"1890s: {get_bnf_decade(1890, 1899)}")
    print(f"1900s: {get_bnf_decade(1900, 1909)}")
    print(f"1910s: {get_bnf_decade(1910, 1919)}")
    print(f"1920: {get_bnf_decade(1920, 1920)}")
