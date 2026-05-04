import os

# Variantes del autor para la búsqueda
AUTHOR_VARIANTS = [
    "Tsubouchi Shoyo",
    "Tsubouchi Shôyô",
    "Tsubouchi Shōyō",
    "Tsubouchi Shouyou",
    "Shoyo Tsubouchi",
    "Shōyō Tsubouchi",
    "坪内逍遥",
    "坪内 逍遥",
    "坪内雄蔵",
    "坪内 雄蔵",
    "Tsubouchi Yuzo",
    "Tsubouchi Yūzō"
]

# Rango de años de publicación
START_YEAR = 1880
END_YEAR = 1950

# Configuración de directorios
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DATA_DIR = os.path.join(BASE_DIR, "data")
RAW_DATA_DIR = os.path.join(DATA_DIR, "raw")
PROCESSED_DATA_DIR = os.path.join(DATA_DIR, "processed")

# Crear directorios si no existen
for directory in [DATA_DIR, RAW_DATA_DIR, PROCESSED_DATA_DIR, os.path.join(BASE_DIR, "harvesters"), os.path.join(BASE_DIR, "analysis")]:
    os.makedirs(directory, exist_ok=True)
