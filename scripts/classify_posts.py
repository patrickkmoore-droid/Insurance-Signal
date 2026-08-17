import csv
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent.parent
DATA_FILE = PROJECT_ROOT / "data" / "reddit_posts.csv"


def classify_post(title, text):
    combined_text = f"{title} {text}".lower()

    results = {
        "insurance_type": "",
        "issue_category": "",
        "issue_subcategory": "",
        "texas_relevance": "",
        "texas_location": ""
    }

    # Detect Texas relevance
    texas_terms = {
        "texas": "Texas",
        "austin": "Austin",
        "houston": "Houston",
        "dallas": "Dallas",
        "san antonio": "San Antonio",
        "fort worth": "Fort Worth",
        "el paso": "El Paso"
    }

    for term, location in texas_terms.items():
        if term in combined_text:
            results["texas_relevance"] = "Yes"
            results["texas_location"] = location
            break

    # Detect insurance type
    if any(term in combined_text for term in ["homeowners", "homeowner", "home insurance"]):
        results["insurance_type"] = "Homeowners"

    elif any(term in combined_text for term in ["auto insurance", "car insurance", "vehicle insurance"]):
        results["insurance_type"] = "Auto"

    # Detect issue
    if any(term in combined_text for term in ["nonrenew", "non-renew", "won't renew", "will not renew"]):
        results["issue_category"] = "Underwriting"
        results["issue_subcategory"] = "Nonrenewal"

    elif any(term in combined_text for term in ["cancelled", "canceled", "cancellation"]):
        results["issue_category"] = "Underwriting"
        results["issue_subcategory"] = "Cancellation"

    elif any(term in combined_text for term in ["claim denied", "denied my claim", "claim was denied"]):
        results["issue_category"] = "Claims"
        results["issue_subcategory"] = "Claim denial"

    elif any(term in combined_text for term in ["premium increased", "premium went up", "rate increased"]):
        results["issue_category"] = "Rates"
        results["issue_subcategory"] = "Premium increase"

    return results


with open(DATA_FILE, newline="", encoding="utf-8") as file:
    reader = csv.DictReader(file)
    posts = list(reader)

for post in posts:
    classification = classify_post(post["title"], post["text"])

    print(f"\nPOST: {post['post_id']}")
    print(f"Insurance type: {classification['insurance_type']}")
    print(f"Issue: {classification['issue_category']} / {classification['issue_subcategory']}")
    print(f"Texas relevant: {classification['texas_relevance']}")
    print(f"Location: {classification['texas_location']}")