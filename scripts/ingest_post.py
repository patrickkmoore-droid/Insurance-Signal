import csv
from pathlib import Path
from datetime import datetime

PROJECT_ROOT = Path(__file__).resolve().parent.parent
DATA_FILE = PROJECT_ROOT / "data" / "reddit_posts.csv"


def add_post(post_id, date_posted, subreddit, title, text, url, author=""):
    """Add one raw social-media post to the Insurance Signal dataset."""

    new_post = {
        "post_id": post_id,
        "date_collected": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        "date_posted": date_posted,
        "subreddit": subreddit,
        "title": title,
        "text": text,
        "url": url,
        "author": author,

        # These fields will eventually be populated by our AI.
        "carrier": "",
        "insurance_type": "",
        "issue_category": "",
        "issue_subcategory": "",
        "texas_relevance": "",
        "texas_location": "",
        "regulatory_relevance": "",
        "potential_assistance": "",
        "severity": "",
        "sentiment": "",
        "summary": "",
        "ai_confidence": ""
    }

    with open(DATA_FILE, "a", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=new_post.keys())
        writer.writerow(new_post)

    print(f"Added post {post_id}")


if __name__ == "__main__":
    add_post(
        post_id="TEST001",
        date_posted="2026-08-15",
        subreddit="Insurance",
        title="Insurance company won't renew my homeowners policy",
        text="I live in Austin and my insurance company says they won't renew my homeowners policy because of my roof.",
        url="https://example.com/test",
        author="test_user"
    )