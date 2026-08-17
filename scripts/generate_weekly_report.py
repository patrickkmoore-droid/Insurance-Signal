import csv
from datetime import datetime
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent.parent

SCORES_FILE = PROJECT_ROOT / "outputs" / "signal_scores.csv"
AI_FILE = PROJECT_ROOT / "outputs" / "ai_classifications.csv"
OUTPUT_FILE = PROJECT_ROOT / "outputs" / "weekly_intelligence_report.txt"


def load_csv(path):
    with open(path, newline="", encoding="utf-8-sig") as file:
        return list(csv.DictReader(file))


scores = load_csv(SCORES_FILE)
posts = load_csv(AI_FILE)

texas_complaints = [
    p for p in posts
    if p["is_consumer_complaint"].lower() == "yes"
    and p["texas_relevance"].lower() == "yes"
]

high_relevance = [
    p for p in texas_complaints
    if p["potential_relevance"].lower() == "high"
]

high_signals = [
    s for s in scores
    if s["signal_level"].lower() == "high"
]

medium_signals = [
    s for s in scores
    if s["signal_level"].lower() == "medium"
]

lines = []

lines.append("INSURANCE SIGNAL")
lines.append("WEEKLY REGULATORY INTELLIGENCE REPORT")
lines.append("=" * 70)
lines.append("")
lines.append(f"Report generated: {datetime.now().strftime('%Y-%m-%d')}")
lines.append("")

lines.append("EXECUTIVE SUMMARY")
lines.append("-" * 70)
lines.append(
    f"The prototype analyzed {len(posts)} social-media posts, including "
    f"{len(texas_complaints)} posts classified as Texas consumer insurance "
    f"complaints and {len(high_relevance)} classified as having high "
    f"potential relevance."
)

if high_signals:
    lines.append(
        f"{len(high_signals)} high-level early-warning signal(s) were detected."
    )
elif medium_signals:
    lines.append(
        f"No high-level signals were detected; {len(medium_signals)} "
        f"medium-level signals warrant continued monitoring."
    )
else:
    lines.append(
        "No high- or medium-level early-warning signals were detected "
        "in the current prototype sample."
    )

lines.append("")
lines.append("TOP CARRIER / ISSUE PATTERNS")
lines.append("-" * 70)

for signal in scores[:10]:
    lines.append(
        f"{signal['carrier']} | "
        f"{signal['primary_issue']} | "
        f"Score: {signal['signal_score']} "
        f"({signal['signal_level']})"
    )

lines.append("")
lines.append("HIGH-RELEVANCE CONSUMER NARRATIVES")
lines.append("-" * 70)

for post in high_relevance:
    lines.append("")
    lines.append(
        f"{post['carrier']} | {post['insurance_type']} | "
        f"{post['primary_issue']}"
    )
    lines.append(post["summary"])

lines.append("")
lines.append("REGULATORY INTERPRETATION")
lines.append("-" * 70)
lines.append(
    "This proof-of-concept report is intended for regulatory intelligence "
    "and issue detection rather than enforcement conclusions. Social-media "
    "reports are unverified consumer narratives and should be treated as "
    "signals requiring corroboration through complaint, market-conduct, "
    "rate, filing, claims, or other regulatory data."
)

lines.append("")
lines.append("POC LIMITATION")
lines.append("-" * 70)
lines.append(
    "The current dataset is small and manually selected. Signal scores "
    "are demonstrations of system functionality and are not statistically "
    "valid indicators of Texas insurance market conditions."
)

report = "\n".join(lines)

OUTPUT_FILE.write_text(report, encoding="utf-8")

print(report)
print(f"\nSaved to: {OUTPUT_FILE}")