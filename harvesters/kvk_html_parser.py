import os
import json
from bs4 import BeautifulSoup
import re
import sys

# Fix for windows console
if sys.platform == 'win32':
    sys.stdout.reconfigure(encoding='utf-8')

# Add parent directory to path to import config
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import config

def parse_kvk_html(file_path):
    if not os.path.exists(file_path):
        print(f"Error: No se encuentra {file_path}")
        return []

    with open(file_path, 'r', encoding='utf-8') as f:
        html_content = f.read()

    soup = BeautifulSoup(html_content, 'lxml')
    all_results = []
    
    # Cada catálogo tiene un 'kvk-result-box'
    boxes = soup.find_all('div', class_='kvk-result-box')
    print(f"Procesando {len(boxes)} bloques de catálogos encontrados en el HTML...")

    for box in boxes:
        # Nombre del catálogo
        catalog_name = "Desconocido"
        head = box.find('div', class_='kvk-result-head')
        if head:
            a_tag = head.find('a')
            if a_tag:
                catalog_name = a_tag.get_text(strip=True)
            else:
                catalog_name = head.get_text(strip=True)

        # Registros
        items = box.find_all('div', class_='kvk-result-item')
        for item in items:
            # Ignorar el botón de "Más resultados"
            if item.get('class') and 'kvk-result-more' in item.get('class'):
                continue
                
            title_elem = item.find('span', class_='kvk-result-title')
            author_elem = item.find('span', class_='kvk-result-author')
            year_elem = item.find('span', class_='kvk-result-year')
            
            title = title_elem.get_text(strip=True) if title_elem else "Sin título"
            author = author_elem.get_text(strip=True) if author_elem else ""
            year_raw = year_elem.get_text(strip=True) if year_elem else "Sin año"
            
            # Limpiar año (extraer 4 dígitos)
            year_match = re.search(r'(\d{4})', year_raw)
            year = int(year_match.group(1)) if year_match else None
            
            res = {
                "catalog": catalog_name,
                "title": title,
                "author": author,
                "year_raw": year_raw,
                "year": year
            }
            all_results.append(res)
            
    return all_results

def main():
    html_file = os.path.join(config.RAW_DATA_DIR, 'kvk_resultados.html')
    results = parse_kvk_html(html_file)
    
    # Filtrar resultados relevantes (1880-1950 y autor Tsubouchi)
    filtered = []
    for r in results:
        year_ok = r['year'] and config.START_YEAR <= r['year'] <= config.END_YEAR
        # Flexibilidad en el autor: Tsubouchi debe estar en author o al inicio del titulo
        author_ok = "tsubouchi" in r['author'].lower() or "tsubouchi" in r['title'].lower()[:30]
        
        if year_ok and author_ok:
            filtered.append(r)
            
    print(f"\n--- Resumen de Extracción del HTML ---")
    print(f"Total de registros leídos: {len(results)}")
    print(f"Registros filtrados (Tsubouchi Autor, {config.START_YEAR}-{config.END_YEAR}): {len(filtered)}")
    
    # Mostrar algunos ejemplos
    for f in filtered[:10]:
        print(f"- [{f['catalog']}] ({f['year']}) {f['title']} | Autor: {f['author']}")
        
    # Guardar en JSONL
    output_path = r'C:\Users\User\Desktop\github\harvesting_an_author\data\raw\kvk_parsed.jsonl'
    with open(output_path, 'w', encoding='utf-8') as f:
        for item in filtered:
            f.write(json.dumps(item, ensure_ascii=False) + '\n')
    
    print(f"\nResultados guardados en: {output_path}")

if __name__ == "__main__":
    main()
