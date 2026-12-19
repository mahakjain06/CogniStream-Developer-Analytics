
import pandas as pd
import json
from pathlib import Path

# Project directories
PROJECT_ROOT = Path(__file__).resolve().parents[1]
INPUT_FILE = PROJECT_ROOT / "data" / "processed" / "cleaned_developer_activity.csv"
REPORT_DIR = PROJECT_ROOT / "reports"

REPORT_DIR.mkdir(parents=True, exist_ok=True)


def analyze_developer_activity():

    print("Starting CogniStream Developer Analytics...")

    # Load cleaned developer activity data
    df = pd.read_csv(INPUT_FILE)

    # Convert timestamp into datetime format
    df["created_at"] = pd.to_datetime(df["created_at"], utc=True)
    df["activity_date"] = pd.to_datetime(df["activity_date"])

    # 1. Developer-wise activity summary
    developer_summary = df.groupby("developer_id").agg(
        total_events=("event_id", "count"),
        active_days=("activity_date", "nunique"),
        repositories=("repository", "nunique"),
        event_types=("event_type", "nunique"),
        total_commits=("commit_count", "sum"),
        distinct_commits=("distinct_commit_count", "sum")
    ).reset_index()

    developer_summary["events_per_active_day"] = (
        developer_summary["total_events"] /
        developer_summary["active_days"].clip(lower=1)
    ).round(2)

    developer_summary.to_csv(
        REPORT_DIR / "developer_activity_summary.csv", index=False
    )

    # 2. Daily activity trends
    daily_trends = df.groupby("activity_date").agg(
        total_events=("event_id", "count"),
        active_developers=("developer_id", "nunique"),
        active_repositories=("repository", "nunique")
    ).reset_index()

    daily_trends.to_csv(
        REPORT_DIR / "daily_activity_trends.csv", index=False
    )

    # 3. Event type distribution
    event_distribution = df["event_type"].value_counts().reset_index()
    event_distribution.columns = ["event_type", "event_count"]

    event_distribution["percentage"] = (
        event_distribution["event_count"] /
        len(df) * 100
    ).round(2)

    event_distribution.to_csv(
        REPORT_DIR / "event_type_distribution.csv", index=False
    )

    # 4. Daily cognitive-load proxy indicators
    cognitive_load = df.groupby(
        ["developer_id", "activity_date"]
    ).agg(
        total_events=("event_id", "count"),
        repositories_used=("repository", "nunique"),
        event_type_diversity=("event_type", "nunique"),
        active_hours=("activity_hour", "nunique")
    ).reset_index()

    # Percentile-based activity indicators
    event_score = cognitive_load["total_events"].rank(pct=True)
    repository_score = cognitive_load["repositories_used"].rank(pct=True)
    diversity_score = cognitive_load["event_type_diversity"].rank(pct=True)

    cognitive_load["activity_load_score"] = (
        0.5 * event_score +
        0.3 * repository_score +
        0.2 * diversity_score
    ).mul(100).round(2)

    cognitive_load["activity_intensity"] = pd.cut(
        cognitive_load["activity_load_score"],
        bins=[-1, 33, 67, 100],
        labels=["Low", "Moderate", "High"]
    )

    cognitive_load.to_csv(
        REPORT_DIR / "cognitive_load_indicators.csv", index=False
    )

    # Summary report
    summary = {
        "total_events": int(len(df)),
        "unique_developers": int(df["developer_id"].nunique()),
        "unique_repositories": int(df["repository"].nunique()),
        "event_types": int(df["event_type"].nunique()),
        "analysis_status": "Completed"
    }

    with open(REPORT_DIR / "analysis_summary.json", "w") as file:
        json.dump(summary, file, indent=4)

    print("\nDeveloper Analytics Completed!")
    print("--------------------------------")
    print(f"Total events: {summary['total_events']}")
    print(f"Unique developers: {summary['unique_developers']}")
    print(f"Repositories: {summary['unique_repositories']}")
    print(f"Event types: {summary['event_types']}")
    print(f"\nReports saved in: {REPORT_DIR}")


if __name__ == "__main__":
    analyze_developer_activity()
