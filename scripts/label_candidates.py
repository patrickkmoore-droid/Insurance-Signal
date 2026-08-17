import csv
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent.parent
INPUT_FILE = PROJECT_ROOT / "data" / "candidate_posts.csv"
OUTPUT_FILE = PROJECT_ROOT / "evaluation" / "human_labels.csv"

with open(INPUT_FILE, newline="", encoding="utf-8") as file:
    posts = list(csv.DictReader(file))

existing = {}

if OUTPUT_FILE.exists():
    with open(OUTPUT_FILE, newline="", encoding="utf-8") as file:
        for row in csv.DictReader(file):
            existing[row["post_id"]] = row

fieldnames = [
    "post_id",
    "is_consumer_complaint",
    "texas_relevance",
    "carrier",
    "insurance_type",
    "primary_issue",
    "secondary_issues",
    "potential_relevance",
    "notes"
]

labels = list(existing.values())

for post in posts:

    post_id = post["post_id"]

    if post_id in existing:
        continue

    print("\n" + "=" * 80)
    print(f"{post_id} | r/{post['subreddit']}")
    print("=" * 80)
    print(post["text"])
    print("\nEnter your human judgment.")

    row = {
        "post_id": post_id,
        "is_consumer_complaint": input("Consumer complaint? [Yes/No]: ").strip(),
        "texas_relevance": input("Texas relevance? [Yes/No/Unknown]: ").strip(),
        "carrier": input("Carrier [Unknown if not stated]: ").strip(),
        "insurance_type": input("Insurance type: ").strip(),
        "primary_issue": input("Primary issue: ").strip(),
        "secondary_issues": input("Secondary issues [semicolon separated or blank]: ").strip(),
        "potential_relevance": input("Potential relevance [High/Medium/Low/Unknown]: ").strip(),
        "notes": input("Notes [optional]: ").strip()
    }

    labels.append(row)

    with open(OUTPUT_FILE, "w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(labels)

    print(f"\nSaved {post_id}.")

print("\nAll candidate posts have human labels.")