"""
Task 3 – Analysis with Pandas & NumPy for TrendPulse

This script loads the cleaned CSV from Task 2, explores the data,
performs statistical analysis using NumPy, adds new derived columns,
and saves the analysed data for Task 4 visualization.
"""

import pandas as pd
import numpy as np
import os

# -------------------------------
# Configuration
# -------------------------------

INPUT_CSV = "data/trends_clean.csv"
OUTPUT_CSV = "data/trends_analysed.csv"


# -------------------------------
# Main Analysis Logic
# -------------------------------

def main():
    if not os.path.exists(INPUT_CSV):
        print(f"Input file not found: {INPUT_CSV}")
        return

    # 1. Load data
    df = pd.read_csv(INPUT_CSV)
    print(f"Loaded data: {df.shape}")

    # Explore dataset
    print("
First 5 rows:")
    print(df.head())

    # Basic averages using Pandas
    avg_score = df["score"].mean()
    avg_comments = df["num_comments"].mean()

    print(f"
Average score   : {avg_score:,.0f}")
    print(f"Average comments: {avg_comments:,.0f}")

    # -------------------------------
    # 2. NumPy-based statistics
    # -------------------------------

    scores = df["score"].to_numpy()
    comments = df["num_comments"].to_numpy()

    mean_score = np.mean(scores)
    median_score = np.median(scores)
    std_score = np.std(scores)
    max_score = np.max(scores)
    min_score = np.min(scores)

    print("
--- NumPy Stats ---")
    print(f"Mean score   : {mean_score:,.0f}")
    print(f"Median score : {median_score:,.0f}")
    print(f"Std deviation: {std_score:,.0f}")
    print(f"Max score    : {max_score:,.0f}")
    print(f"Min score    : {min_score}")

    # Category with most stories
    category_counts = df["category"].value_counts()
    top_category = category_counts.idxmax()
    top_category_count = category_counts.max()

    print(f"
Most stories in: {top_category} ({top_category_count} stories)")

    # Story with the most comments
    most_commented_idx = np.argmax(comments)
    most_commented_title = df.iloc[most_commented_idx]["title"]
    most_commented_count = df.iloc[most_commented_idx]["num_comments"]

    print(
        f"
Most commented story: "{most_commented_title}""
        f"  — {most_commented_count:,} comments"
    )

    # -------------------------------
    # 3. Add new columns
    # -------------------------------

    # Engagement = comments per upvote (score + 1 avoids divide-by-zero)
    df["engagement"] = df["num_comments"] / (df["score"] + 1)

    # Popularity flag based on average score
    df["is_popular"] = df["score"] > avg_score

    # -------------------------------
    # 4. Save analysed data
    # -------------------------------

    df.to_csv(OUTPUT_CSV, index=False)
    print(f"
Saved to {OUTPUT_CSV}")


if __name__ == "__main__":
    main()
