"""
Task 1 – Data Collection for TrendPulse

This script fetches trending stories from Hacker News,
categorizes them, and saves them into a JSON file.
"""

import requests
import json
import os
import time
from datetime import datetime

TOP_STORIES_URL = "https://hacker-news.firebaseio.com/v0/topstories.json"
ITEM_URL = "https://hacker-news.firebaseio.com/v0/item/{}.json"
HEADERS = {"User-Agent": "TrendPulse/1.0"}

CATEGORIES = {
    "technology": ["ai", "software", "tech", "code", "computer", "data", "cloud", "api", "gpu", "llm"],
    "worldnews": ["war", "government", "country", "president", "election", "climate", "attack", "global"],
    "sports": ["nfl", "nba", "fifa", "sport", "game", "team", "player", "league", "championship"],
    "science": ["research", "study", "space", "physics", "biology", "discovery", "nasa", "genome"],
    "entertainment": ["movie", "film", "music", "netflix", "game", "book", "show", "award", "streaming"]
}

MAX_PER_CATEGORY = 25


def assign_category(title):
    if not title:
        return None
    title = title.lower()
    for category, keywords in CATEGORIES.items():
        for keyword in keywords:
            if keyword in title:
                return category
    return None


def main():
    os.makedirs("data", exist_ok=True)

    story_ids = requests.get(TOP_STORIES_URL, headers=HEADERS).json()[:500]

    stories = []
    category_count = {k: 0 for k in CATEGORIES}
    collected_at = datetime.now().isoformat()

    for category in CATEGORIES:
        for story_id in story_ids:
            if category_count[category] >= MAX_PER_CATEGORY:
                break

            try:
                story = requests.get(ITEM_URL.format(story_id), headers=HEADERS, timeout=10).json()
            except Exception:
                continue

            assigned = assign_category(story.get("title", ""))
            if assigned != category:
                continue

            stories.append({
                "post_id": story.get("id"),
                "title": story.get("title"),
                "category": category,
                "score": story.get("score", 0),
                "num_comments": story.get("descendants", 0),
                "author": story.get("by"),
                "collected_at": collected_at
            })

            category_count[category] += 1

        time.sleep(2)

    filename = f"data/trends_{datetime.now().strftime('%Y%m%d')}.json"
    with open(filename, "w", encoding="utf-8") as f:
        json.dump(stories, f, indent=2)

    print(f"Collected {len(stories)} stories. Saved to {filename}")


if __name__ == "__main__":
    main()
