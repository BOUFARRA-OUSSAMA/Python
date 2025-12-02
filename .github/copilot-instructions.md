# 🧠 GitHub Copilot Custom Instructions

> **Last Updated:** 2025-11-26
> **Project:** Zimbabwe DHS 2015 — Community Sanitation & Child Diarrhea Analysis
> **Author:** Oussama Boufarra

---

## 📋 Project Context

This project analyzes **Zimbabwe DHS 2015** household survey data to investigate the relationship between **community-level sanitation coverage** and **child diarrhea prevalence**. The core hypothesis is that a child's health depends not only on their own household's sanitation but also on the **collective sanitation level of their neighborhood** (the "neighborhood effect").

### Business Logic Summary

1. **Data Aggregation**: Transform individual household sanitation data into a **cluster-level community exposure variable** (`cluster_sanitation_coverage`)
2. **Data Integration**: Merge this community variable back to child-level data
3. **Spatial Analysis**: Link with GPS coordinates and geospatial covariates
4. **Modeling**: Run multilevel regression to isolate community vs individual effects
5. **Policy Output**: Identify geographic hotspots for targeted interventions

---

## 📁 Project Structure

```
zimbabwe/
├── . github/copilot-instructions.md   # THIS FILE
├── . gitignore
├── README.md
├── requirements.txt
├── data/
│   ├── raw/ZW_2015_DHS_11262025_1252_235749/   # Original DHS files
│   │   ├── ZWKR72DT/ZWKR72FL. DTA              # Children's Recode ⭐
│   │   ├── ZWHR72DT/ZWHR72FL.DTA              # Household Recode ⭐
│   │   ├── ZWGE72FL/ZWGE72FL.shp              # GPS shapefile ⭐
│   │   ├── ZWGC72FL/ZWGC72FL. csv              # Geospatial covariates ⭐
│   │   └── ...  (other recodes)
│   └── processed/                             # Cleaned outputs
├── docs/
├── outputs/
│   ├── figures/
│   ├── tables/
│   └── policy_brief. md
├── prompts/                                   # AI prompts for each phase
└── scripts/                                   # Python analysis scripts
```

---

## 📂 Data File Paths

```python
from pathlib import Path

# Base directories
PROJECT_DIR = Path.home() / "Documents/projects/zimbabwe"
RAW_DATA_DIR = PROJECT_DIR / "data/raw/ZW_2015_DHS_11262025_1252_235749"
PROCESSED_DIR = PROJECT_DIR / "data/processed"
OUTPUT_DIR = PROJECT_DIR / "outputs"

# Key data files (note: files are named XXXX72FL.DTA inside each folder)
FILES = {
    "children": RAW_DATA_DIR / "ZWKR72DT/ZWKR72FL.DTA",
    "household": RAW_DATA_DIR / "ZWHR72DT/ZWHR72FL.DTA",
    "women": RAW_DATA_DIR / "ZWIR72DT/ZWIR72FL. DTA",
    "men": RAW_DATA_DIR / "ZWMR72DT/ZWMR72FL.DTA",
    "births": RAW_DATA_DIR / "ZWBR72DT/ZWBR72FL.DTA",
    "household_members": RAW_DATA_DIR / "ZWPR72DT/ZWPR72FL. DTA",
    "geo": RAW_DATA_DIR / "ZWGE72FL",  # Shapefile folder
    "covariates": RAW_DATA_DIR / "ZWGC72FL/ZWGC72FL.csv",
}
```

---

## 🔑 DHS Variable Reference

### Merge Keys
| File | Cluster | Household | Individual |
|------|---------|-----------|------------|
| KR (Children) | `v001` | `v002` | `v003` |
| HR (Household) | `hv001` | `hv002` | — |
| GE (GPS) | `DHSCLUST` | — | — |
| GC (Covariates) | `DHSCLUST` | — | — |

### Key Outcome & Exposure Variables

```python
# Child diarrhea (KR file)
# h11: Had diarrhea in last 2 weeks
#   1 = Yes, had diarrhea
#   2 = No
#   8 = Don't know

# Toilet facility (HR file)
# hv205: Type of toilet facility
#   11 = Flush to piped sewer (improved)
#   12 = Flush to septic tank (improved)
#   13 = Flush to pit latrine (improved)
#   21 = Ventilated improved pit latrine (improved)
#   22 = Pit latrine with slab (improved)
#   23 = Pit latrine without slab (unimproved)
#   31 = No facility/bush/field (open defecation)

# hv225: Toilet shared with other households
#   0 = No (private)
#   1 = Yes (shared) → counts as unimproved per JMP

# Improved sanitation codes (WHO/JMP definition)
IMPROVED_SANITATION_CODES = [11, 12, 13, 21, 22]

# Sample weight
# v005: Sample weight (divide by 1,000,000 for proper weighting)
```

---

## 🛠️ Technical Stack

- **Language**: Python 3. 10+
- **IDE**: VS Code with GitHub Copilot
- **Key Libraries**:
  - `pandas` — data manipulation
  - `geopandas` — spatial data handling
  - `statsmodels` — regression analysis
  - `matplotlib`, `seaborn` — visualization

---

## 📐 Code Style Guidelines

1. **Use descriptive variable names**: `cluster_sanitation_coverage` not `csc`
2. **Add docstrings** to all functions
3. **Include inline comments** explaining DHS-specific logic
4. **Print shape and sample** after each major transformation
5. **Use pathlib** for file paths (cross-platform)
6. **Apply survey weights** in all prevalence calculations
7. **Handle missing values explicitly** — document decisions

---

## ⚠️ Important Constraints

### GPS Displacement
- Urban clusters: displaced 0–2 km
- Rural clusters: displaced 0–5 km (1% up to 10 km)
- **Never calculate precise distances**
- **Always aggregate to cluster level** before spatial analysis

### Survey Weights
- DHS uses complex survey design (stratified, clustered)
- Always use `v005 / 1,000,000` for individual-level weights

### Improved Sanitation Definition (WHO/JMP)
```python
IMPROVED_SANITATION_CODES = [11, 12, 13, 21, 22]
# A facility is "improved" only if:
#   1. Type is in IMPROVED_SANITATION_CODES, AND
#   2. hv225 == 0 (not shared)
```

---

## 📊 Expected Outputs

1. `cluster_metrics.csv` — cluster-level aggregated indicators
2. `analysis_data.csv` — merged child-level analysis dataset
3. `diarrhea_hotspot_map.png` — spatial visualization
4. `sanitation_coverage_map.png` — community sanitation distribution
5. `regression_results.txt` — model output summary
6. `policy_brief.md` — 1-page summary for stakeholders

---

## 🔄 Workflow Phases

```
Phase 1: Data Loading & Inspection
    └── Load . dta files, inspect variables, check distributions

Phase 2: Household-Level Processing
    └── Create improved_sanitation binary from hv205 + hv225

Phase 3: Cluster-Level Aggregation (CORE BUSINESS LOGIC)
    └── Calculate cluster_sanitation_coverage per cluster

Phase 4: Child-Level Preparation
    └── Clean KR file, create diarrhea_binary, normalize weights

Phase 5: Data Merging
    └── Merge: Children ← Cluster Sanitation ← GPS ← Covariates

Phase 6: Analysis
    └── Descriptive stats, correlation, regression, mapping

Phase 7: Export & Documentation
    └── Save outputs, create policy brief
```

---

## 🆘 Common Issues & Solutions

| Issue | Solution |
|-------|----------|
| `KeyError: 'v001'` | Check column names with `df.columns.str.lower()` |
| Merge produces fewer rows | Use `how='left'` and inspect NaNs |
| GPS coordinates are 0 | Filter with `LATNUM != 0` |
| File not found | Files are named `XXXX72FL.DTA` inside each folder |

---

## 🎯 Current Phase

**PHASE 7: Export & Documentation** (Completed)

**PROJECT COMPLETE**
All phases have been executed successfully.
Outputs are available in `outputs/`.