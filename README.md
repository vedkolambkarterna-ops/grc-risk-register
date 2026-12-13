# GRC Risk Register

A transparent, CSV-driven risk assessment prototype for information security governance. It validates risk entries, scores likelihood × impact, assigns priority bands and produces a sorted JSON register.

## Run

```sh
python risk.py sample.csv
python -m unittest -v
```

The illustrative 5 × 5 matrix uses low (1–5), medium (6–11), high (12–19) and critical (20–25). The sample should rank R01 first with a score of 20.

## Governance context

The workflow illustrates risk identification, analysis, evaluation and treatment. The score bands are a project assumption, not an ISO 27001 requirement. A risk owner should agree on criteria, residual risk, treatment due dates and formal acceptance.

## Limitations

No certification or compliance assurance is implied. Future work: residual risk scoring, control mapping, approval workflow, evidence references and CSV export.
