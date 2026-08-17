import csv
import re
from datetime import datetime, timedelta
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent.parent

TEXT_FILE = PROJECT_ROOT / "data" / "candidate_posts.txt"
CSV_FILE = PROJECT_ROOT / "data" / "candidate_posts.csv"

# Date this prototype dataset was collected.
COLLECTION_DATE = datetime(2026, 8, 15)


def relative_age_to_date(age_text):
    match = re.search(r"(\d+)\s*(d|mo|y)\s*ago", age_text.lower())

    if not match:
        return ""

    amount = int(match.group(1))
    unit = match.group(2)

    if unit == "d":
        date = COLLECTION_DATE - timedelta(days=amount)

    elif unit == "mo":
        # Approximation is sufficient for our prototype.
        date = COLLECTION_DATE - timedelta(days=amount * 30)

    elif unit == "y":
        date = COLLECTION_DATE - timedelta(days=amount * 365)

    else:
        return ""

    return date.strftime("%Y-%m-%d")


# Read original pasted Reddit posts.
text = TEXT_FILE.read_text(encoding="utf-8")

blocks = text.split("===== NEXT POST =====")

dates = []

for block in blocks:
    date = relative_age_to_date(block)
    dates.append(date)


# Read parsed candidate data.
with open(CSV_FILE, newline="", encoding="utf-8-sig") as file:
    rows = list(csv.DictReader(file))

fieldnames = list(rows[0].keys())

print("\nDATES FOUND")
print("=" * 40)

for i, row in enumerate(rows):

    if i < len(dates):
        row["date_posted"] = dates[i]

    print(
        f"{row['post_id']}: "
        f"{row['date_posted'] or 'NOT FOUND'}"
    )


# Save updated candidate data.
with open(CSV_FILE, "w", newline="", encoding="utf-8") as file:

    writer = csv.DictWriter(
        file,
        fieldnames=fieldnames
    )

    writer.writeheader()
    writer.writerows(rows)


print(f"\nUpdated: {CSV_FILE}")