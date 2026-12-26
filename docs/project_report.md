# CogniStream: Developer Flow-State & Cognitive Load Analytics

**Internship project report — Infotact Solutions**
Project period: 14 December 2026 – 14 January 2027

## 1. Introduction
Software teams often measure developer work only by commits or lines of
code. That misses discussion, code review and issue handling, which take
real time and mental effort. CogniStream analyses public GitHub activity
events to understand workflow patterns, activity concentration, and
proxy indicators of cognitive load and focused work.

## 2. Objectives
- Collect developer activity data from the GitHub API.
- Clean and validate the collected records.
- Analyse activity by developer, day and event type.
- Build explainable proxy indicators for activity load and focused work.
- Present results through charts and an interactive dashboard.

## 3. Data source
Public events of the `pandas-dev/pandas` repository were collected with
the GitHub REST API (`src/data_collection.py`). Usernames were replaced
with anonymised IDs using SHA-256 hashing, so no person is identified.
The final dataset contains 297 events from 64 developers across
8 event types and 5 activity dates.

## 4. Methodology
1. **Collection** — up to 300 recent repository events are fetched in
   pages of 100 and saved as raw JSON plus an analysis-ready CSV.
2. **Cleaning** — duplicate event IDs are removed, timestamps and
   numeric fields are converted to correct types, records missing
   essential fields are dropped, and a data-quality report is saved.
3. **Analysis** — activity is aggregated by developer, by day and by
   event type. A daily activity-load proxy combines event volume,
   repository spread and event-type diversity using percentile ranks
   (weights 0.5, 0.3, 0.2).
4. **Flow proxy** — events are grouped into sessions using a 60-minute
   gap rule. Context switches (event-type changes) and focus ratio
   (share of the most common event type) indicate focused versus
   fragmented work.
5. **Visualisation** — charts are generated from the report CSVs and
   shown in a Streamlit dashboard.

## 5. Results
- Issue comments (23.91%), pull requests (23.57%) and issues (23.23%)
  dominate activity; push events are only 0.67%.
- The top 5 developers account for about 69.7% of all events, while
  42 of 64 developers appear only once (median = 1 event).
- 94.3% of events fall on 15–16 December 2026, so this is a snapshot.
- Review activity (reviews + review comments) is 17.5% of all events.
- 14 of 75 developer-days show High activity-load proxy intensity.

## 6. Limitations
One repository, 297 events, mostly two days, recent public events only,
and commit-size fields were empty in this sample. Load and flow values
are activity-based proxies, not measurements of mental state.

## 7. Conclusion and future work
Visible developer work is mostly discussion and review, concentrated in
a few people and a few days. Future work: collect a longer window,
add more repositories, and validate proxy indicators against developer
surveys before using them for team decisions.

## 8. Tech stack
Python, Pandas, NumPy, Matplotlib, Requests, Streamlit, GitHub API, Git.
