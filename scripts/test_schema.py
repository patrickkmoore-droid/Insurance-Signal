import csv
from pathlib import Path

project_root = Path(__file__).resolve().parent.parent
data_file = project_root / "data" / "reddit_posts.csv"

with open(data_file, newline="", encoding="utf-8") as file:
    reader = csv.DictReader(file)
    columns = reader.fieldnames

print(f"Schema contains {len(columns)} fields:\n")

for number, column in enumerate(columns, start=1):
    print(f"{number:02}. {column}")

print("\nInsurance Signal data schema is ready.")