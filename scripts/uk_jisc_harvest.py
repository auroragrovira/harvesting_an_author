import requests
from bs4 import BeautifulSoup
import re
import time
import sys
import json

if sys.platform == 'win32':
    sys.stdout.reconfigure(encoding='utf-8')

DECADES = [
    ("1880-1889", 1880, 1889),
    ("1890-1899", 1890, 1899),
    ("1900-1909", 1900, 1909),
    ("1910-1919", 1910, 1919),
    ("1920-1929", 1920, 1929),
    ("1930-1939", 1930, 1939),
    ("1940-1950", 1940, 1950)
]

def get_jisc_count(query):
    url = "https://discover.libraryhub.jisc.ac.uk/search"
    params = {"q": query}
    try:
        r = requests.get(url, params=params, timeout=20)
        soup = BeautifulSoup(r.text, 'html.parser')
        # Buscamos el texto que indica el número de resultados (ej: "1 - 20 of 154")
        summary = soup.find('p', class_='result-summary')
        if summary:
            match = re.search(r'of ([\d,]+)', summary.text)
            if match:
                return int(match.group(1).replace(',', ''))
        # Si hay pocos resultados, el summary puede ser diferente o no estar
        if "No results found" in r.text:
            return 0
        # Si solo hay una página de resultados, contamos los items
        items = soup.find_all('li', class_='result')
        return len(items)
    except: return 0

if __name__ == "__main__":
    print("EXTRACCIÓN DE DATOS DE ALTA PRECISIÓN: REINO UNIDO (JISC)")
    print("-" * 60)
    
    results = {}
    
    for label, start, end in DECADES:
        # 1. Baseline: Obras en japonés en el periodo
        # La sintaxis de Jisc para idioma es lang:jpn
        q_baseline = f'lang:jpn yr:{start}-{end}'
        count_baseline = get_jisc_count(q_baseline)
        
        # 2. Tsubouchi como Autor (usando variantes)
        q_author = f'au:"Tsubouchi" yr:{start}-{end}'
        count_author = get_jisc_count(q_author)
        
        # 3. Tsubouchi como Editor/Todo (usando variantes)
        # Jisc no separa fácilmente editor, así que usamos la búsqueda general menos la de autor
        q_total = f'Tsubouchi yr:{start}-{end}'
        count_total = get_jisc_count(q_total)
        count_editor = max(0, count_total - count_author)
        
        results[label] = {
            "baseline": count_baseline,
            "author": count_author,
            "editor": count_editor
        }
        print(f"{label}: Baseline={count_baseline}, Tsubouchi Author={count_author}, Tsubouchi Editor={count_editor}")
        time.sleep(1) # Respeto al servidor

    print("\nResumen final para el reporte:")
    print(json.dumps(results, indent=2))
