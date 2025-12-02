# 🏠 Prompt 02: Household Sanitation Processing

> **Phase:** 2 of 7
> **Goal:** Create the `improved_sanitation` binary indicator at household level
> **Prerequisites:** Prompt 01 completed (data loaded)

---

## 🎯 Objective

Create a script that:
1.  Loads the Household Recode (HR) file
2. Creates a binary `improved_sanitation` indicator following WHO/JMP definitions
3. Validates the recoding logic
4. Saves intermediate output for quality check

---

## 📐 Business Logic: Improved Sanitation Definition

According to **WHO/JMP (Joint Monitoring Programme)** standards, a sanitation facility is "improved" if:

1. **Facility type** is one of:
   - `11` = Flush to piped sewer
   - `12` = Flush to septic tank
   - `13` = Flush to pit latrine
   - `21` = Ventilated improved pit latrine (VIP)
   - `22` = Pit latrine with slab

2. **AND** the facility is **not shared** with other households (`hv225 == 0`)

```python
IMPROVED_CODES = [11, 12, 13, 21, 22]

# Logic:
improved_sanitation = (hv205 in IMPROVED_CODES) AND (hv225 == 0)
```

---

## ✅ Expected Output

1. Print cross-tabulation of `hv205` × `hv225` with counts
2. Print percentage of households with improved sanitation
3. Show breakdown by urban/rural (`hv025`)
4. Create and display new `improved_sanitation` column (0/1)

---

## 💻 Code Template

```python
"""
Zimbabwe DHS 2015 Analysis
Script 02: Household Sanitation Processing

Author: Oussama Boufarra
Date: 2025-11-26

This script creates the improved_sanitation binary indicator
following WHO/JMP definitions. 
"""

import pandas as pd
from pathlib import Path

# =============================================================================
# CONFIGURATION
# =============================================================================
BASE_DIR = Path. home() / "Documents/projects/zimbabwe/ZW_2015_DHS_11262025_1252_235749"
HR_FILE = BASE_DIR / "ZWHR72DT" / "ZWHR72DT.DTA"

# WHO/JMP improved sanitation facility codes
IMPROVED_SANITATION_CODES = [11, 12, 13, 21, 22]

# =============================================================================
# LOAD DATA
# =============================================================================
print("Loading Household Recode...")
hr = pd.read_stata(HR_FILE, convert_categoricals=False)
print(f"Loaded {len(hr):,} households")

# =============================================================================
# INSPECT RAW VARIABLES
# =============================================================================
print("\n--- Toilet Facility Type (hv205) ---")
# TODO: Show value counts

print("\n--- Shared Toilet (hv225) ---")
# TODO: Show value counts

print("\n--- Cross-tabulation ---")
# TODO: Create crosstab of hv205 × hv225

# =============================================================================
# CREATE IMPROVED SANITATION INDICATOR
# =============================================================================
# TODO: Implement the logic
# hr['improved_sanitation'] = ... 

# =============================================================================
# VALIDATE
# =============================================================================
print("\n--- Improved Sanitation Summary ---")
# TODO: Show overall percentage
# TODO: Show breakdown by urban/rural (hv025)

# =============================================================================
# SAVE INTERMEDIATE OUTPUT (optional)
# =============================================================================
# hr[['hv001', 'hv002', 'hv205', 'hv225', 'hv025', 'improved_sanitation']].to_csv(
#     BASE_DIR / "intermediate" / "household_sanitation. csv", index=False
# )
```

---

## ⚠️ Edge Cases to Handle

1.  **Missing values**: Check if `hv205` or `hv225` have NaN/missing codes (e.g., 99)
2. **Other codes**: Code `96` = "Other" — decide how to classify (typically unimproved)
3. **Open defecation**: Code `31` = No facility — definitely unimproved

---

## ➡️ Next Step

After completing this phase, proceed to:
**Prompt 03: Cluster-Level Aggregation** (THE CORE BUSINESS LOGIC)