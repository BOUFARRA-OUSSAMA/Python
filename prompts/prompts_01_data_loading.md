# 📥 Prompt 01: Data Loading & Inspection

> **Phase:** 1 of 7
> **Goal:** Load all Zimbabwe DHS 2015 datasets and understand their structure
> **Prerequisites:** None (starting point)

---

## 🎯 Objective

Create a Python script that:
1. Loads all relevant DHS data files (. dta format)
2.  Displays basic info (shape, columns, dtypes)
3.  Shows sample rows and value distributions for key variables
4.  Validates that merge keys exist and are consistent

---

## 📂 File Paths

```python
from pathlib import Path

# Base directory (adjust if different on your machine)
BASE_DIR = Path. home() / "Documents/projects/zimbabwe/ZW_2015_DHS_11262025_1252_235749"

# Data files
FILES = {
    "children": BASE_DIR / "ZWKR72DT" / "ZWKR72DT. DTA",
    "household": BASE_DIR / "ZWHR72DT" / "ZWHR72DT.DTA",
    "women": BASE_DIR / "ZWIR72DT" / "ZWIR72DT.DTA",
    "geo": BASE_DIR / "ZWGE72FL",  # This is a shapefile folder
    "covariates": BASE_DIR / "ZWGC72FL" / "ZWGC72FL.csv",
}
```

---

## ✅ Expected Output

After running this script, I should see:
1.  Confirmation that each file loaded successfully with row/column counts
2.  List of columns in each dataset (especially merge keys)
3.  Value counts for:
   - `h11` (diarrhea) in children file
   - `hv205` (toilet type) in household file
   - `hv225` (shared toilet) in household file
4. Unique cluster counts to verify merge feasibility
5. GPS coordinate summary (min/max lat/lon, count of zeros)

---

## 🧩 Key Variables to Inspect

### Children's Recode (KR)
- `v001` — cluster number
- `v002` — household number
- `v005` — sample weight
- `h11` — diarrhea in last 2 weeks
- `b8` — child's current age

### Household Recode (HR)
- `hv001` — cluster number
- `hv002` — household number
- `hv205` — toilet facility type
- `hv225` — shared toilet (0=No, 1=Yes)
- `hv271` — wealth index factor score
- `hv025` — urban/rural (1=Urban, 2=Rural)

### Geographic Data (GE)
- `DHSCLUST` — cluster ID (matches v001/hv001)
- `LATNUM` — latitude (displaced)
- `LONGNUM` — longitude (displaced)

### Geospatial Covariates (GC)
- `DHSCLUST` — cluster ID
- Various environmental indicators (aridity, travel time, etc.)

---

## 💻 Code Template

```python
"""
Zimbabwe DHS 2015 Analysis
Script 01: Data Loading & Inspection

Author: Oussama Boufarra
Date: 2025-11-26
"""

import pandas as pd
import geopandas as gpd
from pathlib import Path

# =============================================================================
# CONFIGURATION
# =============================================================================
BASE_DIR = Path.home() / "Documents/projects/zimbabwe/ZW_2015_DHS_11262025_1252_235749"

# =============================================================================
# HELPER FUNCTIONS
# =============================================================================
def load_and_inspect(filepath: Path, name: str, key_vars: list = None):
    """
    Load a Stata .dta file and print inspection summary. 
    
    Args:
        filepath: Path to . dta file
        name: Dataset name for display
        key_vars: List of key variables to show value counts for
    
    Returns:
        DataFrame
    """
    print(f"\n{'='*60}")
    print(f"Loading: {name}")
    print(f"{'='*60}")
    
    # TODO: Implement loading logic
    # TODO: Print shape, columns, dtypes
    # TODO: Show value counts for key_vars if provided
    
    pass

# =============================================================================
# MAIN EXECUTION
# =============================================================================
if __name__ == "__main__":
    # TODO: Load each dataset
    # TODO: Check merge key consistency
    # TODO: Summarize findings
    pass
```

---

## ❓ Questions for AI

If you encounter issues, ask Copilot:
1. "How do I read a Stata . dta file with pandas?"
2.  "How do I load a shapefile with geopandas?"
3. "What does this DHS variable code mean?" (refer to instructions)

---

## ➡️ Next Step

After completing this phase, proceed to:
**Prompt 02: Household Sanitation Processing**