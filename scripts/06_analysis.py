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
PROJECT_DIR = Path.home() / "Documents/projects/zimbabwe"
PROCESSED_DIR = PROJECT_DIR / "data/processed"
OUTPUT_DIR = PROJECT_DIR / "outputs"
OUTPUT_DIR.mkdir(exist_ok=True)
(OUTPUT_DIR / "figures").mkdir(exist_ok=True)
(OUTPUT_DIR / "tables").mkdir(exist_ok=True)

# Plot style
plt.style.use('seaborn-v0_8-whitegrid')
sns.set_palette("husl")

# =============================================================================
# LOAD DATA
# =============================================================================
data = pd.read_csv(PROCESSED_DIR / "analysis_data.csv")
print(f"Loaded {len(data):,} observations")

# =============================================================================
# 1. DESCRIPTIVE STATISTICS
# =============================================================================
print("\n" + "="*60)
print("DESCRIPTIVE STATISTICS")
print("="*60)

# Overall diarrhea prevalence (weighted)
weighted_prev = (data['diarrhea_binary'] * data['weight']).sum() / data['weight'].sum()
print(f"Overall Diarrhea Prevalence (Weighted): {weighted_prev:.1%}")

# Sanitation coverage distribution
print("\nSanitation Coverage Distribution (Cluster Level):")
print(data.groupby('cluster_id')['sanitation_coverage'].first().describe())

# Urban vs rural comparison
print("\nUrban vs Rural Diarrhea Prevalence (Weighted):")
urban_prev = (data[data['URBAN_RURA'] == 'U']['diarrhea_binary'] * data[data['URBAN_RURA'] == 'U']['weight']).sum() / data[data['URBAN_RURA'] == 'U']['weight'].sum()
rural_prev = (data[data['URBAN_RURA'] == 'R']['diarrhea_binary'] * data[data['URBAN_RURA'] == 'R']['weight']).sum() / data[data['URBAN_RURA'] == 'R']['weight'].sum()
print(f"Urban: {urban_prev:.1%}")
print(f"Rural: {rural_prev:.1%}")

# =============================================================================
# 2. CLUSTER-LEVEL AGGREGATION FOR CORRELATION
# =============================================================================
cluster_summary = data.groupby('cluster_id').agg(
    diarrhea_prev=('diarrhea_binary', 'mean'),
    sanitation_coverage=('sanitation_coverage', 'first'),
    n_children=('diarrhea_binary', 'count'),
    latitude=('LATNUM', 'first'),
    longitude=('LONGNUM', 'first')
).reset_index()

# Calculate correlation
corr = cluster_summary['sanitation_coverage'].corr(cluster_summary['diarrhea_prev'])
print(f"\nCluster-level correlation: r = {corr:.3f}")

# =============================================================================
# 3. VISUALIZATION: SCATTER PLOT
# =============================================================================
fig, ax = plt.subplots(figsize=(10, 7))
sns.regplot(
    x='sanitation_coverage', 
    y='diarrhea_prev', 
    data=cluster_summary, 
    scatter_kws={'alpha':0.5}, 
    line_kws={'color':'red'},
    ax=ax
)
ax.set_title(f'Community Sanitation vs. Child Diarrhea\nCorrelation: r = {corr:.3f}', fontsize=14)
ax.set_xlabel('Community Sanitation Coverage (Proportion)', fontsize=12)
ax.set_ylabel('Cluster Diarrhea Prevalence', fontsize=12)
plt.savefig(OUTPUT_DIR / "figures/scatter_sanitation_diarrhea.png", dpi=150, bbox_inches='tight')
plt.close()

# =============================================================================
# 4. REGRESSION MODEL
# =============================================================================
print("\n" + "="*60)
print("LOGISTIC REGRESSION")
print("="*60)

# Prepare model data (drop missing)
model_data = data.dropna(subset=['diarrhea_binary', 'sanitation_coverage', 'wealth_quintile'])

# Fit model
# Note: wealth_quintile is categorical (1-5)
model = smf.logit(
    'diarrhea_binary ~ sanitation_coverage + C(wealth_quintile)',
    data=model_data
).fit(disp=0)

print(model.summary())

# Odds ratios
print("\n--- Odds Ratios ---")
print(np.exp(model.params))

# =============================================================================
# 5. SPATIAL VISUALIZATION: HOTSPOT MAPS
# =============================================================================
# Filter clusters with valid GPS
cluster_geo = cluster_summary.dropna(subset=['latitude', 'longitude'])
cluster_geo = cluster_geo[(cluster_geo['latitude'] != 0) & (cluster_geo['longitude'] != 0)]

# Create GeoDataFrame
gdf = gpd.GeoDataFrame(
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
# Add basemap if possible, but for now just points

# Map 2: Sanitation coverage
gdf.plot(
    column='sanitation_coverage',
    cmap='YlGn',
    markersize=50,
    alpha=0.7,
    legend=True,
    ax=axes[1]
)
axes[1].set_title('Sanitation Coverage by Cluster', fontsize=14)

plt.tight_layout()
plt.savefig(OUTPUT_DIR / "figures/spatial_maps.png", dpi=150, bbox_inches='tight')
plt.close()

print(f"\nFigures saved to: {OUTPUT_DIR}/figures")

# =============================================================================
# 6. SAVE RESULTS
# =============================================================================
# Save regression results
with open(OUTPUT_DIR / "tables/regression_results.txt", 'w') as f:
    f.write(str(model.summary()))

# Save cluster summary
cluster_summary.to_csv(OUTPUT_DIR / "tables/cluster_metrics.csv", index=False)

print("\n✓ Analysis complete!")
