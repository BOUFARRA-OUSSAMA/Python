# 📈 Prompt 06: Analysis & Visualization

> **Phase:** 6 of 7
> **Goal:** Conduct statistical analysis and create visualizations
> **Prerequisites:** Prompt 05 completed (merged data ready)

---

## 🎯 Objective

Create a script that:
1. Calculates descriptive statistics
2.  Performs correlation analysis (cluster-level)
3.  Runs regression model (individual-level with cluster exposure)
4. Creates spatial visualizations (hotspot maps)
5. Produces publication-ready figures

---

## 📊 Analysis Plan

### 1. Descriptive Statistics
- Overall diarrhea prevalence (weighted)
- Distribution of sanitation coverage across clusters
- Urban vs rural comparison

### 2.  Cluster-Level Correlation
- Scatter plot: sanitation_coverage vs diarrhea_prevalence
- Calculate Pearson correlation

### 3.  Regression Model
```
diarrhea_binary ~ sanitation_coverage + wealth_quintile + urban_rural
```
- Interpret odds ratios
- Test the "neighborhood effect" hypothesis

### 4. Spatial Visualization
- Map 1: Diarrhea prevalence by cluster (hotspots)
- Map 2: Sanitation coverage by cluster

---

## 💻 Code Template

```python
"""
Zimbabwe DHS 2015 Analysis
Script 06: Analysis & Visualization

Author: Oussama Boufarra
Date: 2025-11-26

Statistical analysis and visualization of community sanitation effects.
"""

import pandas as pd
import numpy as np
import geopandas as gpd
import matplotlib.pyplot as plt
import seaborn as sns
import statsmodels.formula.api as smf
from pathlib import Path

# =============================================================================
# CONFIGURATION
# =============================================================================
BASE_DIR = Path. home() / "Documents/projects/zimbabwe/ZW_2015_DHS_11262025_1252_235749"
OUTPUT_DIR = BASE_DIR / "outputs"
OUTPUT_DIR.mkdir(exist_ok=True)

# Plot style
plt.style.use('seaborn-v0_8-whitegrid')
sns.set_palette("husl")

# =============================================================================
# LOAD DATA
# =============================================================================
data = pd.read_csv(BASE_DIR / "processed" / "analysis_data.csv")
print(f"Loaded {len(data):,} observations")

# =============================================================================
# 1. DESCRIPTIVE STATISTICS
# =============================================================================
print("\n" + "="*60)
print("DESCRIPTIVE STATISTICS")
print("="*60)

# TODO: Overall diarrhea prevalence (weighted)
# TODO: Sanitation coverage distribution
# TODO: Urban vs rural comparison

# =============================================================================
# 2. CLUSTER-LEVEL AGGREGATION FOR CORRELATION
# =============================================================================
cluster_summary = data.groupby('cluster_id'). agg(
    diarrhea_prev=('diarrhea_binary', 'mean'),
    sanitation_coverage=('sanitation_coverage', 'first'),
    n_children=('diarrhea_binary', 'count'),
    latitude=('latitude', 'first'),
    longitude=('longitude', 'first')
).reset_index()

# Calculate correlation
corr = cluster_summary['sanitation_coverage']. corr(cluster_summary['diarrhea_prev'])
print(f"\nCluster-level correlation: r = {corr:.3f}")

# =============================================================================
# 3. VISUALIZATION: SCATTER PLOT
# =============================================================================
fig, ax = plt.subplots(figsize=(10, 7))
# TODO: Create scatter plot with trend line
# TODO: Add labels, title, correlation annotation
plt.savefig(OUTPUT_DIR / "scatter_sanitation_diarrhea.png", dpi=150, bbox_inches='tight')
plt. close()

# =============================================================================
# 4. REGRESSION MODEL
# =============================================================================
print("\n" + "="*60)
print("LOGISTIC REGRESSION")
print("="*60)

# Prepare model data (drop missing)
model_data = data.dropna(subset=['diarrhea_binary', 'sanitation_coverage', 'wealth_quintile'])

# Fit model
model = smf.logit(
    'diarrhea_binary ~ sanitation_coverage + C(wealth_quintile)',
    data=model_data
). fit(disp=0)

print(model.summary())

# Odds ratios
print("\n--- Odds Ratios ---")
print(np.exp(model. params))

# =============================================================================
# 5.  SPATIAL VISUALIZATION: HOTSPOT MAPS
# =============================================================================
# Filter clusters with valid GPS
cluster_geo = cluster_summary. dropna(subset=['latitude', 'longitude'])
cluster_geo = cluster_geo[(cluster_geo['latitude'] != 0) & (cluster_geo['longitude'] != 0)]

# Create GeoDataFrame
gdf = gpd. GeoDataFrame(
    cluster_geo,
    geometry=gpd.points_from_xy(cluster_geo['longitude'], cluster_geo['latitude']),
    crs='EPSG:4326'
)

# Create two-panel figure
fig, axes = plt.subplots(1, 2, figsize=(16, 7))

# Map 1: Diarrhea prevalence
gdf.plot(
    column='diarrhea_prev',
    cmap='OrRd',
    markersize=50,
    alpha=0.7,
    legend=True,
    ax=axes[0]
)
axes[0].set_title('Diarrhea Prevalence by Cluster', fontsize=14)

# Map 2: Sanitation coverage
gdf.plot(
    column='sanitation_coverage',
    cmap='YlGn',
    markersize=50,
    alpha=0. 7,
    legend=True,
    ax=axes[1]
)
axes[1].set_title('Sanitation Coverage by Cluster', fontsize=14)

plt.tight_layout()
plt. savefig(OUTPUT_DIR / "spatial_maps.png", dpi=150, bbox_inches='tight')
plt.close()

print(f"\nFigures saved to: {OUTPUT_DIR}")

# =============================================================================
# 6.  SAVE RESULTS
# =============================================================================
# Save regression results
with open(OUTPUT_DIR / "regression_results.txt", 'w') as f:
    f.write(str(model. summary()))

# Save cluster summary
cluster_summary.to_csv(OUTPUT_DIR / "cluster_metrics.csv", index=False)

print("\n✓ Analysis complete!")
```

---

## 📊 Interpretation Guide

### Correlation
- **Negative correlation**: Higher sanitation → Lower diarrhea (expected)
- **Magnitude**: |r| > 0.3 = moderate effect

### Regression Odds Ratios
- **sanitation_coverage OR < 1**: Protective effect of community sanitation
- Example: OR = 0.5 means 50% lower odds of diarrhea for each unit increase in coverage

---

## ➡️ Next Step

After completing this phase, proceed to:
**Prompt 07: Policy Brief & Documentation**