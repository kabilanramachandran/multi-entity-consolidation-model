# Results — Multi-Entity Consolidation Model

> SAMPLE / SYNTHETIC DATA — computed by running the code on the
> invented dataset in `data/sample_data.csv`. Not real company results.

## Headline metrics

- **Entities in scope:** 5
- **Trial-balance lines:** 50
- **Intercompany lines:** 11
- **Gross total (AED):** 83127781.46
- **Total eliminations (AED):** 15853552.75
- **Consolidated total (AED):** 67274228.71
- **Elimination share of gross %:** 19.07
- **Accounts consolidated:** 10

## Interpretation

- Method: sum entity trial balances by account, then eliminate flagged intercompany balances in full (IFRS 10 principle, sample data).
- Eliminations remove AED 15,853,553 (19.1% of gross) — material enough to need counterparty agreement before close.
- Control to add live: intercompany receivable of one entity must equal payable of the counterparty before elimination; mismatches go to a suspense review.

Full detail: `outputs/summary.csv`.
