# 👶 Prompt 04: Child Data Preparation

> **Phase:** 4 of 7
> **Goal:** Prepare the Children's Recode (KR) file with diarrhea outcome
> **Prerequisites:** Prompt 03 completed (cluster aggregation done)

---

## 🎯 Objective

Create a script that:
1.  Loads the Children's Recode (KR) file
2.  Creates binary `diarrhea` outcome variable
3. Normalizes sample weights
4.  Selects relevant variables for analysis
5. Filters to valid observations

---

## 📐 Variable Coding

```python
# h11: Had diarrhea recently
#   1 = Yes, had diarrhea → diarrhea_binary = 1
#   2 = No                → diarrhea_binary = 0
#   8 = Don't know        → EXCLUDE from analysis

# v005: Sample weight
#   Divide by 1,000,000 for proper weighting
```

---

## ✅ Expected Output

A cleaned `children` DataFrame with:
- `cluster_id` — for merging (from `v001`)
- `hh_id` — household ID (from `v002`)
- `weight` — normalized weight (`v005 / 1_000_000`)
- `diarrhea_binary` — outcome (0/1)
- `child_age` — age in months or years
- `wealth_quintile` — household wealth quintile (`v190`)

---

## 💻 Code Template

```python
"""
Zimbabwe DHS 2015 Analysis
Script 04: Child Data Preparation

Author: Oussama Boufarra
Date: 2025-11-26

Prepare children's recode file with diarrhea outcome variable. 
"""

import pandas as pd
from pathlib import Path

# =============================================================================
# CONFIGURATION
# =============================================================================
BASE_DIR = Path.home() / "Documents/projects/zimbabwe/ZW_2015_DHS_11262025_1252_235749"
KR_FILE = BASE_DIR / "ZWKR72DT" / "ZWKR72DT.DTA"

# =============================================================================
# LOAD DATA
# =============================================================================
print("Loading Children's Recode...")
kr = pd. read_stata(KR_FILE, convert_categoricals=False)
print(f"Loaded {len(kr):,} children")

# =============================================================================
# INSPECT KEY VARIABLES
# =============================================================================
print("\n--- Diarrhea Variable (h11) ---")
print(kr['h11'].value_counts(dropna=False))

# =============================================================================
# CREATE OUTCOME VARIABLE
# =============================================================================
# TODO: Create diarrhea_binary (1 = Yes, 0 = No)
# TODO: Filter out don't know (8) and missing values

# =============================================================================
# NORMALIZE WEIGHTS
# =============================================================================
# TODO: Create weight_normalized = v005 / 1_000_000

# =============================================================================
# SELECT AND RENAME COLUMNS
# =============================================================================
# TODO: Select relevant columns
# TODO: Rename for clarity

# =============================================================================
# SUMMARY STATISTICS
# =============================================================================
print("\n--- Diarrhea Prevalence (Unweighted) ---")
# TODO: Calculate unweighted prevalence

print("\n--- Diarrhea Prevalence (Weighted) ---")
# TODO: Calculate weighted prevalence

# =============================================================================
# SAVE OUTPUT
# =============================================================================
# TODO: Save to processed folder
```

---

## ⚠️ Important Notes

1. **Missing data**: Children with `h11 == 8` (don't know) should be excluded
2.  **Age filter**: Consider if you want only living children or specific age range
3. **Weight validation**: Sum of weights should approximate total child population

---

## ➡️ Next Step

After completing this phase, proceed to:
**Prompt 05: Data Merging**