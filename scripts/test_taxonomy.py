from pathlib import Path
import csv

project_root = Path(__file__).resolve().parent.parent
taxonomy_file = project_root / "taxonomy" / "issue_taxonomy.csv"

print(f"Reading taxonomy from: {taxonomy_file}")

with open(taxonomy_file, newline="", encoding="utf-8") as file:
    reader = csv.DictReader(file)
    rows = list(reader)

print(f"Loaded {len(rows)} taxonomy rows.\n")

for row in rows:
    print(f"{row['category']} -> {row['subcategory']}")