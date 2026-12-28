# Multi-Entity Consolidation Model

> **SAMPLE / SYNTHETIC PORTFOLIO PROJECT** — built to demonstrate method and
> skills. All data is invented; no real clients, employers or results.

**Author:** Kabilan Ramachandran — FP&A Analyst / Senior Accountant | MSc Business Analysis | CIMA in progress (Management Case Study level) | Dubai/UAE & Sri Lanka finance experience
**Category:** Month-End Close & Consolidation · **Tools:** Python, pandas

## Problem
Multi-entity groups close slowly when each entity reports in a different format and currency mix.

## What this project does
Consolidated trial balance across five sample entities with intercompany elimination share.

## Method
1. Aggregate entity trial balances by account.
2. Eliminate flagged intercompany balances in full.
3. Report gross, eliminations and consolidated totals.

## How to run
```bash
pip install -r requirements.txt
python multi_entity_consolidation_model.py
```
Outputs are written to `outputs/results.md` and `outputs/summary.csv`.
The committed outputs were produced by actually running this code on the
sample dataset — re-running reproduces them exactly (deterministic data).

## Sample data
`data/sample_data.csv` (50 rows) is fully synthetic and labelled as
such in `data/SAMPLE-DATA-NOTICE.txt`. Amounts are in AED where stated,
reflecting a UAE finance context; entities and counterparties are invented.

## Files
- `multi_entity_consolidation_model.py` — analysis code (runnable)
- `data/sample_data.csv` — synthetic sample dataset
- `outputs/results.md` — computed headline metrics and interpretation
- `outputs/summary.csv` — full computed detail

## Skills shown
Month-end close, Reconciliations, Consolidation, IFRS awareness · Python, pandas

## Limitations
Sample data and simplified rules: thresholds, rates and weights are documented
in the code and must be replaced with live policy/ERP data before any real
decision. Tax projects are estimators, not tax advice.

## Sample results (synthetic data, verified by running the code)

- Entities in scope: 5
- Trial-balance lines: 50
- Intercompany lines: 11
- Gross total (AED): 83127781.46
- Total eliminations (AED): 15853552.75
- Consolidated total (AED): 67274228.71

Full results: `outputs/results.md`.
