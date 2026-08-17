import csv
import json
from pathlib import Path
from openai import OpenAI

PROJECT_ROOT = Path(__file__).resolve().parent.parent
INPUT_FILE = PROJECT_ROOT / "data" / "candidate_posts.csv"
OUTPUT_FILE = PROJECT_ROOT / "outputs" / "ai_classifications.csv"

TAXONOMY_FILE = PROJECT_ROOT / "taxonomy" / "issue_taxonomy.csv"

client = OpenAI()

# Load the approved issue taxonomy
with open(TAXONOMY_FILE, newline="", encoding="utf-8") as file:
    taxonomy_rows = list(csv.DictReader(file))

taxonomy_text = "\n".join(
    f"- {row['category']} / {row['subcategory']}: {row['definition']}"
    for row in taxonomy_rows
)

def classify_with_ai(post):

    prompt = f"""
You are an insurance regulatory intelligence analyst supporting a
state insurance regulator.

Analyze the social media post below.

You must classify insurance issues using the approved regulatory
taxonomy below.

APPROVED ISSUE TAXONOMY:

{taxonomy_text}

For "primary_issue", return exactly one category/subcategory combination
from the taxonomy using this format:

"Category / Subcategory"

For "secondary_issues", return zero or more additional taxonomy
category/subcategory combinations.

Do not invent new issue categories.

If none of the approved categories reasonably fits, use:

"Other / Other"

Your job is to determine what insurance issue the consumer is describing.
Do not assume the post concerns Texas unless the text provides evidence.

Return ONLY valid JSON using exactly these fields:

{{
    "is_consumer_complaint": "Yes or No",
    "texas_relevance": "Yes, No, or Unknown",
    "carrier": "carrier name or Unknown",
    "insurance_type": "insurance type or Unknown",
    "primary_issue": "short issue category",
    "secondary_issues": ["zero or more additional issues"],
    "potential_relevance": "High, Medium, Low, or Unknown",
    "sentiment": "Negative, Neutral, Positive, or Mixed",
    "severity": "High, Medium, or Low",
    "summary": "one concise sentence",
    "confidence": 0.00
}}

CLASSIFICATION RULES:

CONSUMER COMPLAINT:
Return "Yes" only when the post describes an actual adverse insurance
experience, dissatisfaction, alleged misconduct, denial, delay, rate,
billing, service, fraud, underwriting, coverage, or similar insurance
problem affecting the poster or someone they represent.

Return "No" for general questions, hypothetical situations, shopping
or recommendation requests, informational discussions, or issues that
are not actually insurance complaints.

TEXAS RELEVANCE:
Return "Yes" only when the post provides affirmative evidence connecting
the consumer, policy, loss, carrier issue, or relevant insurance activity
to Texas.

Return "No" only when the post affirmatively establishes that the relevant
matter occurred outside Texas.

Return "Unknown" when no location is established. Do not infer Texas merely
from a carrier name.

CARRIER:
Identify the single insurance carrier whose conduct is the primary subject
of the complaint or regulatory signal.

Do not list every insurer mentioned in the post.

If another insurer is mentioned only as the consumer's own carrier,
an opposing carrier, an example, or background context, do not include it
unless that insurer is actually the primary subject of the complaint.

Return exactly one carrier name.

If no responsible carrier can be identified, return "Unknown".

POTENTIAL RELEVANCE:
High = A Texas insurance complaint involving carrier conduct, claims,
coverage, rates, underwriting, billing, market conduct, consumer access,
or a potentially significant systemic insurance issue that could reasonably
warrant consumer assistance, monitoring, regulatory review, or trend
analysis.

Medium = Insurance-related issue with some plausible relevance, but
jurisdiction, significance, Texas connection, or regulatory role is uncertain.

Low = Insurance is mentioned, but the issue presents little apparent role
for or is primarily informational, legal, interpersonal, or outside
insurance regulation.

Unknown = There is insufficient information to determine potential 
relevance.

Do not reduce a clearly Texas insurance complaint from High to Medium merely
because it is unclear whether the insurer actually violated a law or regulation.

POST ID:
{post["post_id"]}

SUBREDDIT:
{post["subreddit"]}

POST TEXT:
{post["text"]}
"""

    response = client.responses.create(
        model="gpt-5.6-luna",
        input=prompt
    )

    return json.loads(response.output_text)


with open(INPUT_FILE, newline="", encoding="utf-8") as file:
    posts = list(csv.DictReader(file))


results = []

print(f"\nAI analyzing {len(posts)} posts...\n")


for number, post in enumerate(posts, start=1):

    print(f"Analyzing {number}/{len(posts)}: {post['post_id']}")

    classification = classify_with_ai(post)

    results.append({
        "post_id": post["post_id"],
        **classification
    })


fieldnames = [
    "post_id",
    "is_consumer_complaint",
    "texas_relevance",
    "carrier",
    "insurance_type",
    "primary_issue",
    "secondary_issues",
    "potential_relevance",
    "sentiment",
    "severity",
    "summary",
    "confidence"
]


with open(OUTPUT_FILE, "w", newline="", encoding="utf-8") as file:

    writer = csv.DictWriter(file, fieldnames=fieldnames)

    writer.writeheader()

    for result in results:

        result["secondary_issues"] = "; ".join(
            result.get("secondary_issues", [])
        )

        writer.writerow(result)


print("\nAI classification complete.")
print(f"Results saved to: {OUTPUT_FILE}")