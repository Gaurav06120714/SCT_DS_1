# 📊 SCT_DS_1 — Population Distribution Bar Chart

## Task Overview
Create a bar chart to visualize the distribution of population across countries using the World Bank population dataset.

## Dataset
**Source:** World Bank — World Development Indicators  
**File:** `API_SP.POP.TOTL_DS2_en_csv_v2_259579/API_SP.POP.TOTL_DS2_en_csv_v2_259579.csv`  
**Coverage:** Total population by country from 1960 to 2025

## What the Script Does
- Loads the World Bank population CSV (skipping the metadata header rows)
- Filters to the **Top 10 most populous countries** for the year **2023**
- Sorts them in descending order of population
- Plots a color-coded bar chart with population labels above each bar
- Saves the output chart as `task01_population_barchart.png`

## Project Structure
```
SCT_DS_1/
├── API_SP.POP.TOTL_DS2_en_csv_v2_259579/
│   ├── API_SP.POP.TOTL_DS2_en_csv_v2_259579.csv      ← main dataset
│   ├── Metadata_Country_...csv
│   └── Metadata_Indicator_...csv
├── SCT_DS_1.py                                         ← main script
├── task01_population_barchart.png                      ← output chart
└── README.md
```

## Libraries Used
| Library | Purpose |
|---|---|
| `pandas` | Data loading and filtering |
| `matplotlib` | Bar chart visualization |

## How to Run
```bash
cd SCT_DS_1
python SCT_DS_1.py
```

## Output
A bar chart showing the population (in billions) of the top 10 countries in 2023, saved as `task01_population_barchart.png`.

---
**Internship:** SkillCraft Technology — Data Science  
**Task:** 01 | Data Visualization
