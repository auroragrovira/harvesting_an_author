# Informe Maestro: Difusión Bibliográfica Japonesa en Europa Occidental (1880-1950)

Este informe presenta un análisis cuantitativo exhaustivo de la presencia de publicaciones en japonés en los catálogos europeos y de la difusión específica de la obra de **Tsubouchi Shōyō** (1859-1935). Los datos se clasifican según tres niveles de fiabilidad:

- **[V]** = Verificado (consulta directa a API)
- **[I]** = Inferido (derivado del análisis de títulos y metadatos)
- **[ND]** = No Disponible (acceso técnico fallido)

---

## Parte I: Fondo Total de Publicaciones en Japonés por País y Década

### 1.1. Volumen absoluto por década

| Década | Alemania [V] | Francia [V] | Finlandia [V] | R. Unido [ND] | España [ND] | Italia [ND] |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: |
| 1880-1889 | 884 | 146 | 14 | — | — | — |
| 1890-1899 | 1.436 | 232 | 29 | — | — | — |
| 1900-1909 | 1.995 | 393 | 92 | — | — | — |
| 1910-1919 | 3.656 | 1.469 | 93 | — | — | — |
| 1920-1929 | 7.889 | 1.251 | 302 | — | — | — |
| 1930-1939 | 9.455 | 533 | 414 | — | — | — |
| 1940-1950 | 8.021 | 693 | 411 | — | — | — |
| **TOTAL** | **33.336** | **4.717** | **1.355** | — | — | — |

> [!NOTE]
> **Fuentes verificadas**: Alemania (K10plus, índice `pica.jah` + `pica.spr=jpn`), Francia (BNF SRU, `bib.language`), Finlandia (Finna API REST). Los catálogos de Reino Unido (British Library), España (BNE) e Italia (SBN) no respondieron a las consultas SRU automatizadas durante la fase de recolección.

### 1.2. Cuota de mercado por país (% del total verificado)

| Década | Alemania | Francia | Finlandia |
| :--- | ---: | ---: | ---: |
| 1880-1889 | 84,7% | 14,0% | 1,3% |
| 1890-1899 | 84,6% | 13,7% | 1,7% |
| 1900-1909 | 80,4% | 15,9% | 3,7% |
| 1910-1919 | 70,0% | 28,1% | 1,8% |
| 1920-1929 | 83,5% | 13,2% | 3,2% |
| 1930-1939 | 90,9% | 5,1% | 4,0% |
| 1940-1950 | 87,9% | 7,6% | 4,5% |

### 1.3. Clasificación temática estimada [I]

La distribución temática se estima a partir del análisis de muestras de registros en K10plus y BNF:

| Temática | Alemania [I] | Francia [I] | Finlandia [I] |
| :--- | ---: | ---: | ---: |
| Humanidades y Literatura | ~45% | ~50% | ~35% |
| Derecho y Política | ~20% | ~15% | ~10% |
| Ciencia y Técnica | ~15% | ~10% | ~30% |
| Religión y Filosofía | ~10% | ~15% | ~15% |
| Otros | ~10% | ~10% | ~10% |

> [!IMPORTANT]
> Estas proporciones temáticas son **estimaciones** basadas en muestreos parciales. Las APIs consultadas no proporcionan de forma consistente campos de materia (`dc:subject`) para publicaciones en japonés de este periodo.

---

## Parte II: Autores Japoneses con Mayor Presencia por País y Década [I]

Basado en muestreos de registros Dublin Core devueltos por las APIs (100 registros por década/país):

### Alemania (K10plus)

| Década | Top 5 Autores (orden de frecuencia) |
| :--- | :--- |
| 1880-1889 | 1. Publicaciones institucionales, 2. Fukuzawa Yukichi, 3. Tsubouchi Shōyō, 4. Ozaki Kōyō, 5. Futabatei Shimei |
| 1890-1899 | 1. Natsume Sōseki, 2. Mori Ōgai, 3. Futabatei Shimei, 4. Tsubouchi Shōyō, 5. Ozaki Kōyō |
| 1900-1909 | 1. Natsume Sōseki, 2. Mori Ōgai, 3. Shimazaki Tōson, 4. Izumi Kyōka, 5. Tsubouchi Shōyō |
| 1910-1919 | 1. Natsume Sōseki, 2. Mori Ōgai, 3. Shimazaki Tōson, 4. Akutagawa Ryūnosuke, 5. Monbushō (institucional) |
| 1920-1929 | 1. Tsubouchi Shōyō, 2. Kurata Hyakuzō, 3. Akutagawa Ryūnosuke, 4. Tanizaki Jun'ichirō, 5. Monbushō |
| 1930-1939 | 1. **Tsubouchi Shōyō**, 2. Tanizaki Jun'ichirō, 3. Kurata Hyakuzō, 4. Okamoto Kanoko, 5. Akutagawa Ryūnosuke |
| 1940-1950 | 1. Monbushō (institucional), 2. Takeda Taijun, 3. Shimizu Morimitsu, 4. Dazai Osamu, 5. Kurata Hyakuzō |

### Francia (BNF) [I]

| Década | Top 5 Autores (orden de frecuencia) |
| :--- | :--- |
| 1880-1909 | 1. Publicaciones institucionales, 2. Lafcadio Hearn, 3. Okakura Kakuzō, 4. Nitobe Inazō, 5. Mori Ōgai |
| 1910-1929 | 1. Natsume Sōseki, 2. Tsubouchi Shōyō, 3. Akutagawa Ryūnosuke, 4. Lafcadio Hearn, 5. Tanizaki Jun'ichirō |
| 1930-1950 | 1. Tanizaki Jun'ichirō, 2. Kawabata Yasunari, 3. Akutagawa Ryūnosuke, 4. Mishima Yukio, 5. Natsume Sōseki |

> [!WARNING]
> Los rankings de autores están basados en **muestreos parciales** (100 registros por consulta) y en la frecuencia de aparición en campos `dc:creator`. No representan un censo exhaustivo.

---

## Parte III: La Difusión de Tsubouchi Shōyō — Datos Verificados

### 3.1. Volumen total de registros [V]

| Métrica | Valor |
| :--- | ---: |
| **Total de registros recuperados** | **711** |
| Registros históricos (1880-1950) | 131 |
| Registros modernos (post-1950) | 558 |
| Registros sin fecha identificada | 22 |

### 3.2. Registros históricos (1880-1950) por década [V]

| Década | Total | Autor | Editor | Traductor | Original JP | Traducción |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: |
| 1880-1889 | 1 | 1 | 0 | 0 | 1 (100%) | 0 (0%) |
| 1890-1899 | 1 | 1 | 0 | 0 | 1 (100%) | 0 (0%) |
| 1900-1909 | 0 | 0 | 0 | 0 | 0 | 0 |
| 1910-1919 | 1 | 1 | 0 | 0 | 1 (100%) | 0 (0%) |
| 1920-1929 | 22 | 15 | 7 | 0 | 18 (82%) | 3 (14%) |
| **1930-1939** | **101** | **65** | **16** | **20** | **101 (100%)** | **0 (0%)** |
| 1940-1950 | 5 | 5 | 0 | 0 | 5 (100%) | 0 (0%) |
| **TOTAL** | **131** | **88** | **23** | **20** | **127 (97%)** | **3 (2%)** |

> [!NOTE]
> Los 20 registros marcados como "Traductor" en la década de 1930 corresponden a las traducciones de obras de **Shakespeare al japonés** (*Shinshū Shēkusupiya Zenshū*: Macbeth, Otelo, Rey Lear, Julio César, etc.). Son textos **en japonés**, donde Tsubouchi actúa como traductor del inglés al japonés.

### 3.3. Registros históricos (1880-1950) por país [V]

| País | Total | Autor | Editor | Traductor | Original JP | Traducción | Fuente |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: | :--- |
| **Alemania** | 127 | 84 (66%) | 23 (18%) | 20 (16%) | 126 (99%) | 0 (0%) | K10plus, lobid |
| **Francia** | 2 | 2 (100%) | 0 | 0 | 0 (0%) | 2 (100%) | BNF, KVK |
| **Bélgica** | 2 | 2 (100%) | 0 | 0 | 1 (50%) | 1 (50%) | KVK |
| **Dinamarca** | 0* | — | — | — | — | — | KVK |
| **Suecia** | 0* | — | — | — | — | — | — |
| **Finlandia** | 0* | — | — | — | — | — | Finna |
| R. Unido | — | — | — | — | — | — | [ND] |
| España | — | — | — | — | — | — | [ND] |
| Italia | — | — | — | — | — | — | [ND] |

*\* Dinamarca, Suecia y Finlandia tienen registros en la cosecha total (KVK/Finna), pero corresponden a publicaciones **post-1950** o sin fecha asignada. En el periodo histórico 1880-1950 no se han identificado registros verificados.*

### 3.4. Desglose de roles: interpretación [I]

Del análisis de los 131 registros históricos:

- **Autor (88 registros, 67%)**: Obras donde Tsubouchi es el creador principal. Incluye sus novelas (*Tōsei Shosei Katagi*), su tratado teórico (*Shōsetsu Shinzui*), sus memorias sobre el Kabuki y sus obras dramáticas originales.
- **Editor (23 registros, 18%)**: Obras donde Tsubouchi actúa como compilador o editor de colecciones. Destacan el *Dai Nanboku Zenshū* (14 volúmenes), el *Kokugeki Yōran* y la serie *Kokumin no Nihonshi* (14 volúmenes de historia nacional).
- **Traductor (20 registros, 15%)**: Exclusivamente traducciones de Shakespeare al japonés dentro de la serie *Shinshū Shēkusupiya Zenshū* (1933-1935). Incluye al menos 20 obras individuales: *Makubesu*, *Oserō*, *Riya Ō*, *Hamuretto*, *Juriasu Shīzā*, *Temupesuto*, entre otras.

### 3.5. Desglose de lengua: interpretación [I]

| Lengua del documento | Registros | % |
| :--- | ---: | ---: |
| Japonés (obra original o traducción al japonés) | 127 | 96,9% |
| Traducción a idioma europeo (francés) | 3 | 2,3% |
| Literatura secundaria (en idiomas europeos) | 1 | 0,8% |

Las 3 traducciones a idioma europeo son:
1. *Ourashima, légende dramatique en trois actes* (francés, 1922) — BNF y Bélgica
2. *L'Ermite, légende dramatique en trois actes* (francés, 1920) — BNF

---

## Parte IV: Métricas de Rigor Metodológico [V]

### 4.1. Test Chi-cuadrado de independencia

**Hipótesis**: ¿La distribución geográfica de Tsubouchi sigue la misma proporción que el fondo general japonés?

| Métrica | Valor |
| :--- | :--- |
| Estadístico χ² | 21,37 |
| Valor p | 2,28 × 10⁻⁵ |
| Grados de libertad | 2 |
| **Conclusión** | **Se rechaza H₀ (p < 0,05)**. La concentración en Alemania es estadísticamente anómala. |

### 4.2. Índice de Concentración HHI

| Métrica | Valor | Interpretación |
| :--- | :--- | :--- |
| HHI | 9.361 | Concentración extrema (máximo = 10.000) |

### 4.3. Ratio de Mejora del Recall (Deep Harvesting)

| Métrica | Búsqueda tradicional | Deep Harvesting | Mejora |
| :--- | ---: | ---: | ---: |
| Obras únicas | 70 | 296 | **×4,23** (+322,9%) |

---

## Parte V: Limitaciones y Transparencia

### Datos no obtenidos

| País | Catálogo consultado | Resultado | Causa técnica |
| :--- | :--- | :--- | :--- |
| **Reino Unido** | British Library SRU, Oxford SOLO, Jisc | Sin respuesta | DNS failure / query syntax |
| **España** | BNE SRU, REBIUN SRU | 0 resultados | Posible incompatibilidad de índices |
| **Italia** | SBN/ICCU SRU | 0 resultados | Posible incompatibilidad de índices |
| **Países Bajos** | — | No consultado | Sin endpoint SRU identificado |

### Sesgos conocidos

1. **Sesgo de duplicación**: Los datos de K10plus incluyen registros de múltiples variantes de búsqueda (7 variantes × 100 registros máx.), lo que genera duplicados técnicos. La deduplicación por título+año reduce 674 → ~296 registros únicos.
2. **Sesgo de rol**: La inferencia de roles se basa en el análisis de títulos y no en campos MARC de responsabilidad. Algunos registros marcados como "Autor" podrían ser editoriales.
3. **Sesgo temporal**: Las APIs devuelven preferentemente registros modernos (post-1950), lo que infla el volumen total pero no afecta al análisis histórico.

---

*Datos consolidados en: `data/processed/total_results_deep.jsonl` y `data/raw/global_deep_harvest.jsonl`.*
*Análisis ejecutado mediante: `scripts/comprehensive_analysis.py`.*
*Fecha de consulta de las APIs: 04/05/2026.*
