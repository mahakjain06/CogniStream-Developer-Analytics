
import json
from pathlib import Path

import pandas as pd


# Project directory
PROJECT_ROOT = Path(__file__).resolve().parent.parent

INPUT_FILE = PROJECT_ROOT / "data" / "processed" / "developer_activity.csv"
OUTPUT_DIR = PROJECT_ROOT / "data" / "processed"

CLEAN_FILE = OUTPUT_DIR / "cleaned_developer_activity.csv"
REPORT_FILE = OUTPUT_DIR / "data_quality_report.json"


def load_data():
    """Load the collected developer activity dataset."""

    if not INPUT_FILE.exists():
        raise FileNotFoundError(
            f"Dataset not found: {INPUT_FILE}"
        )

    return pd.read_csv(INPUT_FILE)


def clean_data(df):
    """Clean and validate developer activity records."""

    initial_rows = len(df)

    # Remove duplicate event records
    df = df.drop_duplicates(subset=["event_id"]).copy()

    # Convert timestamps into proper datetime values
    df["created_at"] = pd.to_datetime(
        df["created_at"],
        errors="coerce",
        utc=True
    )

    # Convert numeric columns
    numeric_columns = [
        "commit_count",
        "distinct_commit_count"
    ]

    for column in numeric_columns:
        df[column] = pd.to_numeric(
            df[column],
            errors="coerce"
        )

    # Identify records missing essential information
    required_columns = [
        "event_id",
        "developer_id",
        "event_type",
        "created_at"
    ]

    missing_required = df[required_columns].isna().any(axis=1)

    invalid_required_rows = int(missing_required.sum())

    # Remove records that cannot support activity analysis
    df = df.loc[~missing_required].copy()

    # Flag invalid negative commit counts
    invalid_commit_rows = (
        (df["commit_count"] < 0)
        | (df["distinct_commit_count"] < 0)
    )

    invalid_commit_rows = invalid_commit_rows.fillna(False)

    invalid_commit_count = int(invalid_commit_rows.sum())

    df = df.loc[~invalid_commit_rows].copy()

    # Recalculate time-based features from the timestamp
    df["activity_date"] = df["created_at"].dt.strftime("%Y-%m-%d")
    df["activity_hour"] = df["created_at"].dt.hour

    df.reset_index(drop=True, inplace=True)

    quality_report = {
        "initial_records": initial_rows,
        "duplicate_records_removed": initial_rows - len(
            pd.read_csv(INPUT_FILE).drop_duplicates(subset=["event_id"])
        ),
        "invalid_required_records_removed": invalid_required_rows,
        "invalid_commit_records_removed": invalid_commit_count,
        "final_records": len(df),
        "removed_records": initial_rows - len(df),
        "missing_values_after_cleaning": {
            column: int(count)
            for column, count in df.isna().sum().items()
        }
    }

    return df, quality_report


def main():
    print("Starting CogniStream data cleaning...")

    try:
        df = load_data()

        print(f"\nOriginal dataset shape: {df.shape}")

        cleaned_df, report = clean_data(df)

        # Save cleaned dataset
        cleaned_df.to_csv(CLEAN_FILE, index=False)

        # Save data quality report
        with open(REPORT_FILE, "w", encoding="utf-8") as file:
            json.dump(report, file, indent=4)

        print("\nData cleaning completed!")
        print(f"Original records: {report['initial_records']}")
        print(f"Clean records: {report['final_records']}")
        print(f"Removed records: {report['removed_records']}")

        print("\nData quality report:")
        print(json.dumps(report, indent=4))

        print(f"\nClean dataset saved: {CLEAN_FILE}")
        print(f"Quality report saved: {REPORT_FILE}")

    except (FileNotFoundError, ValueError, KeyError) as error:
        print(f"Data cleaning error: {error}")


if __name__ == "__main__":
    main()
