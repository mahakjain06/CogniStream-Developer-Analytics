"""
CogniStream visualisation.

Reads the report CSV files created by data_analysis.py and saves
four simple charts in outputs/charts/.

Run from the project root:
    python src/visualization.py
"""

from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import pandas as pd

PROJECT_ROOT = Path(__file__).resolve().parents[1]
REPORT_DIR = PROJECT_ROOT / "reports"
CHART_DIR = PROJECT_ROOT / "outputs" / "charts"
CHART_DIR.mkdir(parents=True, exist_ok=True)


def save(fig, name):
    path = CHART_DIR / name
    fig.tight_layout()
    fig.savefig(path, dpi=150)
    plt.close(fig)
    print(f"Saved {path}")


def event_type_chart():
    df = pd.read_csv(REPORT_DIR / "event_type_distribution.csv")
    df = df.sort_values("event_count")
    fig, ax = plt.subplots(figsize=(9, 5))
    ax.barh(df["event_type"], df["event_count"], color="#4C78A8")
    ax.set_xlabel("Number of events")
    ax.set_title("GitHub event types in the collected data")
    for index, value in enumerate(df["event_count"]):
        ax.text(value + 1, index, str(value), va="center")
    save(fig, "01_event_type_distribution.png")


def daily_trend_chart():
    df = pd.read_csv(REPORT_DIR / "daily_activity_trends.csv")
    fig, ax = plt.subplots(figsize=(9, 5))
    ax.bar(df["activity_date"].astype(str), df["total_events"], color="#F58518")
    ax.set_ylabel("Total events")
    ax.set_xlabel("Date")
    ax.set_title("Daily developer activity")
    plt.setp(ax.get_xticklabels(), rotation=30, ha="right")
    save(fig, "02_daily_activity_trends.png")


def top_developers_chart():
    df = pd.read_csv(REPORT_DIR / "developer_activity_summary.csv")
    top = df.nlargest(10, "total_events").sort_values("total_events")
    fig, ax = plt.subplots(figsize=(9, 5))
    ax.barh(top["developer_id"], top["total_events"], color="#54A24B")
    ax.set_xlabel("Total events (developer IDs are anonymised)")
    ax.set_title("Top 10 most active developers")
    save(fig, "03_top_developers.png")


def load_intensity_chart():
    df = pd.read_csv(REPORT_DIR / "cognitive_load_indicators.csv")
    counts = df["activity_intensity"].value_counts()
    order = [label for label in ["Low", "Moderate", "High"] if label in counts]
    fig, ax = plt.subplots(figsize=(7, 5))
    ax.bar(order, [counts[label] for label in order],
           color=["#54A24B", "#F58518", "#E45756"][: len(order)])
    ax.set_ylabel("Developer-days")
    ax.set_title("Activity-load intensity (proxy indicator)")
    save(fig, "04_activity_load_intensity.png")


if __name__ == "__main__":
    event_type_chart()
    daily_trend_chart()
    top_developers_chart()
    load_intensity_chart()
    print("All charts created.")
