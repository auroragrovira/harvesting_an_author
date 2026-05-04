import requests
from bs4 import BeautifulSoup
import sys
import re

if sys.platform == 'win32':
    sys.stdout.reconfigure(encoding='utf-8')

def inspect_record():
    url = "http://sru.k10plus.de/opac-de-627"
    params = {
        "operation": "searchRetrieve",
        "version": "1.1",
        "query": "dc.language=jpn",
        "maximumRecords": 1,
        "recordSchema": "dc"
    }
    r = requests.get(url, params=params, timeout=30)
    soup = BeautifulSoup(r.text, 'xml')
    date = soup.find(re.compile(r'date$'))
    lang = soup.find(re.compile(r'language$'))
    print(f"Fecha encontrada: {date.text if date else 'No'}")
    print(f"Idioma encontrado: {lang.text if lang else 'No'}")

if __name__ == "__main__":
    inspect_record()
