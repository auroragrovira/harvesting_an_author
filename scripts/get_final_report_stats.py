import json
import os
from collections import Counter

def get_new_report_stats():
    # Cargar todos los registros unificados (usando el deep)
    records = []
    path = "data/processed/total_results_deep.jsonl"
    if os.path.exists(path):
        with open(path, 'r', encoding='utf-8') as f:
            for line in f:
                records.append(json.loads(line))
    
    # Añadir los globales
    global_path = "data/raw/global_deep_harvest.jsonl"
    if os.path.exists(global_path):
        with open(global_path, 'r', encoding='utf-8') as f:
            for line in f:
                records.append(json.loads(line))

    # 1. Distribución Geográfica
    sources = [r.get("source", "Unknown") for r in records]
    countries = []
    for s in sources:
        if "DE" in s or "K10" in s or "lobid" in s or "BVB" in s: countries.append("Alemania")
        elif "FI" in s or "Finna" in s: countries.append("Finlandia")
        elif "FR" in s or "BNF" in s or "Sudoc" in s: countries.append("Francia")
        elif "ES" in s or "REBIUN" in s or "Hispana" in s: countries.append("España")
        elif "UK" in s or "British" in s: countries.append("Reino Unido")
        elif "CH" in s or "Swiss" in s: countries.append("Suiza")
        elif "SE" in s or "Libris" in s: countries.append("Suecia")
        else: countries.append("Otros")
    
    geo_stats = Counter(countries)
    
    # 2. Cronología
    years = [r.get("year") for r in records if r.get("year")]
    decades = []
    for y in years:
        if y < 1900: decades.append("1880-1899")
        elif y < 1910: decades.append("1900-1909")
        elif y < 1920: decades.append("1910-1919")
        elif y < 1930: decades.append("1920-1929")
        elif y < 1940: decades.append("1930-1939")
        elif y < 1950: decades.append("1940-1949")
        else: decades.append("Post-1950")
    
    chrono_stats = Counter(decades)
    
    print("ESTADÍSTICAS PARA EL NUEVO REPORTE:")
    print(f"Total Registros: {len(records)}")
    print("\nGeografía:")
    for k, v in geo_stats.most_common():
        print(f"  {k}: {v} ({(v/len(records))*100:.1f}%)")
    
    print("\nCronología (con años identificados):")
    for k, v in sorted(chrono_stats.items()):
        print(f"  {k}: {v}")

if __name__ == "__main__":
    get_new_report_stats()
