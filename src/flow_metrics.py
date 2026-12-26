"""
Flow-state proxy metrics for CogniStream.

Important honesty note:
GitHub events cannot measure a developer's real mental flow or
cognitive load. These metrics are only *proxies* (indirect signs)
built from activity patterns:

- A "session" is a group of events where the gap between two
  consecutive events is 60 minutes or less.
- "Context switches" count how often the event type changes inside
  a day. More switching usually means more interruption.
- "Focus ratio" is the share of the day's events that belong to the
  single most common event type. A higher ratio suggests more
  focused, single-task work.

Run after data_cleaning.py:
    python src/flow_metrics.py
Input : data/processed/cleaned_developer_activity.csv
Output: reports/flow_state_indicators.csv
"""

from pathlib import Path

import pandas as pd

PROJECT_ROOT = Path(__file__).resolve().parents[1]
INPUT_FILE = PROJECT_ROOT / "data" / "processed" / "cleaned_developer_activity.csv"
OUTPUT_FILE = PROJECT_ROOT / "reports" / "flow_state_indicators.csv"

SESSION_GAP_MINUTES = 60


def developer_day_metrics(group):
    group = group.sort_values("created_at")
    gaps = group["created_at"].diff().dt.total_seconds().div(60)

    sessions = int((gaps > SESSION_GAP_MINUTES).sum()) + 1
    context_switches = int((group["event_type"] != group["event_type"].shift()).sum()) - 1
    top_type_share = group["event_type"].value_counts(normalize=True).iloc[0]

    return pd.Series(
        {
            "total_events": len(group),
            "sessions": sessions,
            "context_switches": max(context_switches, 0),
            "focus_ratio": round(float(top_type_share), 2),
            "active_hours": group["activity_hour"].nunique(),
        }
    )


def add_flow_label(df):
    """Simple, explainable rule instead of a black-box score."""
    def label(row):
        if row["total_events"] < 3:
            return "Insufficient activity"
        if row["focus_ratio"] >= 0.6 and row["context_switches"] <= 3:
            return "Focused (proxy)"
        if row["context_switches"] >= 8:
            return "High switching (proxy)"
        return "Mixed activity (proxy)"

    df["flow_proxy_label"] = df.apply(label, axis=1)
    return df


def main():
    if not INPUT_FILE.exists():
        raise FileNotFoundError(
            f"Cleaned data not found: {INPUT_FILE}. "
            "Run data_collection.py and data_cleaning.py first."
        )

    df = pd.read_csv(INPUT_FILE)
    df["created_at"] = pd.to_datetime(df["created_at"], utc=True)

    metrics = (
        df.groupby(["developer_id", "activity_date"])
        .apply(developer_day_metrics, include_groups=False)
        .reset_index()
    )
    metrics = add_flow_label(metrics)

    OUTPUT_FILE.parent.mkdir(parents=True, exist_ok=True)
    metrics.to_csv(OUTPUT_FILE, index=False)
    print(f"Flow-state proxy indicators saved: {OUTPUT_FILE}")
    print(metrics["flow_proxy_label"].value_counts())


if __name__ == "__main__":
    main()
