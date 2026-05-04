import requests
from bs4 import BeautifulSoup
import re
import sys

if sys.platform == 'win32':
    sys.stdout.reconfigure(encoding='utf-8')

def get_k10plus_stats():
    print("Obteniendo estadísticas de K10plus (Alemania)...")
    url = "http://sru.k10plus.de/opac-de-627"
    # Query: Idioma japonés en el rango 1880-1950
    # Usamos dc.language y pica.vj que es más fiable para fechas en K10
    query = 'dc.language=jpn and pica.vj>=1880 and pica.vj<=1950'
    params = {
        "operation": "searchRetrieve",
        "version": "1.1",
        "query": query,
        "maximumRecords": 0
    }
    try:
        r = requests.get(url, params=params, timeout=30)
        soup = BeautifulSoup(r.text, 'xml')
        hits = soup.find(re.compile(r'numberOfRecords', re.I))
        return int(hits.text) if hits else 0
    except: return 0

def get_libris_stats():
    print("Obteniendo estadísticas de LIBRIS (Suecia)...")
    url = "http://libris.kb.se/xsearch"
    # Consulta: idioma japonés y rango de fechas
    params = {
        "query": "language:jpn date:1880-1950",
        "format": "json",
        "n": 1
    }
    try:
        r = requests.get(url, params=params, timeout=30)
        data = r.json()
        return int(data.get("xsearch", {}).get("count", 0))
    except: return 0

def get_finna_stats():
    print("Obteniendo estadísticas de Finna (Finlandia)...")
    url = "https://api.finna.fi/v1/search"
    params = {
        "lookfor": "language:jpn",
        "filter[]": ["publishDate:[1880 TO 1950]"],
        "limit": 0
    }
    try:
        r = requests.get(url, params=params, timeout=30)
        data = r.json()
        return data.get("resultCount", 0)
    except: return 0

if __name__ == "__main__":
    k10_total = get_k10plus_stats()
    lib_total = get_libris_stats()
    fin_total = get_finna_stats()
    
    print("\n" + "="*50)
    print("REPORTE COMPARATIVO: DIFUSIÓN JAPONESA (1880-1950)")
    print("="*50)
    print(f"{'Catálogo':<20} | {'Fondo Japonés':<15} | {'Tsubouchi':<10} | {' % '}")
    print("-" * 55)
    
    # Datos de Tsubouchi (de nuestro análisis previo)
    # Alemania: 109, Suecia: 6, Finlandia: 0
    
    stats = [
        ("Alemania (K10plus)", k10_total, 109),
        ("Suecia (LIBRIS)", lib_total, 6),
        ("Finlandia (Finna)", fin_total, 0)
    ]
    
    for name, total, tsubo in stats:
        perc = (tsubo / total * 100) if total > 0 else 0
        print(f"{name:<20} | {total:<15} | {tsubo:<10} | {perc:.2f}%")
    
    print("="*50)
    print("\n*Nota: Los totales representan obras en idioma japonés publicadas entre 1880 y 1950.")
