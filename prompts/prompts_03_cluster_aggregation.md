# 📊 Prompt 03: Cluster-Level Aggregation

> **Phase:** 3 of 7
> **Goal:** Create the `cluster_sanitation_coverage` variable — THE CORE TRANSFORMATION
> **Prerequisites:** Prompt 02 completed (improved_sanitation created)

---

## 🎯 Objective

This is the **most important step** in the analysis. We transform individual household data into a **community-level exposure variable**. 

Create a script that:
1. Groups households by cluster (`hv001`)
2. Calculates the percentage of households with improved sanitation per cluster
3. Creates additional cluster-level variables (wealth, urban/rural mix)
4. Validates the aggregation

---

## 📐 Business Logic

```
Individual Household Data          →    Community Exposure Variable
─────────────────────────────────        ─────────────────────────────
Cluster 10, HH 1: improved = 1           Cluster 10: coverage = 0.65
Cluster 10, HH 2: improved = 1           (65% of HHs have improved sanitation)
Cluster 10, HH 3: improved = 0           
Cluster 10, HH 4: improved = 1           This becomes the "neighborhood effect"
Cluster 10, HH 5: improved = 0           that we'll link to each child
... 
```

---

## ✅ Expected Output

A `cluster_sanitation` DataFrame with:
- `cluster_id` — unique cluster identifier
- `sanitation_coverage` — proportion (0-1) of HHs with improved sanitation
- `n_households` — count of households in cluster
- `pct_urban` — proportion of urban households
- `mean_wealth` — mean wealth index score

---

## 💻 Code Template

```python
"""
Zimbabwe DHS 2015 Analysis
Script 03: Cluster-Level Aggregation

Author: Oussama Boufarra
Date: 2025-11-26

THIS IS THE CORE BUSINESS LOGIC:
Transform household-level sanitation → community-level exposure
"""

import pandas as pd
from pathlib import Path

# =============================================================================
# CONFIGURATION
# =============================================================================
BASE_DIR = Path. home() / "Documents/projects/zimbabwe/ZW_2015_DHS_11262025_1252_235749"
HR_FILE = BASE_DIR / "ZWHR72DT" / "ZWHR72DT.DTA"
IMPROVED_SANITATION_CODES = [11, 12, 13, 21, 22]

# =============================================================================
# LOAD AND PREPARE HOUSEHOLD DATA
# =============================================================================
print("Loading Household Recode...")
hr = pd. read_stata(HR_FILE, convert_categoricals=False)

# Create improved sanitation indicator (from Prompt 02)
hr['improved_sanitation'] = (
    hr['hv205']. isin(IMPROVED_SANITATION_CODES) & 
    (hr['hv225'] == 0)
). astype(int)

print(f"Loaded {len(hr):,} households")
print(f"Unique clusters: {hr['hv001'].nunique()}")

# =============================================================================
# AGGREGATE TO CLUSTER LEVEL
# =============================================================================
print("\nAggregating to cluster level...")

cluster_sanitation = hr.groupby('hv001'). agg(
    # TODO: Calculate sanitation coverage (mean of improved_sanitation)
    # TODO: Count number of households
    # TODO: Calculate urban percentage (hv025 == 1)
    # TODO: Calculate mean wealth index (hv271)
).reset_index()

# Rename columns for clarity
cluster_sanitation. columns = [
    'cluster_id', 
    'sanitation_coverage', 
    'n_households', 
    'pct_urban', 
    'mean_wealth'
]

# =============================================================================
# VALIDATE AGGREGATION
# =============================================================================
print("\n--- Cluster-Level Summary Statistics ---")
print(cluster_sanitation.describe())

print("\n--- Distribution of Sanitation Coverage ---")
# TODO: Show histogram or percentile distribution

print("\n--- Clusters with Extreme Values ---")
# TODO: Show clusters with lowest/highest coverage

# =============================================================================
# SAVE OUTPUT
# =============================================================================
output_path = BASE_DIR / "processed" / "cluster_sanitation.csv"
output_path.parent. mkdir(exist_ok=True)
cluster_sanitation.to_csv(output_path, index=False)
print(f"\nSaved to: {output_path}")
```

---

## 🔍 Quality Checks

1.  **No empty clusters**: Every cluster should have at least 1 household
2. **Coverage range**: Values should be between 0 and 1
3. **Reasonable distribution**: Check for outliers (0% or 100% coverage clusters)
4. **Cluster count matches**: Should match the number of unique clusters in HR

---

## ➡️ Next Step

After completing this phase, proceed to:
**Prompt 04: Child Data Preparation**