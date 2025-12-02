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
PROJECT_DIR = Path.home() / "Documents/projects/zimbabwe"
RAW_DATA_DIR = PROJECT_DIR / "data/raw/ZW_2015_DHS_11262025_1252_235749"
PROCESSED_DIR = PROJECT_DIR / "data/processed"

# Ensure processed directory exists
PROCESSED_DIR.mkdir(parents=True, exist_ok=True)

# WHO/JMP improved sanitation facility codes
IMPROVED_SANITATION_CODES = [11, 12, 13, 21, 22]

# =============================================================================
# LOAD DATA
# =============================================================================
print("Loading Household Recode...")
hr = pd.read_stata(RAW_DATA_DIR / "ZWHR72DT/ZWHR72FL.DTA", convert_categoricals=False)
print(f"Loaded {len(hr):,} households")

# =============================================================================
# INSPECT RAW VARIABLES
# =============================================================================
print("\n--- Toilet Facility Type (hv205) ---")
print(hr['hv205'].value_counts(dropna=False).head(10))

print("\n--- Shared Toilet (hv225) ---")
print(hr['hv225'].value_counts(dropna=False))

print("\n--- Cross-tabulation ---")
crosstab = pd.crosstab(hr['hv205'], hr['hv225'], margins=True)
print(crosstab)

# =============================================================================
# CREATE IMPROVED SANITATION INDICATOR
# =============================================================================
print("\nCreating improved_sanitation indicator...")

# Logic: Facility is improved AND not shared (hv225 == 0)
# Note: hv225 == 0 means "No" (not shared)
# We also need to handle NaNs if any.
# If hv205 is improved but hv225 is NaN, we can't be sure.
# However, usually we treat missing as unimproved or exclude.
# Let's check for NaNs first.

missing_hv205 = hr['hv205'].isna().sum()
missing_hv225 = hr['hv225'].isna().sum()
print(f"Missing hv205: {missing_hv205}")
print(f"Missing hv225: {missing_hv225}")

# Create the binary variable
# 1 = Improved, 0 = Unimproved
hr['improved_sanitation'] = 0

# Condition: Type is improved AND Not shared
condition = (hr['hv205'].isin(IMPROVED_SANITATION_CODES)) & (hr['hv225'] == 0)
hr.loc[condition, 'improved_sanitation'] = 1

# =============================================================================
# VALIDATE
# =============================================================================
print("\n--- Improved Sanitation Summary ---")
print(hr['improved_sanitation'].value_counts(normalize=True))
print(f"Overall Improved Sanitation Coverage: {hr['improved_sanitation'].mean():.1%}")

print("\n--- Breakdown by Urban/Rural (hv025) ---")
# hv025: 1 = Urban, 2 = Rural
urban_rural_map = {1: 'Urban', 2: 'Rural'}
hr['urban_rural'] = hr['hv025'].map(urban_rural_map)
print(hr.groupby('urban_rural')['improved_sanitation'].mean())

# =============================================================================
# SAVE INTERMEDIATE OUTPUT
# =============================================================================
output_file = PROCESSED_DIR / "household_sanitation.csv"
print(f"\nSaving processed data to {output_file}...")
cols_to_save = ['hv001', 'hv002', 'hv205', 'hv225', 'hv025', 'improved_sanitation']
hr[cols_to_save].to_csv(output_file, index=False)
print("Done.")
