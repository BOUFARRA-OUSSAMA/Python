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
PROJECT_DIR = Path.home() / "Documents/projects/zimbabwe"
RAW_DATA_DIR = PROJECT_DIR / "data/raw/ZW_2015_DHS_11262025_1252_235749"
PROCESSED_DIR = PROJECT_DIR / "data/processed"
HR_FILE = RAW_DATA_DIR / "ZWHR72DT/ZWHR72FL.DTA"

IMPROVED_SANITATION_CODES = [11, 12, 13, 21, 22]

# =============================================================================
# LOAD AND PREPARE HOUSEHOLD DATA
# =============================================================================
print("Loading Household Recode...")
hr = pd.read_stata(HR_FILE, convert_categoricals=False)

# Create improved sanitation indicator (from Prompt 02)
# Logic: Facility is improved AND not shared (hv225 == 0)
hr['improved_sanitation'] = (
    hr['hv205'].isin(IMPROVED_SANITATION_CODES) & 
    (hr['hv225'] == 0)
).astype(int)

# Create urban indicator (1=Urban, 0=Rural)
# hv025: 1 = Urban, 2 = Rural
hr['is_urban'] = (hr['hv025'] == 1).astype(int)

print(f"Loaded {len(hr):,} households")
print(f"Unique clusters: {hr['hv001'].nunique()}")

# =============================================================================
# AGGREGATE TO CLUSTER LEVEL
# =============================================================================
print("\nAggregating to cluster level...")

# We aggregate by 'hv001' (Cluster number)
cluster_sanitation = hr.groupby('hv001').agg(
    sanitation_coverage=('improved_sanitation', 'mean'),
    n_households=('improved_sanitation', 'count'),
    pct_urban=('is_urban', 'mean'),
    mean_wealth=('hv271', 'mean')
).reset_index()

# Rename columns for clarity (already done via named agg, but let's ensure)
cluster_sanitation.rename(columns={'hv001': 'cluster_id'}, inplace=True)

# =============================================================================
# VALIDATE AGGREGATION
# =============================================================================
print("\n--- Cluster-Level Summary Statistics ---")
print(cluster_sanitation.describe())

print("\n--- Distribution of Sanitation Coverage ---")
# Show histogram-like distribution using value_counts bins or describe
print(cluster_sanitation['sanitation_coverage'].value_counts(bins=10).sort_index())

print("\n--- Clusters with Extreme Values ---")
print("Lowest coverage (head):")
print(cluster_sanitation.sort_values('sanitation_coverage').head())
print("\nHighest coverage (tail):")
print(cluster_sanitation.sort_values('sanitation_coverage').tail())

# =============================================================================
# SAVE OUTPUT
# =============================================================================
output_path = PROCESSED_DIR / "cluster_metrics.csv"
cluster_sanitation.to_csv(output_path, index=False)
print(f"\nSaved to: {output_path}")
