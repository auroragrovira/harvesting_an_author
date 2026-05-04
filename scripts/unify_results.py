import os
import json
import re
from collections import Counter

# Configuración de rutas
BASE_DIR = r'C:\Users\User\Desktop\github\harvesting_an_author'
RAW_DATA_DIR = os.path.join(BASE_DIR, 'data', 'raw')
OUTPUT_DIR = os.path.join(BASE_DIR, 'data', 'processed')
OUTPUT_FILE = os.path.join(OUTPUT_DIR, 'total_results.jsonl')

def normalize_text(text):
    if not text:
        return ""
    # Convertir a minúsculas, quitar puntuación y espacios extras
    text = text.lower()
    text = re.sub(r'[^\w\s]', '', text)
    text = " ".join(text.split())
    return text

def unify_data():
    all_records = []
    
    # Archivos a procesar (solo los que tienen datos según el listado previo)
    files_to_process = [
        'kvk_parsed.jsonl',
        'libris_clean.jsonl',
        'master_harvest.jsonl',
        'national_aggregators.jsonl',
        'k10plus_clean.jsonl'
    ]
    
    for filename in files_to_process:
        path = os.path.join(RAW_DATA_DIR, filename)
        if not os.path.exists(path):
            continue
            
        print(f"Procesando {filename}...")
        with open(path, 'r', encoding='utf-8') as f:
            for line in f:
                if not line.strip():
                    continue
                try:
                    data = json.loads(line)
                    # Normalizar esquema
                    record = {
                        "title": data.get("title", "Sin título"),
                        "author": data.get("author", data.get("author_name", "Desconocido")),
                        "year": data.get("year", data.get("year_raw", "Sin fecha")),
                        "source": data.get("source", data.get("source_catalog", data.get("catalog", "Desconocida"))),
                        "original_file": filename
                    }
                    all_records.append(record)
                except Exception as e:
                    print(f"  Error en {filename}: {e}")

    # Análisis de duplicados
    # Usaremos una tupla de (título_normalizado, año) como clave de "obra"
    works_counter = Counter()
    for rec in all_records:
        norm_title = normalize_text(rec["title"])
        year = str(rec["year"])
        works_counter[(norm_title, year)] += 1

    # Guardar resultados
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    with open(OUTPUT_FILE, 'w', encoding='utf-8') as f:
        for rec in all_records:
            f.write(json.dumps(rec, ensure_ascii=False) + '\n')

    # Estadísticas
    total_total = len(all_records)
    unique_works = len(works_counter)
    repeated_works = sum(1 for count in works_counter.values() if count > 1)
    total_repeated_records = sum(count for count in works_counter.values() if count > 1)

    print("\n--- RESUMEN DE UNIFICACIÓN ---")
    print(f"Total de registros acumulados: {total_total}")
    print(f"Obras únicas identificadas (por título y año): {unique_works}")
    print(f"Obras que tienen más de un ejemplar/registro: {repeated_works}")
    print(f"Total de registros que son duplicados o repeticiones: {total_repeated_records}")
    print(f"\nArchivo guardado en: {OUTPUT_FILE}")

if __name__ == "__main__":
    unify_data()
