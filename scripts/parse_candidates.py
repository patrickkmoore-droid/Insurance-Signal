import csv
import re
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent.parent
INPUT_FILE = PROJECT_ROOT / "data" / "candidate_posts.txt"
OUTPUT_FILE = PROJECT_ROOT / "data" / "candidate_posts.csv"

raw_text = INPUT_FILE.read_text(encoding="utf-8")

posts = [
    post.strip()
    for post in raw_text.split("===== NEXT POST =====")
    if post.strip()
]

rows = []

for number, post in enumerate(posts, start=1):

    # Find Reddit URL
    url_match = re.search(r"https://www\.reddit\.com/[^\s]+", post)
    url = url_match.group(0) if url_match else ""

    # Get subreddit from URL
    subreddit_match = re.search(r"reddit\.com/r/([^/]+)", url)
    subreddit = subreddit_match.group(1) if subreddit_match else ""

    rows.append({
        "post_id": f"CAND{number:03}",
        "date_posted": "",
        "subreddit": subreddit,
        "title": "",
        "text": post,
        "url": url,
        "author": ""
    })

fieldnames = [
    "post_id",
    "date_posted",
    "subreddit",
    "title",
    "text",
    "url",
    "author"
]

with open(OUTPUT_FILE, "w", newline="", encoding="utf-8") as file:
    writer = csv.DictWriter(file, fieldnames=fieldnames)
    writer.writeheader()
    writer.writerows(rows)

print(f"Successfully parsed {len(rows)} candidate posts.")
print(f"Created: {OUTPUT_FILE}")

for row in rows:
    print(f"{row['post_id']} -> r/{row['subreddit']}")