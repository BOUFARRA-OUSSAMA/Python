import pandas as pd
from pathlib import Path

PROJECT_DIR = Path.home() / "Documents/projects/zimbabwe"
RAW_DATA_DIR = PROJECT_DIR / "data/raw/ZW_2015_DHS_11262025_1252_235749"
KR_FILE = RAW_DATA_DIR / "ZWKR72DT/ZWKR72FL.DTA"

reader = pd.read_stata(KR_FILE, iterator=True, convert_categoricals=False)
var_labels = reader.variable_labels()
print("Variable label for h11:")
print(var_labels.get('h11'))
