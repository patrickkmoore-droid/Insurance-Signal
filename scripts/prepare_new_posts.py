import csv
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent.parent

HISTORY_FILE = PROJECT_ROOT / "data" / "reddit_history.csv"
PROCESSED_FILE = PROJECT_ROOT / "data" / "processed_reddit_ids.csv"
OUTPUT_FILE = PROJECT_ROOT / "data" / "new_posts_for_ai.csv"


def load_csv(path):
    if not path.exists():
        return []

    with open(path, newline="", encoding="utf-8-sig") as file:
        return list(csv.DictReader(file))


history = load_csv(HISTORY_FILE)
processed_rows = load_csv(PROCESSED_FILE)

processed_ids = {
    row["reddit_id"].strip()
    for row in processed_rows
    if row.get("reddit_id", "").strip()
}

new_posts = [
    post for post in history
    if post.get("reddit_id", "").strip()
    and post["reddit_id"].strip() not in processed_ids
]

FIELDS = [
    "reddit_id",
    "date_posted",
    "subreddit",
    "title",
    "text",
    "url",
    "author",
]

with open(OUTPUT_FILE, "w", newline="", encoding="utf-8-sig") as file:
    writer = csv.DictWriter(file, fieldnames=FIELDS)
    writer.writeheader()

    for post in new_posts:
        writer.writerow({
            field: post.get(field, "")
            for field in FIELDS
        })


print("\nINSURANCE SIGNAL")
print("NEW POSTS FOR AI")
print("=" * 60)

print(f"Posts in history: {len(history)}")
print(f"Previously processed: {len(processed_ids)}")
print(f"New posts awaiting AI classification: {len(new_posts)}")

for post in new_posts:
    print(
        f"  {post['reddit_id']} | "
        f"r/{post['subreddit']} | "
        f"{post['title']}"
    )

print()
print(f"Saved to: {OUTPUT_FILE}")