# Harvesting an Author: Tsubouchi Shōyō in Europe (1880-1950)

Este proyecto tiene como objetivo cuantificar y analizar la difusión histórica de la obra de **Tsubouchi Shōyō** (1859-1935) en los catálogos de las bibliotecas europeas durante el periodo 1880-1950.

El proyecto se inserta en la misma tesis doctoral que [harvesting_translations](https://github.com/auroragrovira/harvesting_translations), centrada en el análisis bibliométrico de la literatura japonesa y su transferencia cultural a Occidente.

## Metodología

La metodología empleada se sitúa en el marco de las **Humanidades Digitales** y se basa en un enfoque de minería de datos bibliográficos a gran escala:

1.  **Cosecha Multifuente (Multi-source Harvesting)**: Uso de protocolos **SRU (Search/Retrieve via URL)**, APIs REST y agregadores masivos como **KVK (Karlsruher Virtueller Katalog)** para extraer metadatos de bibliotecas nacionales y universitarias en Alemania, Francia, Finlandia, España, Reino Unido y Suiza.
2.  **Identificación de Líneas de Base (Baselines)**: Para contextualizar los datos del autor, se ha realizado una extracción paralela del fondo total de obras en japonés por década en los principales catálogos europeos. Esto permite determinar la relevancia relativa de la obra analizada respecto al flujo global de libros japoneses.
3.  **Minería de Datos Profunda (Deep Harvesting)**: Evolución de búsquedas simples por "Autor" a búsquedas en "Cualquier Campo" (`pica.all`), permitiendo identificar el rol de Tsubouchi no solo como creador, sino como **editor, compilador y traductor** del canon literario.
4.  **Tratamiento de Variantes y Transliteración**: Implementación de scripts para manejar variantes de nombre (transliteraciones Hepburn, caracteres originales 坪内逍遥 y variantes de nombre de pila como Yuzo) para evitar sesgos de catalogación.
5.  **Análisis Cuantitativo y Geo-cronológico**: Agregación de datos por décadas y países para mapear la transferencia cultural como un fenómeno espacial y temporal.
6.  **Validación Estadística**: Aplicación de métricas de rigor (Chi-cuadrado, HHI, Ratio de Recall) para respaldar las conclusiones con evidencia cuantitativa.

## Métricas de Rigor Metodológico

| Métrica | Valor | Significado |
| :--- | :--- | :--- |
| **Chi-cuadrado (χ²)** | 21,37 (p = 2,28×10⁻⁵) | La concentración en Alemania es estadísticamente significativa |
| **Índice HHI** | 9.361 / 10.000 | Concentración geográfica extrema |
| **Ratio de Recall** | ×4,23 (+322,9%) | El Deep Harvesting cuadruplica la recuperación de datos |

## Estructura del Proyecto

```
harvesting_an_author/
├── harvesters/              # Scripts de recolección por catálogo
│   ├── master_harvester.py  # Orquestador principal
│   ├── deep_author_harvester.py  # Cosecha profunda (todos los campos)
│   ├── global_deep_harvester.py  # Cosecha europea ampliada
│   ├── k10plus.py           # Módulo K10plus (Alemania)
│   ├── national_aggregators.py   # BNF, Finna, etc.
│   └── ...
├── scripts/                 # Herramientas de análisis
│   ├── comprehensive_analysis.py  # Análisis exhaustivo con inferencia de roles
│   ├── statistical_rigor.py       # Test Chi-cuadrado
│   ├── rigor_metrics.py           # HHI y Recall
│   ├── final_baseline_collection.py  # Extracción de líneas de base
│   └── ...
├── data/
│   ├── raw/                 # Resultados directos de las APIs
│   └── processed/           # Datos unificados y deduplicados
├── reports/
│   ├── comprehensive_report.md    # Informe maestro (datos verificados)
│   ├── diffusion_report.md        # Análisis de difusión de Tsubouchi
│   └── japanese_baseline_report.md  # Fondo japonés global en Europa
└── README.md
```

## Hallazgos Principales

*   **Hegemonía Germánica**: Más del 96% de la obra de Tsubouchi en Europa se concentra en el eje de universidades alemanas (K10plus).
*   **El Autor como Arquitecto**: El 33% de sus registros históricos corresponden a roles de **editor** (colecciones de Kabuki) y **traductor** (Shakespeare al japonés), no de autor creativo.
*   **Pico Histórico**: La década de 1930 concentra **101 de los 131 registros históricos** (77%), coincidiendo con la publicación de las *Obras Completas de Shakespeare* traducidas por Tsubouchi.
*   **Ausencia en el Sur de Europa**: No se han identificado registros de Tsubouchi en los catálogos de España (BNE) ni Italia (SBN) para el periodo 1880-1950.

## Requisitos

```
pip install requests beautifulsoup4 lxml scipy numpy
```

---
*Este proyecto forma parte de una investigación doctoral sobre la difusión de la literatura japonesa en Europa.*
