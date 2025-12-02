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
PROJECT_DIR = Path.home() / "Documents/projects/zimbabwe"
RAW_DATA_DIR = PROJECT_DIR / "data/raw/ZW_2015_DHS_11262025_1252_235749"
PROCESSED_DIR = PROJECT_DIR / "data/processed"
KR_FILE = RAW_DATA_DIR / "ZWKR72DT/ZWKR72FL.DTA"

# =============================================================================
# LOAD DATA
# =============================================================================
print("Loading Children's Recode...")
kr = pd.read_stata(KR_FILE, convert_categoricals=False)
print(f"Loaded {len(kr):,} children")

# =============================================================================
# INSPECT KEY VARIABLES
# =============================================================================
print("\n--- Diarrhea Variable (h11) ---")
print(kr['h11'].value_counts(dropna=False))

# =============================================================================
# CREATE OUTCOME VARIABLE
# =============================================================================
# Standard DHS coding for h11:
# 0 = No
# 1 = Yes, last 24 hours
# 2 = Yes, last 2 weeks
# 8 = Don't know
# 9 = Missing

# In this dataset, we observe 0, 2, and 8.
# We treat 0 as No, and 2 as Yes.
# We exclude 8 (Don't know) and NaN.

print("\nCreating diarrhea_binary...")
# Filter out 'Don't know' (8) and NaN
valid_mask = (kr['h11'] != 8) & (kr['h11'].notna())
kr_clean = kr[valid_mask].copy()

print(f"Dropped {len(kr) - len(kr_clean)} records (Don't know or missing)")

# Create binary: 1 if h11 is 1 or 2, else 0 (since we only have 0 and 2 left)
# Actually, strictly: 1 or 2 is Yes. 0 is No.
kr_clean['diarrhea_binary'] = kr_clean['h11'].apply(lambda x: 1 if x in [1, 2] else 0)

# =============================================================================
# NORMALIZE WEIGHTS
# =============================================================================
# v005 is the sample weight (with 6 implied decimal places)
kr_clean['weight'] = kr_clean['v005'] / 1_000_000

# =============================================================================
# SELECT AND RENAME COLUMNS
# =============================================================================
# Columns to keep:
# v001: Cluster number
# v002: Household number
# v003: Respondent's line number (Mother) - wait, v003 in KR is usually child's line number?
# No, in KR, v003 is Mother's line number. b16 is child's line number in HH.
# But for merging with PR (Household Member), we usually need v001, v002, and line number.
# The prompt says: "hh_id — household ID (from v002)"
# We need to be careful about merging later.
# For now, let's keep key identifiers.
# v001: Cluster
# v002: Household
# v003: Mother's line number
# b16: Child's line number in HH (if available)
# v190: Wealth quintile
# b4: Sex of child (1=Male, 2=Female)
# v012: Mother's age (current) - wait, we want child's age.
# hw1: Child's age in months (from height/weight? No, b19 is age in months)
# b19: Age in months (0-59)
# h11: Diarrhea (raw)

cols_to_keep = {
    'v001': 'cluster_id',
    'v002': 'hh_id',
    'v003': 'mother_line',
    'b16': 'child_line',
    'v190': 'wealth_quintile',
    'b4': 'child_sex',
    'b19': 'child_age_months',
    'diarrhea_binary': 'diarrhea_binary',
    'weight': 'weight'
}

# Check if columns exist
existing_cols = [c for c in cols_to_keep.keys() if c in kr_clean.columns]
# If b16 is missing, we might need another way to identify child in HH, but usually b16 is there.
# Let's check.
print(f"\nColumns found: {existing_cols}")

kr_final = kr_clean[existing_cols + ['diarrhea_binary', 'weight']].copy()
# Remove duplicate columns if any (diarrhea_binary and weight are in both list and keys)
kr_final = kr_final.loc[:, ~kr_final.columns.duplicated()]

kr_final.rename(columns=cols_to_keep, inplace=True)

# =============================================================================
# SUMMARY STATISTICS
# =============================================================================
print("\n--- Diarrhea Prevalence (Unweighted) ---")
prev_unweighted = kr_final['diarrhea_binary'].mean()
print(f"{prev_unweighted:.1%}")

print("\n--- Diarrhea Prevalence (Weighted) ---")
# Weighted mean: sum(w * x) / sum(w)
weighted_prev = (kr_final['diarrhea_binary'] * kr_final['weight']).sum() / kr_final['weight'].sum()
print(f"{weighted_prev:.1%}")

# =============================================================================
# SAVE OUTPUT
# =============================================================================
output_path = PROCESSED_DIR / "children_clean.csv"
kr_final.to_csv(output_path, index=False)
print(f"\nSaved to: {output_path}")
