import csv
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent.parent

COLLECTED_FILE = PROJECT_ROOT / "data" / "reddit_collected.csv"
HISTORY_FILE = PROJECT_ROOT / "data" / "reddit_history.csv"

FIELDS = [
    "reddit_id",
    "date_posted",
    "subreddit",
    "title",
    "text",
    "url",
    "author",
]


def load_csv(path):
    if not path.exists():
        return []

    with open(path, newline="", encoding="utf-8-sig") as file:
        return list(csv.DictReader(file))


def save_csv(path, rows):
    with open(path, "w", newline="", encoding="utf-8-sig") as file:
        writer = csv.DictWriter(file, fieldnames=FIELDS)
        writer.writeheader()
        writer.writerows(rows)


def main():
    collected = load_csv(COLLECTED_FILE)
    history = load_csv(HISTORY_FILE)

    print("\nINSURANCE SIGNAL")
    print("POST HISTORY / DEDUPLICATION")
    print("=" * 60)

    print(f"Previously stored posts: {len(history)}")
    print(f"Posts collected this run: {len(collected)}")

    existing_ids = {
        row["reddit_id"].strip()
        for row in history
        if row.get("reddit_id", "").strip()
    }

    new_posts = []

    for post in collected:
        reddit_id = post.get("reddit_id", "").strip()

        if not reddit_id:
            continue

        if reddit_id in existing_ids:
            continue

        new_posts.append({
            field: post.get(field, "")
            for field in FIELDS
        })

        existing_ids.add(reddit_id)

    updated_history = history + new_posts
    save_csv(HISTORY_FILE, updated_history)

    print(f"New unique posts: {len(new_posts)}")
    print(f"Total stored posts: {len(updated_history)}")
    print()
    print(f"Saved to: {HISTORY_FILE}")


if __name__ == "__main__":
    main()