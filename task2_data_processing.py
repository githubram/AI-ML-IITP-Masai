"""
Task 2 – Data Cleaning & CSV Export for TrendPulse

This script loads the JSON output from Task 1, cleans the data using Pandas,
and saves a tidy CSV file for further analysis.
"""

import pandas as pd
import os

# -------------------------------
# Configuration
# -------------------------------

DATA_DIR = "data"
INPUT_FILE = None  # will auto-detect trends_YYYYMMDD.json
OUTPUT_FILE = "data/trends_clean.csv"

# -------------------------------
# Helper: find latest JSON file
# -------------------------------

def find_latest_json_file():
    files = [f for f in os.listdir(DATA_DIR) if f.startswith("trends_") and f.endswith(".json")]
    files.sort(reverse=True)
    return os.path.join(DATA_DIR, files[0]) if files else None


# -------------------------------
# Main Processing Logic
# -------------------------------

def main():
    global INPUT_FILE

    INPUT_FILE = find_latest_json_file()

    if not INPUT_FILE:
        print("No trends JSON file found in data/ folder")
        return

    # 1. Load JSON
    df = pd.read_json(INPUT_FILE)
    print(f"Loaded {len(df)} stories from {INPUT_FILE}")

    # 2. Remove duplicate post_id
    before = len(df)
    df = df.drop_duplicates(subset="post_id")
    print(f"After removing duplicates: {len(df)} (removed {before - len(df)})")

    # 3. Drop rows with missing critical fields
    before = len(df)
    df = df.dropna(subset=["post_id", "title", "score"])
    print(f"After removing nulls: {len(df)} (removed {before - len(df)})")

    # 4. Fix data types
    df["score"] = df["score"].astype(int)
    df["num_comments"] = df["num_comments"].fillna(0).astype(int)

    # 5. Remove low-quality stories
    before = len(df)
    df = df[df["score"] >= 5]
    print(f"After removing low scores: {len(df)} (removed {before - len(df)})")

    # 6. Clean whitespace from titles
    df["title"] = df["title"].str.strip()

    # 7. Save cleaned CSV
    df.to_csv(OUTPUT_FILE, index=False)
    print(f"
Saved {len(df)} rows to {OUTPUT_FILE}")

    # 8. Summary by category
    print("
Stories per category:")
    summary = df["category"].value_counts()
    for category, count in summary.items():
        print(f"  {category:<15} {count}")


if __name__ == "__main__":
    main()
