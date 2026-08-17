import csv
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent.parent

HUMAN_FILE = PROJECT_ROOT / "evaluation" / "human_labels.csv"
AI_FILE = PROJECT_ROOT / "outputs" / "ai_classifications.csv"


def normalize(value, field=None):
    if value is None:
        return ""

    value = str(value).strip().lower()

    # Normalize insurance-type wording
    if field == "insurance_type":
        replacements = {
            "auto insurance": "auto",
            "auto liability insurance": "auto",
            "homeowners insurance": "homeowners",
            "renters insurance": "renters",
            "health insurance": "health",
            "individual/marketplace health insurance": "health",
            "travel insurance": "travel",
            "va disability compensation": "other",
        }
        value = replacements.get(value, value)

    # Normalize common carrier naming variations
    if field == "carrier":
        carrier_aliases = {
            "blue cross": "blue cross blue shield",
            "bcbs": "blue cross blue shield",
            "blue cross blue shield (bcbs)": "blue cross blue shield",
            "bcbs of texas": "blue cross blue shield",
            "blue cross blue shield of texas": "blue cross blue shield",
            "blue cross blue shield of texas (bcbstx)": "blue cross blue shield",
        }

        value = carrier_aliases.get(value, value)
        
    # AI outputs category/subcategory;
    # human labels generally contain the subcategory only.
    if field == "primary_issue" and " / " in value:
        value = value.split(" / ", 1)[1].strip()

    # Treat our two "Other" labels equivalently.
    if field == "primary_issue":
        if value in {"other insurance issue", "other"}:
            value = "other"

    return value


def load_csv(path):
    with open(path, newline="", encoding="utf-8-sig") as file:
        return list(csv.DictReader(file))


human_rows = load_csv(HUMAN_FILE)
ai_rows = load_csv(AI_FILE)

human_by_id = {row["post_id"]: row for row in human_rows}
ai_by_id = {row["post_id"]: row for row in ai_rows}

# Start with fields where exact-match evaluation makes sense.
FIELDS = [
    "is_consumer_complaint",
    "texas_relevance",
    "carrier",
    "insurance_type",
    "primary_issue",
    "potential_relevance",
]

print("\nINSURANCE SIGNAL")
print("AI CLASSIFIER EVALUATION")
print("=" * 60)

print(f"Human-labeled posts: {len(human_rows)}")
print(f"AI-classified posts: {len(ai_rows)}")

common_ids = sorted(set(human_by_id) & set(ai_by_id))

print(f"Posts available for comparison: {len(common_ids)}")
print()

for field in FIELDS:

    correct = 0
    total = 0

    for post_id in common_ids:

        human_value = normalize(human_by_id[post_id].get(field), field)
        ai_value = normalize(ai_by_id[post_id].get(field), field)

        if not human_value:
            continue

        total += 1

        if human_value == ai_value:
            correct += 1

    accuracy = (correct / total * 100) if total else 0

    print(
        f"{field:<25} "
        f"{correct:>2}/{total:<2} "
        f"({accuracy:5.1f}%)"
    )


print("\nDISAGREEMENTS")
print("=" * 60)

for post_id in common_ids:

    differences = []

    for field in FIELDS:

        human_value = human_by_id[post_id].get(field, "").strip()
        ai_value = ai_by_id[post_id].get(field, "").strip()

        if human_value and normalize(human_value, field) != normalize(ai_value, field):

            differences.append(
                f"{field}: HUMAN='{human_value}' | AI='{ai_value}'"
            )

    if differences:

        print(f"\n{post_id}")

        for difference in differences:
            print(f"  {difference}")