"""
CogniStream dashboard (Streamlit).

Run from the project root:
    streamlit run app.py

It reads the CSV reports in reports/, so run data_analysis.py first
(or use the report files already committed in this repository).
"""

import json
from pathlib import Path

import pandas as pd
import streamlit as st

ROOT = Path(__file__).resolve().parent
REPORTS = ROOT / "reports"

st.set_page_config(page_title="CogniStream", layout="wide")
st.title("CogniStream — Developer Flow-State & Cognitive Load Analytics")
st.caption(
    "Activity patterns from public GitHub events of the pandas repository. "
    "Developer IDs are anonymised. Load and flow values are proxy indicators, "
    "not direct measurements of mental state."
)

summary = json.loads((REPORTS / "analysis_summary.json").read_text())
events = pd.read_csv(REPORTS / "event_type_distribution.csv")
daily = pd.read_csv(REPORTS / "daily_activity_trends.csv")
developers = pd.read_csv(REPORTS / "developer_activity_summary.csv")
load = pd.read_csv(REPORTS / "cognitive_load_indicators.csv")

c1, c2, c3, c4 = st.columns(4)
c1.metric("Total events", summary["total_events"])
c2.metric("Developers", summary["unique_developers"])
c3.metric("Repositories", summary["unique_repositories"])
c4.metric("Event types", summary["event_types"])

st.subheader("Event type distribution")
st.bar_chart(events.set_index("event_type")["event_count"])

st.subheader("Daily activity trend")
st.bar_chart(daily.set_index("activity_date")["total_events"])

st.subheader("Top 10 most active developers (anonymised IDs)")
top = developers.nlargest(10, "total_events")[["developer_id", "total_events"]]
st.bar_chart(top.set_index("developer_id")["total_events"])

st.subheader("Activity-load intensity (proxy)")
st.bar_chart(load["activity_intensity"].value_counts())

st.subheader("Developer activity table")
st.dataframe(developers.sort_values("total_events", ascending=False))
