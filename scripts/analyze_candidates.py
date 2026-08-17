import csv
from pathlib import Path

from classify_posts import classify_post

PROJECT_ROOT = Path(__file__).resolve().parent.parent
CANDIDATE_FILE = PROJECT_ROOT / "data" / "candidate_posts.csv"

with open(CANDIDATE_FILE, newline="", encoding="utf-8") as file:
    reader = csv.DictReader(file)
    posts = list(reader)

print(f"\nAnalyzing {len(posts)} candidate posts...")

for number, post in enumerate(posts, start=1):

    classification = classify_post(
        post["title"],
        post["text"]
    )

    print("\n" + "=" * 60)
    print(f"POST {number}: {post['title']}")
    print("=" * 60)

    print(f"Subreddit:       {post['subreddit']}")
    print(f"Insurance type:  {classification['insurance_type'] or 'NOT DETECTED'}")
    print(
        f"Issue:           "
        f"{classification['issue_category'] or 'NOT DETECTED'} / "
        f"{classification['issue_subcategory'] or 'NOT DETECTED'}"
    )
    print(f"Texas relevant:  {classification['texas_relevance'] or 'NOT DETECTED'}")
    print(f"Texas location:  {classification['texas_location'] or 'NOT DETECTED'}")