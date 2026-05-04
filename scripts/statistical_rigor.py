import json
import os
from scipy.stats import chi2_contingency
import numpy as np
import sys

if sys.platform == 'win32':
    sys.stdout.reconfigure(encoding='utf-8')

def calculate_statistical_rigor():
    baseline = {
        "Germany": 33336,
        "France": 4717,
        "Finland": 1355
    }
    
    tsubouchi_obs = {
        "Germany": 117,
        "France": 0,
        "Finland": 0
    }
    
    # Tabla: [[Tsubouchi_DE, Tsubouchi_FR, Tsubouchi_FI], [Rest_DE, Rest_FR, Rest_FI]]
    obs = np.array([
        [tsubouchi_obs["Germany"], tsubouchi_obs["France"], tsubouchi_obs["Finland"]],
        [baseline["Germany"] - tsubouchi_obs["Germany"], 
         baseline["France"] - tsubouchi_obs["France"], 
         baseline["Finland"] - tsubouchi_obs["Finland"]]
    ])

    chi2, p, dof, ex = chi2_contingency(obs)

    print(f"TABLA DE CONTINGENCIA (OBSERVADA):")
    print(f"Tsubouchi: {tsubouchi_obs}")
    print(f"Baseline: {baseline}")
    print(f"\nRESULTADOS CHI-CUADRADO (Chi2):")
    print(f"  Estadístico Chi2: {chi2:.4f}")
    print(f"  Valor p: {p:.4g}")
    print(f"  Grados de libertad: {dof}")
    
    if p < 0.05:
        print("\nCONCLUSIÓN: Se rechaza la hipótesis nula. La distribución de Tsubouchi es SIGNIFICATIVAMENTE diferente (P < 0.05).")
    else:
        print("\nCONCLUSIÓN: No se puede rechazar la hipótesis nula.")

if __name__ == "__main__":
    calculate_statistical_rigor()
