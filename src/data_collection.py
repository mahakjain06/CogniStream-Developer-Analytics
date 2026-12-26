
import hashlib
import json
from pathlib import Path

import pandas as pd
import requests


# Project paths
PROJECT_ROOT = Path(__file__).resolve().parent.parent
RAW_DIR = PROJECT_ROOT / "data" / "raw"
PROCESSED_DIR = PROJECT_ROOT / "data" / "processed"

RAW_DIR.mkdir(parents=True, exist_ok=True)
PROCESSED_DIR.mkdir(parents=True, exist_ok=True)


# Public GitHub repository
OWNER = "pandas-dev"
REPO = "pandas"

API_URL = f"https://api.github.com/repos/{OWNER}/{REPO}/events"

HEADERS = {
    "Accept": "application/vnd.github+json",
    "User-Agent": "CogniStream-Analytics-Project"
}


def collect_github_events():
    """Collect up to 300 recent public repository events."""

    all_events = []

    for page in range(1, 4):
        params = {
            "per_page": 100,
            "page": page
        }

        response = requests.get(
            API_URL,
            headers=HEADERS,
            params=params,
            timeout=30
        )

        response.raise_for_status()
        events = response.json()

        if not events:
            break

        all_events.extend(events)

    return all_events


def process_events(events):
    """Convert raw GitHub events into an analysis-ready DataFrame."""

    records = []

    for event in events:
        actor = event.get("actor") or {}
        payload = event.get("payload") or {}

        username = actor.get("login", "unknown")

        # Replace public usernames with anonymous identifiers
        developer_id = hashlib.sha256(
            username.encode("utf-8")
        ).hexdigest()[:12]

        records.append({
            "event_id": event.get("id"),
            "developer_id": developer_id,
            "event_type": event.get("type"),
            "repository": (event.get("repo") or {}).get("name"),
            "created_at": event.get("created_at"),
            "action": payload.get("action"),
            "commit_count": payload.get("size", 0),
            "distinct_commit_count": payload.get("distinct_size", 0)
        })

    df = pd.DataFrame(records)

    if not df.empty:
        df["created_at"] = pd.to_datetime(
            df["created_at"],
            errors="coerce",
            utc=True
        )

        df["activity_date"] = df["created_at"].dt.date
        df["activity_hour"] = df["created_at"].dt.hour

    return df


def main():
    print("Starting CogniStream data collection...")

    try:
        events = collect_github_events()

        if not events:
            print("No events received from GitHub.")
            return

        # Save original API response locally
        raw_file = RAW_DIR / "github_events.json"

        with open(raw_file, "w", encoding="utf-8") as file:
            json.dump(events, file, indent=4)

        df = process_events(events)

        # Save analysis-ready data
        processed_file = (
            PROCESSED_DIR / "developer_activity.csv"
        )

        df.to_csv(processed_file, index=False)

        print("\nData collection completed!")
        print(f"Total events collected: {len(df)}")
        print(f"Unique developers: {df['developer_id'].nunique()}")
        print(f"Raw data saved: {raw_file}")
        print(f"Processed data saved: {processed_file}")

        print("\nDataset preview:")
        print(df.head())

    except requests.exceptions.RequestException as error:
        print(f"GitHub API connection error: {error}")

    except (ValueError, KeyError) as error:
        print(f"Data processing error: {error}")


if __name__ == "__main__":
    main()
