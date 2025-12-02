# 🔗 Prompt 05: Data Merging

> **Phase:** 5 of 7
> **Goal:** Merge all datasets into a single analysis-ready file
> **Prerequisites:** Prompts 01-04 completed

---

## 🎯 Objective

Create a script that performs the complete merge chain:
```
Children (KR)
    ↓ merge on cluster_id
Cluster Sanitation
    ↓ merge on cluster_id
Geographic Data (GPS)
    ↓ merge on cluster_id
Geospatial Covariates
    = Final Analysis Dataset
```

---

## 📐 Merge Keys

| Source File | Key Variable | Notes |
|-------------|--------------|-------|
| Children (KR) | `v001` | Rename to `cluster_id` |
| Cluster Sanitation | `cluster_id` | Already named |
| Geographic (GE) | `DHSCLUST` | Rename to `cluster_id` |
| Covariates (GC) | `DHSCLUST` | Rename to `cluster_id` |

---

## ✅ Expected Output

A complete `analysis_data` DataFrame with:
- All child-level variables (diarrhea, weight, age, wealth)
- Cluster-level sanitation coverage
- GPS coordinates (lat/lon)
- Geospatial covariates (as available)

---

## 💻 Code Template

```python
"""
Zimbabwe DHS 2015 Analysis
Script 05: Data Merging

Author: Oussama Boufarra
Date: 2025-11-26

Merge all datasets into final analysis file.
"""

import pandas as pd
import geopandas as gpd
from pathlib import Path

# =============================================================================
# CONFIGURATION
# =============================================================================
BASE_DIR = Path. home() / "Documents/projects/zimbabwe/ZW_2015_DHS_11262025_1252_235749"

# =============================================================================
# LOAD ALL PROCESSED DATA
# =============================================================================
print("Loading processed datasets...")

# 1. Children data (from Prompt 04)
children = pd.read_csv(BASE_DIR / "processed" / "children_clean.csv")
print(f"  Children: {len(children):,} rows")

# 2. Cluster sanitation (from Prompt 03)
cluster_sanitation = pd.read_csv(BASE_DIR / "processed" / "cluster_sanitation.csv")
print(f"  Clusters: {len(cluster_sanitation):,} rows")

# 3. Geographic data (shapefile)
geo = gpd.read_file(BASE_DIR / "ZWGE72FL")
print(f"  GPS points: {len(geo):,} rows")

# 4.  Geospatial covariates
covariates = pd.read_csv(BASE_DIR / "ZWGC72FL" / "ZWGC72FL.csv")
print(f"  Covariates: {len(covariates):,} rows")

# =============================================================================
# PREPARE GEOGRAPHIC DATA
# =============================================================================
# TODO: Extract needed columns from geo
# TODO: Filter out missing GPS (LATNUM == 0)
# TODO: Rename DHSCLUST to cluster_id

# =============================================================================
# PREPARE COVARIATES
# =============================================================================
# TODO: Rename DHSCLUST to cluster_id
# TODO: Select relevant covariates (inspect available columns first!)

# =============================================================================
# MERGE CHAIN
# =============================================================================
print("\nPerforming merges...")

# Merge 1: Children + Cluster Sanitation
merged = pd.merge(
    children,
    cluster_sanitation,
    on='cluster_id',
    how='left'
)
print(f"  After merge 1: {len(merged):,} rows, {merged['sanitation_coverage'].isna().sum()} missing coverage")

# Merge 2: + Geographic Data
# TODO: Add GPS coordinates

# Merge 3: + Covariates
# TODO: Add environmental variables

# =============================================================================
# VALIDATE FINAL DATASET
# =============================================================================
print("\n--- Final Dataset Summary ---")
print(f"Total rows: {len(merged):,}")
print(f"Columns: {list(merged.columns)}")
print(f"\nMissing values:")
print(merged.isna().sum())

# =============================================================================
# SAVE FINAL OUTPUT
# =============================================================================
output_path = BASE_DIR / "processed" / "analysis_data. csv"
merged.to_csv(output_path, index=False)
print(f"\nSaved to: {output_path}")
```

---

## ⚠️ Merge Validation Checklist

- [ ] Row count after each merge (should not decrease unexpectedly)
- [ ] Check for missing values introduced by merges
- [ ] Verify cluster_id matches across datasets
- [ ] GPS coordinates: filter out zeros before final save

---

## ➡️ Next Step

After completing this phase, proceed to:
**Prompt 06: Analysis & Visualization**