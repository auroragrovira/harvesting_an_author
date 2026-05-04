import requests
import json
import os
import sys

# VIAF ID para Tsubouchi Shoyo (extraído de VIAF/WorldCat)
VIAF_ID = "1082032895"

def fetch_viaf_holdings(viaf_id):
    print(f"Consultando VIAF para ID: {viaf_id}...")
    # La API de VIAF nos da los clusters de autoridades vinculadas
    url = f"https://viaf.org/viaf/{viaf_id}/viaf.json"
    
    headers = {
        'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36',
        'Accept': 'application/json'
    }
    
    try:
        response = requests.get(url, headers=headers, timeout=30)
        if response.status_code != 200:
            print(f"Error: {response.status_code}")
            return None
            
        data = response.json()
        sources = data.get('sources', {}).get('source', [])
        if isinstance(sources, dict):
            sources = [sources]
            
        print("\nFuentes (Bibliotecas Nacionales/Sistemas) vinculados en VIAF:")
        institutions = []
        for src in sources:
            name = src.get('#text', 'Desconocido')
            institutions.append(name)
            print(f" - {name}")
            
        return institutions
    except Exception as e:
        print(f"Error al consultar VIAF: {e}")
        return None

if __name__ == "__main__":
    fetch_viaf_holdings(VIAF_ID)
