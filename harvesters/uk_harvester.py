import requests
import json
import os
import sys
import re

# Add parent directory to path to import config
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import config

def fetch_uk_via_open_library(surname):
    """
    Usa Open Library para encontrar registros que provengan de bibliotecas de UK 
    buscando por apellido para capturar todas las variantes.
    """
    print(f"Buscando registros de UK para '{surname}' (todas las variantes)...")
    url = "https://openlibrary.org/search.json"
    params = {
        "author": surname,
        "limit": 500
    }
    
    # Variantes confirmadas de nuestro autor
    confirmed_variants = ['shoyo', 'yuzo', 'shōyō', 'shoyou', 'yuzou', 'shmyo']
    
    try:
        response = requests.get(url, params=params, timeout=30)
        data = response.json()
        docs = data.get('docs', [])
        
        uk_records = []
        for doc in docs:
            # 1. Verificar si el autor es efectivamente el nuestro
            author_names = doc.get('author_name', [])
            is_our_author = False
            for name in author_names:
                if any(v in name.lower() for v in confirmed_variants):
                    is_our_author = True
                    break
            
            if not is_our_author: continue

            # 2. Verificar traza de UK
            source_records = doc.get('source_records', [])
            is_uk = False
            source_library = "Open Library (UK Source)"
            
            for src in source_records:
                if any(x in src.lower() for x in ['oxford', 'britishlibrary', 'bl', 'cambridge', 'bodleian', 'wellcome']):
                    is_uk = True
                    source_library = f"UK Library ({src.split(':')[0]})"
                    break
            
            publish_place = doc.get('publish_place', [])
            if any('london' in p.lower() for p in publish_place):
                is_uk = True
                source_library = "UK Edition (London)"

            if is_uk:
                years = doc.get('publish_year', [])
                for yr in years:
                    if config.START_YEAR <= yr <= config.END_YEAR:
                        uk_records.append({
                            "source": source_library,
                            "title": doc.get('title'),
                            "year": yr,
                            "author": ", ".join(author_names),
                            "place": publish_place
                        })
        return uk_records
    except Exception as e:
        print(f"Error: {e}")
        return []

def main():
    uk_data = fetch_uk_via_open_library("Tsubouchi")
    
    print(f"\nFinalizada búsqueda UK. Registros encontrados: {len(uk_data)}")
    for rec in uk_data:
        print(f" - {rec['year']}: {rec['title']} ({rec['source']})")
        
    output_path = os.path.join(config.RAW_DATA_DIR, "uk_harvest.jsonl")
    with open(output_path, 'w', encoding='utf-8') as f:
        for item in uk_data:
            f.write(json.dumps(item, ensure_ascii=False) + '\n')

if __name__ == "__main__":
    main()
