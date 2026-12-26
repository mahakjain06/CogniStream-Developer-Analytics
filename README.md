# CogniStream – Developer Flow-State & Cognitive Load Analytics

Data analytics internship project (Infotact Solutions) that studies how
developers work using public GitHub activity events: what type of work
dominates, how concentrated activity is, and which developer-days show
high activity-load proxy intensity.

## Key results (current sample)
- 297 events, 64 anonymised developers, 8 event types, 1 repository
  (`pandas-dev/pandas`), 5 activity dates.
- Issue comments (23.91%), pull requests (23.57%) and issues (23.23%)
  dominate; push events are only 0.67%.
- Top 5 developers account for ~69.7% of events; 42 of 64 developers
  appear only once.
- 14 of 75 developer-days show High activity-load proxy intensity.
- Full discussion: `docs/insights.md`. Limitations are stated honestly
  there and in `docs/project_report.md`.

> Load and flow values are activity-based **proxy indicators**.
> GitHub events cannot measure a person's real mental state.

## Project structure
```
src/
  data_collection.py   # GitHub API -> raw JSON + processed CSV
  data_cleaning.py     # duplicates, types, quality report
  data_analysis.py     # developer / daily / event / load reports
  flow_metrics.py      # session, context-switch, focus-ratio proxies
  visualization.py     # charts from report CSVs
reports/               # generated CSV + JSON summaries
outputs/charts/        # generated PNG charts
docs/                  # insights, report, presentation, viva Q&A
app.py                 # Streamlit dashboard
requirements.txt
```

## How to run
```bash
pip install -r requirements.txt
python src/data_collection.py
python src/data_cleaning.py
python src/data_analysis.py
python src/flow_metrics.py
python src/visualization.py
streamlit run app.py
```

## Tech stack
Python | Pandas | NumPy | Matplotlib | Requests | Streamlit | GitHub API

## Privacy
Usernames are replaced with SHA-256 hashed anonymous IDs.
No individual developer is identified.

Developed as part of the Infotact Solutions internship project
(14 December 2026 – 14 January 2027).
