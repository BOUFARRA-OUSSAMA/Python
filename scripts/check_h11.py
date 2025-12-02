import pandas as pd
from pathlib import Path

PROJECT_DIR = Path.home() / "Documents/projects/zimbabwe"
RAW_DATA_DIR = PROJECT_DIR / "data/raw/ZW_2015_DHS_11262025_1252_235749"
KR_FILE = RAW_DATA_DIR / "ZWKR72DT/ZWKR72FL.DTA"

# Read with convert_categoricals=True (default) to see labels
kr = pd.read_stata(KR_FILE)
print(kr['h11'].value_counts(dropna=False))
