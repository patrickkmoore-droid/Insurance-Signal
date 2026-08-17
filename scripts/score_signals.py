import csv
from collections import defaultdict
from datetime import datetime
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent.parent

WEEKLY_FILE = PROJECT_ROOT / "outputs" / "weekly_signals.csv"
AI_FILE = PROJECT_ROOT / "outputs" / "ai_classifications.csv"
POSTS_FILE = PROJECT_ROOT / "data" / "candidate_posts.csv"
OUTPUT_FILE = PROJECT_ROOT / "outputs" / "signal_scores.csv"


def load_csv(path):
    with open(path, newline="", encoding="utf-8-sig") as file:
        return list(csv.DictReader(file))


weekly_rows = load_csv(WEEKLY_FILE)
ai_rows = load_csv(AI_FILE)
post_rows = load_csv(POSTS_FILE)

ai_by_id = {row["post_id"]: row for row in ai_rows}
post_by_id = {row["post_id"]: row for row in post_rows}

# Build weekly history for each carrier/issue combination
history = defaultdict(list)

for row in weekly_rows:
    key = (row["carrier"], row["primary_issue"])
    history[key].append({
        "week_start": row["week_start"],
        "count": int(row["post_count"])
    })

results = []

for key, observations in history.items():

    observations = sorted(
        observations,
        key=lambda x: x["week_start"]
    )

    latest = observations[-1]
    latest_count = latest["count"]

    prior_counts = [
        obs["count"]
        for obs in observations[:-1]
    ]

    if prior_counts:
        baseline = sum(prior_counts) / len(prior_counts)
    else:
        baseline = 0

    # POC anomaly component
    if baseline == 0:
        volume_score = min(latest_count * 20, 60)
    else:
        ratio = latest_count / baseline
        volume_score = min(ratio * 20, 60)

    # Small sample bonus for repeated observations
    persistence_score = min(len(observations) * 5, 20)

    signal_score = round(
        volume_score + persistence_score,
        1
    )

    if signal_score >= 70:
        level = "High"
    elif signal_score >= 40:
        level = "Medium"
    else:
        level = "Low"

    results.append({
        "carrier": key[0],
        "primary_issue": key[1],
        "latest_week": latest["week_start"],
        "latest_count": latest_count,
        "historical_average": round(baseline, 2),
        "weeks_observed": len(observations),
        "signal_score": signal_score,
        "signal_level": level,
    })


results = sorted(
    results,
    key=lambda x: x["signal_score"],
    reverse=True
)


with open(OUTPUT_FILE, "w", newline="", encoding="utf-8") as file:

    fieldnames = [
        "carrier",
        "primary_issue",
        "latest_week",
        "latest_count",
        "historical_average",
        "weeks_observed",
        "signal_score",
        "signal_level",
    ]

    writer = csv.DictWriter(
        file,
        fieldnames=fieldnames
    )

    writer.writeheader()
    writer.writerows(results)


print("\nINSURANCE SIGNAL")
print("PROTOTYPE SIGNAL SCORES")
print("=" * 95)

print(
    f"{'CARRIER':<28} "
    f"{'ISSUE':<30} "
    f"{'COUNT':<6} "
    f"{'BASE':<6} "
    f"{'SCORE':<7} "
    f"LEVEL"
)

print("-" * 95)

for row in results:

    print(
        f"{row['carrier']:<28} "
        f"{row['primary_issue']:<30} "
        f"{row['latest_count']:<6} "
        f"{row['historical_average']:<6} "
        f"{row['signal_score']:<7} "
        f"{row['signal_level']}"
    )

print("\nNOTE: POC scoring only — sample size is too small for production anomaly detection.")
print(f"\nSaved to: {OUTPUT_FILE}")