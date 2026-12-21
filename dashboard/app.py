import streamlit as st
import pandas as pd
import plotly.express as px
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
REPORTS = ROOT / "reports"

st.set_page_config(page_title="CogniStream Analytics", page_icon="🧠", layout="wide")

st.title("🧠 CogniStream")
st.subheader("Developer Flow-State & Cognitive Load Analytics")
st.caption("GitHub activity insights and activity-based cognitive-load indicators")

@st.cache_data
def load_data():
    developers = pd.read_csv(REPORTS / "developer_activity_summary.csv")
    daily = pd.read_csv(REPORTS / "daily_activity_trends.csv")
    events = pd.read_csv(REPORTS / "event_type_distribution.csv")
    cognitive = pd.read_csv(REPORTS / "cognitive_load_indicators.csv")
    return developers, daily, events, cognitive

developers, daily, events, cognitive = load_data()

st.sidebar.header("Dashboard Filters")
selected_developer = st.sidebar.selectbox(
    "Select Developer",
    ["All Developers"] + sorted(developers["developer_id"].unique().tolist())
)

if selected_developer != "All Developers":
    developer_data = developers[developers["developer_id"] == selected_developer]
    cognitive_data = cognitive[cognitive["developer_id"] == selected_developer]
else:
    developer_data = developers
    cognitive_data = cognitive

st.header("Activity Overview")
col1, col2, col3, col4 = st.columns(4)

col1.metric("Total Events", int(developers["total_events"].sum()))
col2.metric("Developers", developers["developer_id"].nunique())
col3.metric("Repositories", int(developers["repositories"].max()))
col4.metric("Event Types", len(events))

st.divider()

st.header("📈 Daily Developer Activity")
fig_daily = px.line(daily, x="activity_date", y="total_events", markers=True)
st.plotly_chart(fig_daily, use_container_width=True)

st.header("📊 Event Type Distribution")
fig_events = px.pie(events, names="event_type", values="event_count", hole=0.4)
st.plotly_chart(fig_events, use_container_width=True)

st.header("👩‍💻 Developer Activity Analysis")
fig_developers = px.bar(
    developer_data.sort_values("total_events", ascending=False).head(15),
    x="developer_id",
    y="total_events",
    title="Top 15 Developers by Event Count"
)
st.plotly_chart(fig_developers, use_container_width=True)

st.header("🧠 Cognitive Load Proxy Indicators")
st.info(
    "These indicators estimate activity intensity from GitHub events. "
    "They do not directly measure a developer's mental state."
)

fig_load = px.histogram(
    cognitive_data,
    x="activity_load_score",
    color="activity_intensity",
    nbins=15
)
st.plotly_chart(fig_load, use_container_width=True)

with st.expander("View Developer Activity Data"):
    st.dataframe(developer_data, use_container_width=True)

with st.expander("View Cognitive Load Data"):
    st.dataframe(cognitive_data, use_container_width=True)

st.download_button(
    "Download Developer Report",
    developers.to_csv(index=False),
    file_name="developer_activity_summary.csv",
    mime="text/csv"
)

st.caption("CogniStream | Developer Analytics Dashboard")


# Developer Performance Insights
st.divider()
st.header("🏆 Developer Performance Insights")

st.caption(
    "Comparisons based on recorded GitHub activity, "
    "not a direct measurement of developer productivity."
)

insight_col1, insight_col2, insight_col3 = st.columns(3)

insight_col1.metric(
    "Average Events per Active Day",
    round(developer_data["events_per_active_day"].mean(), 2)
)

insight_col2.metric(
    "Most Active Days",
    int(developer_data["active_days"].max())
)

insight_col3.metric(
    "Total Commits",
    int(developer_data["total_commits"].sum())
)

st.subheader("Top Developers by Daily Activity")

top_developers = developer_data.sort_values(
    "events_per_active_day",
    ascending=False
).head(10)

fig_performance = px.bar(
    top_developers,
    x="events_per_active_day",
    y="developer_id",
    orientation="h",
    title="Top 10 Developers by Events per Active Day",
    labels={
        "events_per_active_day": "Events per Active Day",
        "developer_id": "Developer"
    }
)

fig_performance.update_layout(yaxis={"categoryorder": "total ascending"})

st.plotly_chart(fig_performance, use_container_width=True)
