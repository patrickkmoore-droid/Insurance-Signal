import csv
import os
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent.parent

SEARCH_FILE = PROJECT_ROOT / "config" / "reddit_searches.csv"
OUTPUT_FILE = PROJECT_ROOT / "data" / "reddit_collected.csv"


def load_searches():
    with open(SEARCH_FILE, newline="", encoding="utf-8-sig") as file:
        rows = list(csv.DictReader(file))

    return [
        row for row in rows
        if row["enabled"].strip().lower() == "yes"
    ]


def reddit_credentials_available():
    return bool(
        os.getenv("REDDIT_CLIENT_ID")
        and os.getenv("REDDIT_CLIENT_SECRET")
    )


def main():
    searches = load_searches()

    print("\nINSURANCE SIGNAL")
    print("REDDIT COLLECTION")
    print("=" * 60)

    print(f"Searches loaded: {len(searches)}")
    print()

    for search in searches:
        print(f"{search['search_name']:<25} {search['query']}")

    print()

    if not reddit_credentials_available():
        print("Reddit API credentials are not configured yet.")
        print("This is expected while the Data API request is pending.")
        print()
        print("Collector configuration is ready.")
        print("No Reddit API requests were made.")
        return

    # We intentionally stop here for now.
    # API collection code will be added after Reddit access is approved.
    print("Reddit credentials detected.")
    print("Collector is ready for API implementation.")


if __name__ == "__main__":
    main()