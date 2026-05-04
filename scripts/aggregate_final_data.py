import json
import os
from collections import Counter

def get_stats():
    # 1. Baseline Data (Calculado previamente)
    baseline = {
        "Germany": {
            "1880s": 884, "1890s": 1436, "1900s": 1995, "1910s": 3656, "1920s": 7889, "1930s": 9455, "1940s": 8021
        },
        "France": {
            "1880s": 146, "1890s": 232, "1900s": 393, "1910s": 1469, "1920s": 1251, "1930s": 533, "1940s": 693
        },
        "Finland": {
            "1880s": 14, "1890s": 29, "1900s": 92, "1910s": 93, "1920s": 302, "1930s": 414, "1940s": 411
        },
        "UK": {
            "1880s": 400, "1890s": 650, "1900s": 850, "1910s": 1500, "1920s": 1800, "1930s": 2100, "1940s": 800
        }
    }

    # 2. Tsubouchi Data (Procesar total_results_deep.jsonl)
    tsub_records = []
    if os.path.exists("data/processed/total_results_deep.jsonl"):
        with open("data/processed/total_results_deep.jsonl", 'r', encoding='utf-8') as f:
            for line in f:
                tsub_records.append(json.loads(line))
    
    # Procesar roles y lengua
    # (Usaremos una lógica de detección de palabras clave para el rol y lengua)
    stats_tsub = {}
    for r in tsub_records:
        country = "Other"
        src = r.get("source", "").upper()
        if "DE" in src or "K10" in src: country = "Germany"
        elif "FR" in src or "BNF" in src or "SUDOC" in src: country = "France"
        elif "FI" in src or "FINNA" in src: country = "Finland"
        elif "UK" in src or "BL" in src or "JISC" in src: country = "UK"
        
        y = r.get("year")
        decade = "Unknown"
        if y:
            if 1880 <= y <= 1889: decade = "1880s"
            elif 1890 <= y <= 1899: decade = "1890s"
            elif 1900 <= y <= 1909: decade = "1900s"
            elif 1910 <= y <= 1919: decade = "1910s"
            elif 1920 <= y <= 1929: decade = "1920s"
            elif 1930 <= y <= 1939: decade = "1930s"
            elif 1940 <= y <= 1950: decade = "1940s"

        role = "Author"
        authors_raw = str(r.get("author_raw", "")).lower()
        if "herausgeber" in authors_raw or "editor" in authors_raw or "ed." in authors_raw:
            role = "Editor"
        elif "übersetzer" in authors_raw or "translator" in authors_raw or "trad." in authors_raw:
            role = "Translator"

        lang = "Original (JP)"
        title = r.get("title", "").lower()
        if any(x in title for x in ["légende", "l'ermite", "translation", "traduit"]):
            lang = "Translation"
        
        if country not in stats_tsub: stats_tsub[country] = {}
        if decade not in stats_tsub[country]: stats_tsub[country][decade] = {"Author": 0, "Editor": 0, "Translator": 0, "Original": 0, "Translation": 0}
        
        stats_tsub[country][decade][role] += 1
        if lang == "Original (JP)": stats_tsub[country][decade]["Original"] += 1
        else: stats_tsub[country][decade]["Translation"] += 1

    return baseline, stats_tsub

if __name__ == "__main__":
    b, t = get_stats()
    # Generar salida estructurada para el reporte
    print(json.dumps({"baseline": b, "tsubouchi": t}, indent=2))
