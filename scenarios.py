"""Keep the original assessment intact and vary only R01 likelihood."""
import csv
import json
from pathlib import Path
from risk import prioritize


def scenarios():
    with Path(__file__).with_name("sample.csv").open(encoding="utf-8", newline="") as handle:
        rows = list(csv.DictReader(handle))
    return {f"Likelihood {value}": prioritize([
        dict(row, likelihood=value) if row["id"] == "R01" else row
        for row in rows]) for value in (4, 3, 2, 1)}


if __name__ == "__main__":
    print(json.dumps(scenarios(), indent=2))
