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
PROJECT_DIR = Path.home() / "Documents/projects/zimbabwe"
RAW_DATA_DIR = PROJECT_DIR / "data/raw/ZW_2015_DHS_11262025_1252_235749"
PROCESSED_DIR = PROJECT_DIR / "data/processed"

# =============================================================================
# LOAD ALL PROCESSED DATA
# =============================================================================
print("Loading processed datasets...")

# 1. Children data (from Prompt 04)
children = pd.read_csv(PROCESSED_DIR / "children_clean.csv")
print(f"  Children: {len(children):,} rows")

# 2. Cluster sanitation (from Prompt 03)
cluster_sanitation = pd.read_csv(PROCESSED_DIR / "cluster_metrics.csv")
print(f"  Clusters: {len(cluster_sanitation):,} rows")

# 3. Geographic data (shapefile)
geo = gpd.read_file(RAW_DATA_DIR / "ZWGE72FL")
print(f"  GPS points: {len(geo):,} rows")

# 4. Geospatial covariates
covariates = pd.read_csv(RAW_DATA_DIR / "ZWGC72FL/ZWGC72FL.csv")
print(f"  Covariates: {len(covariates):,} rows")

# =============================================================================
# PREPARE GEOGRAPHIC DATA
# =============================================================================
print("\nPreparing geographic data...")
# Filter out missing GPS (LATNUM == 0)
geo_clean = geo[geo['LATNUM'] != 0].copy()
print(f"  Valid GPS points: {len(geo_clean):,} (dropped {len(geo) - len(geo_clean)})")

# Rename DHSCLUST to cluster_id
geo_clean.rename(columns={'DHSCLUST': 'cluster_id'}, inplace=True)

# Select needed columns
geo_cols = ['cluster_id', 'LATNUM', 'LONGNUM', 'URBAN_RURA', 'ALT_GPS']
geo_final = geo_clean[geo_cols].copy()

# =============================================================================
# PREPARE COVARIATES
# =============================================================================
print("\nPreparing covariates...")
# Rename DHSCLUST to cluster_id
covariates.rename(columns={'DHSCLUST': 'cluster_id'}, inplace=True)

# Select relevant covariates
# We'll take precipitation and aridity for 2015 if available
cov_cols = ['cluster_id']
potential_cols = ['Annual_Precipitation_2015', 'Aridity_2015']
for c in potential_cols:
    if c in covariates.columns:
        cov_cols.append(c)

print(f"  Selected covariates: {cov_cols}")
cov_final = covariates[cov_cols].copy()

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
print(f"  After merge 1 (Children + Sanitation): {len(merged):,} rows")
print(f"  Missing sanitation coverage: {merged['sanitation_coverage'].isna().sum()}")

# Merge 2: + Geographic Data
merged = pd.merge(
    merged,
    geo_final,
    on='cluster_id',
    how='left'
)
print(f"  After merge 2 (+ GPS): {len(merged):,} rows")
print(f"  Missing GPS: {merged['LATNUM'].isna().sum()}")

# Merge 3: + Covariates
merged = pd.merge(
    merged,
    cov_final,
    on='cluster_id',
    how='left'
)
print(f"  After merge 3 (+ Covariates): {len(merged):,} rows")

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
output_path = PROCESSED_DIR / "analysis_data.csv"
merged.to_csv(output_path, index=False)
print(f"\nSaved to: {output_path}")
