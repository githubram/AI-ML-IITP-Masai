"""
Task 4 – Visualizations for TrendPulse

This script loads the analysed CSV data and generates:
1. Top 10 stories by score (horizontal bar chart)
2. Stories per category (bar chart)
3. Score vs comments (scatter plot)
4. A combined dashboard with all charts

All charts are saved as PNG files in the outputs/ folder.
"""

import pandas as pd
import matplotlib.pyplot as plt
import os

# -------------------------------
# Configuration
# -------------------------------

INPUT_FILE = "data/trends_analysed.csv"
OUTPUT_DIR = "outputs"

# -------------------------------
# Helper Functions
# -------------------------------

def shorten_title(title, max_len=50):
    """Shorten long titles for better chart readability."""
    if len(title) <= max_len:
        return title
    return title[:max_len] + "..."

# -------------------------------
# Main Visualization Logic
# -------------------------------

def main():
    # Ensure output directory exists
    os.makedirs(OUTPUT_DIR, exist_ok=True)

    # 1. Load analysed CSV
    df = pd.read_csv(INPUT_FILE)

    # -------------------------------
    # Chart 1: Top 10 Stories by Score
    # -------------------------------

    top10 = df.sort_values(by="score", ascending=False).head(10)
    top10_titles = top10["title"].apply(shorten_title)

    plt.figure(figsize=(10, 6))
    plt.barh(top10_titles, top10["score"])
    plt.xlabel("Score")
    plt.ylabel("Story Title")
    plt.title("Top 10 Stories by Score")
    plt.gca().invert_yaxis()
    plt.tight_layout()
    plt.savefig(f"{OUTPUT_DIR}/chart1_top_stories.png")
    plt.show()

    # -------------------------------
    # Chart 2: Stories per Category
    # -------------------------------

    category_counts = df["category"].value_counts()

    plt.figure(figsize=(8, 6))
    plt.bar(category_counts.index, category_counts.values)
    plt.xlabel("Category")
    plt.ylabel("Number of Stories")
    plt.title("Stories per Category")
    plt.tight_layout()
    plt.savefig(f"{OUTPUT_DIR}/chart2_categories.png")
    plt.show()

    # -------------------------------
    # Chart 3: Score vs Comments Scatter
    # -------------------------------

    popular = df[df["is_popular"] == True]
    non_popular = df[df["is_popular"] == False]

    plt.figure(figsize=(8, 6))
    plt.scatter(non_popular["score"], non_popular["num_comments"], label="Not Popular")
    plt.scatter(popular["score"], popular["num_comments"], label="Popular")
    plt.xlabel("Score")
    plt.ylabel("Number of Comments")
    plt.title("Score vs Comments")
    plt.legend()
    plt.tight_layout()
    plt.savefig(f"{OUTPUT_DIR}/chart3_scatter.png")
    plt.show()

    # -------------------------------
    # Bonus: Combined Dashboard
    # -------------------------------

    fig, axes = plt.subplots(1, 3, figsize=(18, 5))
    fig.suptitle("TrendPulse Dashboard")

    # Dashboard Chart 1
    axes[0].barh(top10_titles, top10["score"])
    axes[0].set_title("Top 10 Stories")
    axes[0].set_xlabel("Score")
    axes[0].invert_yaxis()

    # Dashboard Chart 2
    axes[1].bar(category_counts.index, category_counts.values)
    axes[1].set_title("Stories per Category")
    axes[1].set_xlabel("Category")
    axes[1].set_ylabel("Count")

    # Dashboard Chart 3
    axes[2].scatter(non_popular["score"], non_popular["num_comments"], label="Not Popular")
    axes[2].scatter(popular["score"], popular["num_comments"], label="Popular")
    axes[2].set_title("Score vs Comments")
    axes[2].set_xlabel("Score")
    axes[2].set_ylabel("Comments")
    axes[2].legend()

    plt.tight_layout(rect=[0, 0, 1, 0.95])
    plt.savefig(f"{OUTPUT_DIR}/dashboard.png")
    plt.show()


if __name__ == "__main__":
    main()
