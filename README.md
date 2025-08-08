# Pandas Mini-Tutorial 🐼

A tiny, practical crash-course on **pandas** for data wrangling and quick EDA.

This folder contains a few small scripts and two toy datasets to play with.  
**`index.py` is a barrel/runner** that imports and triggers the demos.

---

## 📦 Contents

| File | What it shows | Highlights |
|------|----------------|-----------|
| **index.py** | Barrel/entry point | Runs the other demos from one place |
| **basics.py** | Core pandas operations | `Series`, `DataFrame`, read CSV/JSON, selection (`loc/iloc`), filtering, `assign`, `groupby`, `merge` |
| **data_cleaning.py** | Cleaning & formatting | `isna/fillna/dropna`, `astype`, rename columns, handle duplicates, parse dates |
| **bonus.py** | Correlations & plotting | `df.corr()`, pairwise plots, hist/KDE/scatter, heatmap (matplotlib / seaborn) |
| **data.csv** | Sample tabular data | Used by the demos |
| **data.json** | Sample JSON data | Used by the demos |

---

## 🚀 Quick start

```bash
# from repo root (or cd into PANDAS first)
cd PANDAS

# (recommended) create & activate a virtual env
python -m venv .venv
# Windows: .\.venv\Scripts\activate
# macOS/Linux: source .venv/bin/activate

# install required libs
pip install pandas matplotlib seaborn

# run the barrel file (executes multiple demos)
python index.py

# or run individual scripts
python basics.py
python data_cleaning.py
python bonus.py
