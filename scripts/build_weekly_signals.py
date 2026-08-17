import csv
from collections import Counter
from datetime import datetime, timedelta
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent.parent

POSTS_FILE = PROJECT_ROOT / "data" / "candidate_posts.csv"
AI_FILE = PROJECT_ROOT / "outputs" / "ai_classifications.csv"
ALIASES_FILE = PROJECT_ROOT / "taxonomy" / "carrier_aliases.csv"
OUTPUT_FILE = PROJECT_ROOT / "outputs" / "weekly_signals.csv"


def load_csv(path):
    with open(path, newline="", encoding="utf-8-sig") as file:
        return list(csv.DictReader(file))


# Load carrier aliases.
alias_rows = load_csv(ALIASES_FILE)

carrier_aliases = {
    row["alias"].strip().lower(): row["canonical_carrier"].strip()
    for row in alias_rows
}


def normalize_carrier(value):
    value = value.strip()

    if not value or value.lower() == "unknown":
        return "Unknown"

    return carrier_aliases.get(value.lower(), value)


def week_start(date_string):
    date = datetime.strptime(date_string, "%Y-%m-%d").date()
    return date - timedelta(days=date.weekday())


posts = load_csv(POSTS_FILE)
ai_rows = load_csv(AI_FILE)

posts_by_id = {
    row["post_id"]: row
    for row in posts
}

weekly_counts = Counter()

included_posts = 0

for ai in ai_rows:

    post_id = ai["post_id"]

    if post_id not in posts_by_id:
        continue

    post = posts_by_id[post_id]

    # Only include useful regulatory-signal posts.
    if ai["is_consumer_complaint"].strip().lower() != "yes":
        continue

    if ai["texas_relevance"].strip().lower() != "yes":
        continue

    if ai["potential_relevance"].strip().lower() not in {"high", "medium"}:
        continue

    date_posted = post["date_posted"].strip()

    if not date_posted:
        continue

    carrier = normalize_carrier(ai["carrier"])
    issue = ai["primary_issue"].strip()
    week = week_start(date_posted)

    weekly_counts[(week, carrier, issue)] += 1
    included_posts += 1


rows = []

for (week, carrier, issue), count in sorted(weekly_counts.items()):

    rows.append({
        "week_start": week.isoformat(),
        "carrier": carrier,
        "primary_issue": issue,
        "post_count": count,
    })


with open(OUTPUT_FILE, "w", newline="", encoding="utf-8") as file:

    writer = csv.DictWriter(
        file,
        fieldnames=[
            "week_start",
            "carrier",
            "primary_issue",
            "post_count",
        ],
    )

    writer.writeheader()
    writer.writerows(rows)


print("\nINSURANCE SIGNAL")
print("WEEKLY SIGNAL TIME SERIES")
print("=" * 80)

print(f"AI-classified posts: {len(ai_rows)}")
print(f"Signal posts included: {included_posts}")
print(f"Weekly carrier/issue observations: {len(rows)}")
print()

print(f"{'WEEK':<12} {'CARRIER':<30} {'ISSUE':<30} COUNT")
print("-" * 80)

for row in rows:
    print(
        f"{row['week_start']:<12} "
        f"{row['carrier']:<30} "
        f"{row['primary_issue']:<30} "
        f"{row['post_count']}"
    )

print(f"\nSaved to: {OUTPUT_FILE}")