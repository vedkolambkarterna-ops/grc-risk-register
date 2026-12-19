# GRC Risk Register

A transparent, CSV-driven risk assessment prototype for information security governance. It validates risk entries, scores likelihood × impact, assigns priority bands and produces a sorted JSON register.

## Run

```sh
python risk.py sample.csv
python -m unittest -v
```

The illustrative 5 × 5 matrix uses low (1–5), medium (6–11), high (12–19) and critical (20–25). The sample should rank R01 first with a score of 20.

## Sample output excerpt

R01 ranks first because 4 × 5 gives 20. Use whole numbers from 1 through 5 for both ratings. A missing owner or a fractional rating stops the import.

```json
{
  "id": "R01",
  "asset": "Identity service",
  "scenario": "Unauthorized account access",
  "likelihood": 4,
  "impact": 5,
  "owner": "IT security",
  "treatment": "mitigate",
  "score": 20,
  "level": "critical"
}
```

## Reassess a risk after mitigation

Suppose a control lowers R01’s likelihood from 4 to 2 while impact stays at 5. R02 now leads the queue. The original CSV stays intact.

Run from the repository root in Bash or Zsh.

```sh
python <<'PY'
import csv
from risk import prioritize

with open("sample.csv", encoding="utf-8", newline="") as source:
    data = list(csv.DictReader(source))

for row in data:
    if row["id"] == "R01":
        row["likelihood"] = "2"
for risk in prioritize(data):
    print(risk["id"], risk["score"], risk["level"])
PY
```

Expected output

```text
R02 15 high
R01 10 medium
R03 4 low
```

## Governance context

The workflow illustrates risk identification, analysis, evaluation and treatment. The score bands are a project assumption, not an ISO 27001 requirement. A risk owner should agree on criteria, residual risk, treatment due dates and formal acceptance.

## Limitations

No certification or compliance assurance is implied. Future work: residual risk scoring, control mapping, approval workflow, evidence references and CSV export.
