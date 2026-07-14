from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent

DATA_DIR = BASE_DIR / "data"
OUTPUT_DIR = BASE_DIR / "output"
DOWNLOAD_DIR = OUTPUT_DIR / "downloads"
LOG_DIR = BASE_DIR / "logs"

DOWNLOAD_DIR.mkdir(parents=True, exist_ok=True)
LOG_DIR.mkdir(parents=True, exist_ok=True)

SMARTTENDER_URL = "https://smarttender.biz/publichni-zakupivli-prozorro/"

HEADLESS = False

KEYWORDS = [
    "Autodesk",
    "Revit",
    "AutoCAD",
    "Civil 3D",
    "Navisworks",
    "Inventor",
    "Vault",
    "InfraWorks",
    "Advance Steel",
    "BIM",
]