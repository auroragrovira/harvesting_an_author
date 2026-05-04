import json
import collections
import re
import sys

# Asegurar que la salida maneje UTF-8 en Windows
if sys.platform == 'win32':
    sys.stdout.reconfigure(encoding='utf-8')

FILE_PATH = r'C:\Users\User\Desktop\github\harvesting_an_author\data\processed\total_results.jsonl'

def analyze_diffusion():
    records = []
    if not os.path.exists(FILE_PATH):
        print(f"Error: No existe el archivo {FILE_PATH}")
        return

    with open(FILE_PATH, 'r', encoding='utf-8') as f:
        for line in f:
            if line.strip():
                records.append(json.loads(line))

    # 1. Distribución Geográfica
    countries = collections.Counter()
    for r in records:
        source = r.get("source", "").lower()
        if any(kw in source for kw in ["de", "germany", "k10plus", "lobid", "bayern", "berlin", "nrw", "bibliotheksverbund"]):
            countries["Alemania"] += 1
        elif any(kw in source for kw in ["fr", "france", "bnf", "französische"]):
            countries["Francia"] += 1
        elif any(kw in source for kw in ["be", "belgium", "belgian"]):
            countries["Bélgica"] += 1
        elif any(kw in source for kw in ["dk", "denmark", "dänische"]):
            countries["Dinamarca"] += 1
        elif any(kw in source for kw in ["se", "sweden", "libris", "suecia"]):
            countries["Suecia"] += 1
        else:
            countries["Otros/Desconocido"] += 1

    # 2. Distribución Cronológica (Décadas)
    decades = collections.Counter()
    for r in records:
        year = r.get("year")
        if isinstance(year, int):
            decade = (year // 10) * 10
            decades[decade] += 1
        else:
            decades["Sin fecha"] += 1

    # 3. Obras más frecuentes (Normalizadas)
    def normalize_title(t):
        if not t: return ""
        t = t.lower()
        # Conservar caracteres alfanuméricos pero simplificar
        t = re.sub(r'[^\w\s]', '', t)
        return " ".join(t.split())

    titles = collections.Counter()
    for r in records:
        nt = normalize_title(r.get("title", ""))
        if nt:
            titles[nt] += 1

    # 4. Idiomas / Traducciones (Heurística)
    translations = 0
    japanese_titles = 0
    for r in records:
        title = r.get("title", "").lower()
        if any(w in title for w in ["légende", "dramatique", "actes", "letters", "translation", "lecture", "robotics", "memorial theatre"]):
            translations += 1
        else:
            japanese_titles += 1

    # 5. Reporte formateado
    print("# REPORT: DIFUSIÓN DE TSUBOUCHI SHOYO EN EUROPA")
    print(f"\nTotal de registros analizados: {len(records)}")
    
    print("\n## 1. DISTRIBUCIÓN POR PAÍSES")
    for k, v in countries.most_common():
        percentage = (v / len(records)) * 100
        print(f"- **{k}**: {v} ({percentage:.1f}%)")

    print("\n## 2. EVOLUCIÓN CRONOLÓGICA")
    for k in sorted(decades.keys(), key=lambda x: (0, x) if isinstance(x, int) else (1, 0)):
        print(f"- **{k}s**: {decades[k]} registros")

    print("\n## 3. OBRAS MÁS DIFUNDIDAS (PRESENCIA EN CATÁLOGOS)")
    for k, v in titles.most_common(12):
        print(f"- {v} menciones: {k.capitalize()}")

    print("\n## 4. NATURALEZA DEL CONTENIDO")
    print(f"- **Traducciones o estudios en lenguas europeas**: {translations}")
    print(f"- **Obras en japonés (originales o transliteradas)**: {japanese_titles}")
    print("\n*Nota: La alta presencia de obras en japonés en catálogos europeos (especialmente Alemania) sugiere una fuerte actividad de coleccionismo académico.*")

import os
if __name__ == "__main__":
    analyze_diffusion()
