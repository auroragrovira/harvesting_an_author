import json
import re
import sys

if sys.platform == 'win32':
    sys.stdout.reconfigure(encoding='utf-8')

# Patrones para inferir roles desde títulos
SHAKESPEARE_TITLES = [
    "shimuberin", "makubesu", "oserō", "hamureto", "riya ō", "temupesuto",
    "henrī", "richādo", "juriasu", "toroirasu", "perikurīzu", "winzā",
    "shēkusupiya", "shakespeare", "shimuberin", "koi no honeorizon",
    "muda sawagi", "sue yokereba", "machigai tsuzuki", "oki ni mesumama",
    "fuyu no yobanashi", "antonī to kureopatora", "jon ō",
    "shinshū shēkusupiya", "shinshū shākusupiya"
]

EDITOR_TITLES = [
    "dai nanboku zenshū", "nanboku zenshū", "kokugeki yōran",
    "kokumin no nihonshi", "meisakushū"
]

TRANSLATION_INDICATORS = [
    "légende", "l'ermite", "ourashima", "traduit", "traducción",
    "la esencia de la novela", "the essence of the novel",
    "xiao shuo shen sui"  # Chinese translation of Shōsetsu Shinzui
]

SECONDARY_LIT = [
    "development of realism", "phenomenology of meiji",
    "detective fiction", "alien within", "postcolonial",
    "concealment of politics", "ibsen in japan", "anatomie des alltags",
    "columbia companion", "modern japanese literature",
    "fiction writers", "collected writings", "balkonplatz",
    "human resources and crew", "translating others",
    "searching for wagner", "shakespeare in succession",
    "shakespeare in japan", "kabuki plays on stage",
    "translation in modern japan", "modern japanese aesthetics",
    "masterpieces of chikamatsu", "novel's other",
    "japanese humour", "japanese literary theories",
    "the japanese shakespeare", "bungaku o sagase"
]

def classify_record(rec):
    title = rec.get("title", "").lower()
    role_field = rec.get("role", "Author/Other")
    
    # 1. Infer role
    role = "Author"
    if any(t in title for t in SHAKESPEARE_TITLES):
        role = "Translator"
    elif any(t in title for t in EDITOR_TITLES):
        role = "Editor"
    elif "editor" in role_field.lower() or "herausgeber" in role_field.lower():
        role = "Editor"
    elif any(t in title for t in SECONDARY_LIT):
        role = "Subject"  # Tsubouchi is the subject, not author/editor
    
    # 2. Infer language
    lang = "Japanese (Original)"
    if any(t in title for t in TRANSLATION_INDICATORS):
        lang = "Translation"
    elif any(t in title for t in SECONDARY_LIT):
        lang = "Secondary Literature"
    elif title.startswith("the ") or title.startswith("a ") or "ein " in title:
        lang = "Secondary Literature"
    
    # 3. Decade
    y = rec.get("year")
    decade = "Unknown"
    if y:
        if 1880 <= y <= 1889: decade = "1880s"
        elif 1890 <= y <= 1899: decade = "1890s"
        elif 1900 <= y <= 1909: decade = "1900s"
        elif 1910 <= y <= 1919: decade = "1910s"
        elif 1920 <= y <= 1929: decade = "1920s"
        elif 1930 <= y <= 1939: decade = "1930s"
        elif 1940 <= y <= 1950: decade = "1940s"
        else: decade = "Post-1950"
    
    # 4. Country
    src = rec.get("source", "").upper()
    if "DE" in src or "K10" in src or "LOBID" in src or "BVB" in src:
        country = "Germany"
    elif "FR" in src or "BNF" in src or "SUDOC" in src:
        country = "France"
    elif "FI" in src or "FINNA" in src:
        country = "Finland"
    elif "UK" in src or "BL" in src:
        country = "UK"
    elif "BE" in src or "BELGIUM" in src:
        country = "Belgium"
    elif "SE" in src or "LIBRIS" in src:
        country = "Sweden"
    elif "DK" in src or "DÄNISCH" in src:
        country = "Denmark"
    else:
        country = "Germany"  # Default for K10plus
    
    return {
        "title": rec.get("title"),
        "year": y,
        "decade": decade,
        "country": country,
        "role": role,
        "language": lang,
        "source": rec.get("source")
    }

def main():
    records = []
    
    # Load deep results
    with open("data/processed/total_results_deep.jsonl", 'r', encoding='utf-8') as f:
        for line in f:
            if line.strip():
                records.append(json.loads(line))
    
    # Load global harvest
    if __import__('os').path.exists("data/raw/global_deep_harvest.jsonl"):
        with open("data/raw/global_deep_harvest.jsonl", 'r', encoding='utf-8') as f:
            for line in f:
                if line.strip():
                    records.append(json.loads(line))
    
    # Load KVK
    if __import__('os').path.exists("data/raw/kvk_parsed.jsonl"):
        with open("data/raw/kvk_parsed.jsonl", 'r', encoding='utf-8') as f:
            for line in f:
                if line.strip():
                    d = json.loads(line)
                    cat = d.get("catalog", "")
                    if "BVB" in cat or "HBZ" in cat or "KOBV" in cat:
                        d["source"] = "K10plus (DE)"
                    elif "Französisch" in cat or "BNF" in cat:
                        d["source"] = "BNF (FR)"
                    elif "Belgian" in cat:
                        d["source"] = "Belgium (BE)"
                    elif "Dänisch" in cat:
                        d["source"] = "Denmark (DK)"
                    else:
                        d["source"] = cat
                    records.append(d)
    
    classified = [classify_record(r) for r in records]
    
    # --- STATS ---
    print("=" * 70)
    print("COMPREHENSIVE ANALYSIS OF TSUBOUCHI SHŌYŌ RECORDS")
    print("=" * 70)
    
    # Filter period 1880-1950
    hist = [r for r in classified if r["decade"] not in ("Unknown", "Post-1950")]
    post = [r for r in classified if r["decade"] == "Post-1950"]
    
    print(f"\nTotal records: {len(classified)}")
    print(f"  Historical (1880-1950): {len(hist)}")
    print(f"  Modern (post-1950): {len(post)}")
    print(f"  Unknown date: {len([r for r in classified if r['decade'] == 'Unknown'])}")
    
    # By decade
    print("\n--- HISTORICAL RECORDS BY DECADE ---")
    decades = ["1880s", "1890s", "1900s", "1910s", "1920s", "1930s", "1940s"]
    for d in decades:
        recs = [r for r in hist if r["decade"] == d]
        authors = len([r for r in recs if r["role"] == "Author"])
        editors = len([r for r in recs if r["role"] == "Editor"])
        translators = len([r for r in recs if r["role"] == "Translator"])
        subjects = len([r for r in recs if r["role"] == "Subject"])
        jp = len([r for r in recs if r["language"] == "Japanese (Original)"])
        tr = len([r for r in recs if r["language"] == "Translation"])
        sec = len([r for r in recs if r["language"] == "Secondary Literature"])
        print(f"  {d}: {len(recs)} total | Author={authors}, Editor={editors}, Translator={translators}, Subject={subjects} | JP={jp}, Trans={tr}, SecLit={sec}")
    
    # By country (all periods)
    print("\n--- ALL RECORDS BY COUNTRY ---")
    countries = set(r["country"] for r in classified)
    for c in sorted(countries):
        recs = [r for r in classified if r["country"] == c]
        authors = len([r for r in recs if r["role"] == "Author"])
        editors = len([r for r in recs if r["role"] == "Editor"])
        translators = len([r for r in recs if r["role"] == "Translator"])
        subjects = len([r for r in recs if r["role"] == "Subject"])
        jp = len([r for r in recs if r["language"] == "Japanese (Original)"])
        tr = len([r for r in recs if r["language"] == "Translation"])
        sec = len([r for r in recs if r["language"] == "Secondary Literature"])
        print(f"  {c}: {len(recs)} total | Author={authors}, Editor={editors}, Translator={translators}, Subject={subjects} | JP={jp}, Trans={tr}, SecLit={sec}")
    
    # Historical by country
    print("\n--- HISTORICAL (1880-1950) BY COUNTRY ---")
    for c in sorted(countries):
        recs = [r for r in hist if r["country"] == c]
        if not recs: continue
        authors = len([r for r in recs if r["role"] == "Author"])
        editors = len([r for r in recs if r["role"] == "Editor"])
        translators = len([r for r in recs if r["role"] == "Translator"])
        subjects = len([r for r in recs if r["role"] == "Subject"])
        jp = len([r for r in recs if r["language"] == "Japanese (Original)"])
        tr = len([r for r in recs if r["language"] == "Translation"])
        sec = len([r for r in recs if r["language"] == "Secondary Literature"])
        print(f"  {c}: {len(recs)} total | Author={authors}, Editor={editors}, Translator={translators}, Subject={subjects} | JP={jp}, Trans={tr}, SecLit={sec}")

    # Historical by country AND decade
    print("\n--- HISTORICAL BY COUNTRY AND DECADE ---")
    for c in sorted(countries):
        recs_c = [r for r in hist if r["country"] == c]
        if not recs_c: continue
        print(f"\n  {c}:")
        for d in decades:
            recs = [r for r in recs_c if r["decade"] == d]
            if not recs: continue
            authors = len([r for r in recs if r["role"] == "Author"])
            editors = len([r for r in recs if r["role"] == "Editor"])
            translators = len([r for r in recs if r["role"] == "Translator"])
            jp = len([r for r in recs if r["language"] == "Japanese (Original)"])
            tr = len([r for r in recs if r["language"] == "Translation"])
            print(f"    {d}: {len(recs)} | A={authors} Ed={editors} Tr={translators} | JP={jp} Trans={tr}")

if __name__ == "__main__":
    main()
