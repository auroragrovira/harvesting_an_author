import json
import os
from collections import Counter

PROCESSED_DIR = "data/processed"
RAW_DIR = "data/raw"

def unify_all():
    all_records = []
    
    # Archivos a procesar
    files = [
        "master_harvest.jsonl",
        "rescue_harvest.jsonl",
        "deep_harvest.jsonl" # El nuevo harvest profundo
    ]
    
    for filename in files:
        path = os.path.join(RAW_DIR, filename)
        if not os.path.exists(path):
            continue
            
        print(f"Procesando {filename}...")
        with open(path, 'r', encoding='utf-8') as f:
            for line in f:
                data = json.loads(line)
                # Normalizar estructura básica
                record = {
                    "title": data.get("title", "Sin título"),
                    "year": data.get("year"),
                    "source": data.get("source", "Unknown"),
                    "original_file": filename
                }
                # Intentar identificar rol (si es posible)
                authors_raw = str(data.get("author_raw", data.get("author", "")))
                if "Herausgeber" in authors_raw or "editor" in authors_raw.lower():
                    record["role"] = "Editor"
                else:
                    record["role"] = "Author/Other"
                
                all_records.append(record)

    # Guardar unificado (total_results.jsonl)
    output_path = os.path.join(PROCESSED_DIR, "total_results_deep.jsonl")
    with open(output_path, 'w', encoding='utf-8') as f:
        for rec in all_records:
            f.write(json.dumps(rec, ensure_ascii=False) + '\n')
            
    print(f"\nUnificación finalizada. Registros totales: {len(all_records)}")
    
    # Análisis de duplicados por título y año
    titles = [f"{r['title']} ({r['year']})" for r in all_records]
    counts = Counter(titles)
    uniques = len(counts)
    
    print(f"Registros únicos (Título + Año): {uniques}")
    print(f"Registros repetidos: {len(all_records) - uniques}")
    
    # Análisis de roles
    roles = Counter([r.get("role") for r in all_records])
    print(f"\nDistribución de roles estimada:")
    for role, count in roles.items():
        print(f"  {role}: {count}")

if __name__ == "__main__":
    unify_all()
