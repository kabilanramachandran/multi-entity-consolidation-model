# Multi-Entity Consolidation Model

**Consolidated trial balance across five sample entities with intercompany elimination share.**

By **Kabilan Ramachandran** — FP&A Analyst / Senior Accountant · MSc Business Analysis · CIMA in progress (Management Case Study level) · 7+ years UAE & Sri Lanka finance
Category: Month-End Close & Consolidation · Tools: Python, pandas

> **Dashboard first** — the story in one view, detail below.

![Multi-Entity Consolidation Model — dashboard summary from sample data](outputs/dashboard.png)
*The dashboard above is computed from this project's synthetic sample data — not real company results.*

![Multi-Entity Consolidation Model — chart from sample data](outputs/chart.png)
*Chart computed from this project's synthetic sample data by running the code — not real company results.*

## Headline results (sample data)

| Metric | Sample value |
|---|---:|
| Entities in scope | 5 |
| Trial-balance lines | 50 |
| Intercompany lines | 11 |
| Gross total (AED) | 83,127,781 |
| Total eliminations (AED) | 15,853,553 |
| Consolidated total (AED) | 67,274,229 |

> **Insight:** Eliminations remove AED 15,853,553 (19.1% of gross) — material enough to need counterparty agreement before close.

## The consolidation problem this solves
Group reporting fails in a predictable place: intercompany balances. One entity's receivable is another's payable, internal sales inflate group revenue, and if eliminations are done by spreadsheet adjustment at the end, nobody can prove the consolidated number. This model takes the opposite approach — every trial-balance line is flagged at source, summed by account across the five sample entities, and intercompany amounts are eliminated in full with the elimination share quantified account by account.

## Reading the sample result
Gross trial-balance lines total AED 83.1m; eliminations remove AED 15.9m, or 19.1% of gross, leaving a consolidated total of AED 67.3m across ten accounts. An elimination share near one-fifth is material by any definition — it means counterparty agreement is not a nicety, it is the control the whole close depends on. If Entity A's intercompany receivable does not equal Entity B's payable to the dirham, the difference goes to a suspense review list; it is never plugged into the consolidation.

## Sign convention and controls
Balances are summed as presented in each entity's trial balance by account; eliminations are applied only to lines flagged intercompany, in full, consistent with the IFRS 10 principle that intra-group transactions and balances are eliminated entirely. In live work I add three controls around this engine: (1) counterparty matching before elimination, with mismatches aged and owned; (2) an elimination journal report so auditors can trace every removed dirham back to two entity ledgers; and (3) a minority-interest and foreign-currency translation layer where the group structure needs it — deliberately out of scope in this sample so the core logic stays readable.

## What I would build for a real group
A monthly consolidation pack: entity trial balances in, consolidated P&L and balance sheet out, elimination bridge, intercompany mismatch report, and a close checklist that will not let the pack finalise while mismatches above tolerance remain open. That is the difference between a consolidation spreadsheet and a consolidation process.

## The business problem
Multi-entity groups close slowly when each entity reports in a different format and currency mix.

## How it works
1. Aggregate entity trial balances by account.
2. Eliminate flagged intercompany balances in full.
3. Report gross, eliminations and consolidated totals.

## What this shows — hire me for
This project demonstrates month-end close automation and reconciliation trackers — and consolidation packs with intercompany eliminations agreed before close. The method transfers directly to live ERP/reporting data; the sample dataset is only there so you can verify the logic yourself.

Want this built on your data? See my services and contact options: **[https://kabilanramachandran.github.io/](https://kabilanramachandran.github.io/)**

## Run it yourself
```bash
pip install -r requirements.txt
python multi_entity_consolidation_model.py
```
Outputs are written to `outputs/results.md` and `outputs/summary.csv`.
The committed outputs were produced by actually running this code on the
sample dataset — re-running reproduces them exactly (deterministic data).

## Sample data & honesty note
> **Sample / synthetic portfolio project.** `data/sample_data.csv` (50 rows) is invented and labelled in `data/SAMPLE-DATA-NOTICE.txt`; every number above was produced by actually running this code on that dataset. No real clients, employers or results are claimed. Amounts are in AED where stated, reflecting a UAE finance context.

## Files
- `multi_entity_consolidation_model.py` — analysis code (runnable)
- `data/sample_data.csv` — synthetic sample dataset
- `outputs/results.md` — computed headline metrics and interpretation
- `outputs/summary.csv` — full computed detail
- `outputs/chart.png` — chart rendered from the computed sample outputs

## Skills shown
Month-end close, Reconciliations, Consolidation, IFRS awareness · Python, pandas

## Limitations
Sample data and simplified rules: thresholds, rates and weights are documented in the code and must be replaced with live policy/ERP data before any real decision. Tax projects are estimators, not tax advice.

---
Related projects: [month-end-close-checklist-automation](https://github.com/kabilanramachandran/month-end-close-checklist-automation) · [bank-reconciliation-automation](https://github.com/kabilanramachandran/bank-reconciliation-automation)
