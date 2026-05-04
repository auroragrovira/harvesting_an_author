import json
import os
import sys

if sys.platform == 'win32':
    sys.stdout.reconfigure(encoding='utf-8')

def calculate_rigor_metrics():
    # --- 1. Índice HHI (Concentración Geográfica) ---
    # Datos obtenidos en el reporte de difusión:
    # Alemania: 96.7%, Finlandia: 3.2%, Francia: 0.1%
    shares = [96.7, 3.2, 0.1]
    hhi = sum(s**2 for s in shares)
    
    # --- 2. Ratio de Mejora del Recall (Deep Harvesting) ---
    # Archivos: master_harvest.jsonl (inicial) vs total_results_deep.jsonl (final)
    def count_uniques(filename):
        path = f"data/raw/{filename}"
        if not os.path.exists(path):
            path = f"data/processed/{filename}"
        if not os.path.exists(path): return 0
        
        unique_titles = set()
        with open(path, 'r', encoding='utf-8') as f:
            for line in f:
                data = json.loads(line)
                title = data.get("title", "").lower().strip()
                year = data.get("year")
                if title:
                    unique_titles.add(f"{title}_{year}")
        return len(unique_titles)

    initial_uniques = count_uniques("master_harvest.jsonl")
    final_uniques = count_uniques("total_results_deep.jsonl")
    
    # El final único debe incluir también los globales si queremos ser precisos
    global_uniques = count_uniques("global_deep_harvest.jsonl")
    # Para simplificar el cálculo del ratio de mejora metodológica:
    recall_improvement = final_uniques / initial_uniques if initial_uniques > 0 else 0

    print("=== MÉTRICAS DE RIGOR METODOLÓGICO ===")
    print(f"\n1. Índice de Concentración (HHI): {hhi:.2f}")
    print("   Interpretación: Un valor > 2500 indica alta concentración.")
    print(f"   Resultado: Concentración extrema en el eje germánico.")
    
    print(f"\n2. Ratio de Mejora del Recall: {recall_improvement:.2f}x")
    print(f"   - Obras únicas encontradas (Tradicional): {initial_uniques}")
    print(f"   - Obras únicas encontradas (Deep Harvest): {final_uniques}")
    print(f"   Interpretación: El método propuesto aumenta la recuperación de datos en un {((recall_improvement-1)*100):.1f}%.")

if __name__ == "__main__":
    calculate_rigor_metrics()
