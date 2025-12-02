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
PROJECT_DIR = Path. home() / "Documents/projects/zimbabwe"
RAW_DATA_DIR = PROJECT_DIR / "data/raw/ZW_2015_DHS_11262025_1252_235749"
PROCESSED_DIR = PROJECT_DIR / "data/processed"

# Ensure processed directory exists
PROCESSED_DIR.mkdir(parents=True, exist_ok=True)

# =============================================================================
# LOAD DATASETS
# =============================================================================
print("=" * 60)
print("LOADING ZIMBABWE DHS 2015 DATASETS")
print("=" * 60)

# 1. Children's Recode (KR)
print("\n📊 Loading Children's Recode...")
kr = pd.read_stata(RAW_DATA_DIR / "ZWKR72DT/ZWKR72FL.DTA", convert_categoricals=False)
print(f"   Shape: {kr.shape[0]:,} rows × {kr.shape[1]} columns")
print(f"   Diarrhea (h11):\n{kr['h11'].value_counts(dropna=False). head()}")
print(f"   Unique clusters: {kr['v001'].nunique()}")

# 2. Household Recode (HR)
print("\n🏠 Loading Household Recode...")
hr = pd.read_stata(RAW_DATA_DIR / "ZWHR72DT/ZWHR72FL.DTA", convert_categoricals=False)
print(f"   Shape: {hr. shape[0]:,} rows × {hr.shape[1]} columns")
print(f"   Toilet type (hv205):\n{hr['hv205'].value_counts(). head(10)}")
print(f"   Shared toilet (hv225):\n{hr['hv225'].value_counts()}")

# 3. Geographic Data (GPS)
print("\n🗺️ Loading Geographic Data...")
ge = gpd.read_file(RAW_DATA_DIR / "ZWGE72FL")
print(f"   Shape: {ge.shape[0]} clusters")
print(f"   Columns: {list(ge.columns)}")
print(f"   GPS zeros (missing): {(ge['LATNUM'] == 0). sum()}")

# 4. Geospatial Covariates
print("\n🌍 Loading Geospatial Covariates...")
gc = pd.read_csv(RAW_DATA_DIR / "ZWGC72FL/ZWGC72FL.csv")
print(f"   Shape: {gc.shape[0]} clusters × {gc.shape[1]} covariates")
print(f"   Columns: {list(gc.columns)[:15]}...")

# =============================================================================
# SUMMARY
# =============================================================================
print("\n" + "=" * 60)
print("✅ DATA LOADING SUMMARY")
print("=" * 60)
print(f"   Children records:     {len(kr):,}")
print(f"   Household records:    {len(hr):,}")
print(f"   GPS clusters:         {len(ge)}")
print(f"   Covariate clusters:   {len(gc)}")
print(f"   Clusters in KR:       {kr['v001'].nunique()}")
print(f"   Clusters in HR:       {hr['hv001'].nunique()}")

print("\n🎉 Data loading complete!  Ready for Phase 2.")