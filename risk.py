"""Validate and prioritize a simple information security risk register."""
import argparse
import csv
import json

REQUIRED = {"id", "asset", "scenario", "likelihood", "impact", "owner", "treatment"}

def score(row):
    missing = REQUIRED - row.keys()
    if missing or any(not str(row.get(k, "")).strip() for k in REQUIRED):
        raise ValueError(f"Missing required risk data: {row.get('id', '?')}")
    likelihood, impact = int(row["likelihood"]), int(row["impact"])
    if not (1 <= likelihood <= 5 and 1 <= impact <= 5):
        raise ValueError("Likelihood and impact must be integers from 1 to 5")
    if row["treatment"] not in {"mitigate", "accept", "transfer", "avoid"}:
        raise ValueError("Invalid risk treatment")
    value = likelihood * impact
    level = "critical" if value >= 20 else "high" if value >= 12 else "medium" if value >= 6 else "low"
    return {**row, "likelihood": likelihood, "impact": impact, "score": value, "level": level}

def prioritize(rows):
    results = [score(row) for row in rows]
    if len({r["id"] for r in results}) != len(results):
        raise ValueError("Risk IDs must be unique")
    return sorted(results, key=lambda r: (-r["score"], r["id"]))

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input")
    args = parser.parse_args()
    with open(args.input, encoding="utf-8", newline="") as handle:
        results = prioritize(csv.DictReader(handle))
    print(json.dumps(results, indent=2))

if __name__ == "__main__":
    main()
