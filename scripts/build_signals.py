import csv
from collections import Counter
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent.parent

ALIASES_FILE = PROJECT_ROOT / "taxonomy" / "carrier_aliases.csv"
AI_FILE = PROJECT_ROOT / "outputs" / "ai_classifications.csv"
OUTPUT_FILE = PROJECT_ROOT / "outputs" / "signal_summary.csv"

with open(ALIASES_FILE, newline="", encoding="utf-8-sig") as file:
    alias_rows = list(csv.DictReader(file))

carrier_aliases = {
    row["alias"].strip().lower(): row["canonical_carrier"].strip()
    for row in alias_rows
}

def normalize_carrier(value):
    value = value.strip()

    if not value or value.lower() == "unknown":
        return "Unknown"

    return carrier_aliases.get(value.lower(), value)


with open(AI_FILE, newline="", encoding="utf-8-sig") as file:
    posts = list(csv.DictReader(file))


# Keep posts that are potentially useful regulatory signals.
relevant_posts = [
    post for post in posts
    if post["is_consumer_complaint"].lower() == "yes"
    and post["texas_relevance"].lower() == "yes"
    and post["potential_relevance"].lower() in {"high", "medium"}
]


signal_counts = Counter()

for post in relevant_posts:

    carrier = normalize_carrier(post["carrier"])
    issue = post["primary_issue"].strip()

    signal_counts[(carrier, issue)] += 1


rows = []

for (carrier, issue), count in signal_counts.most_common():

    rows.append({
        "carrier": carrier,
        "primary_issue": issue,
        "post_count": count
    })


with open(OUTPUT_FILE, "w", newline="", encoding="utf-8") as file:

    writer = csv.DictWriter(
        file,
        fieldnames=[
            "carrier",
            "primary_issue",
            "post_count"
        ]
    )

    writer.writeheader()
    writer.writerows(rows)


print("\nINSURANCE SIGNAL")
print("EARLY-WARNING SIGNAL SUMMARY")
print("=" * 70)

print(f"Total posts analyzed: {len(posts)}")
print(f"Texas regulatory-signal posts: {len(relevant_posts)}")
print()

print(f"{'CARRIER':<32} {'ISSUE':<28} COUNT")
print("-" * 70)

for row in rows:

    print(
        f"{row['carrier']:<32} "
        f"{row['primary_issue']:<28} "
        f"{row['post_count']}"
    )

print(f"\nSaved to: {OUTPUT_FILE}")