#!/usr/bin/env python3
"""Multi-Entity Consolidation Model

SAMPLE / SYNTHETIC PORTFOLIO PROJECT — all data is invented for demonstration.
No real clients, employers, transactions or results are represented.

Author: Kabilan Ramachandran — FP&A Analyst / Senior Accountant | MSc Business Analysis | CIMA in progress (Management Case Study level) | Dubai/UAE & Sri Lanka finance experience
Run:    python multi_entity_consolidation_model.py
Output: outputs/results.md and outputs/summary.csv
"""
import math
import re
from pathlib import Path

import pandas as pd

BASE = Path(__file__).resolve().parent
DATA_FILE = BASE / "data" / "sample_data.csv"


def load_data() -> pd.DataFrame:
    """Load the synthetic sample dataset shipped with this project."""
    return pd.read_csv(DATA_FILE)


def write_outputs(metrics: dict, summary: pd.DataFrame, notes: list) -> None:
    out = BASE / "outputs"
    out.mkdir(exist_ok=True)
    lines = ["# Results — Multi-Entity Consolidation Model", "",
             "> SAMPLE / SYNTHETIC DATA — computed by running the code on the",
             "> invented dataset in `data/sample_data.csv`. Not real company results.", "",
             "## Headline metrics", ""]
    for key, value in metrics.items():
        lines.append(f"- **{key}:** {value}")
    lines += ["", "## Interpretation", ""] + [f"- {n}" if not n.startswith("-") else n for n in notes]
    lines += ["", "Full detail: `outputs/summary.csv`.", ""]
    (out / "results.md").write_text("\n".join(lines), encoding="utf-8")
    summary.to_csv(out / "summary.csv", index=False)
    for key, value in metrics.items():
        print(f"{key}: {value}")


def analyse_multi_entity_consolidation_model():
    df = load_data()

    gross = df.groupby("account", as_index=False)["amount_aed"].sum().rename(columns={"amount_aed": "gross_aed"})
    interco = (df[df["intercompany"] == "Yes"].groupby("account", as_index=False)["amount_aed"].sum()
               .rename(columns={"amount_aed": "eliminations_aed"}))
    summary = gross.merge(interco, on="account", how="left").fillna({"eliminations_aed": 0})
    summary["consolidated_aed"] = summary["gross_aed"] - summary["eliminations_aed"]
    summary = summary.round(2)
    ic = df[df["intercompany"] == "Yes"]
    metrics = {
        "Entities in scope": int(df["entity"].nunique()),
        "Trial-balance lines": int(len(df)),
        "Intercompany lines": int(len(ic)),
        "Gross total (AED)": round(float(summary["gross_aed"].sum()), 2),
        "Total eliminations (AED)": round(float(summary["eliminations_aed"].sum()), 2),
        "Consolidated total (AED)": round(float(summary["consolidated_aed"].sum()), 2),
        "Elimination share of gross %": round(float(summary["eliminations_aed"].sum() / summary["gross_aed"].sum() * 100), 2),
        "Accounts consolidated": int(len(summary)),
    }
    notes = [
        "Method: sum entity trial balances by account, then eliminate flagged intercompany balances in full (IFRS 10 principle, sample data).",
        f"Eliminations remove AED {metrics['Total eliminations (AED)']:,.0f} ({metrics['Elimination share of gross %']:.1f}% of gross) — material enough to need counterparty agreement before close.",
        "Control to add live: intercompany receivable of one entity must equal payable of the counterparty before elimination; mismatches go to a suspense review.",
    ]

    summary = summary.rename(columns={'eliminations_aed': 'intercompany_eliminated_aed', 'consolidated_aed': 'group_consolidated_aed'})
    return metrics, summary, notes


if __name__ == "__main__":
    _metrics, _summary, _notes = analyse_multi_entity_consolidation_model()
    write_outputs(_metrics, _summary, _notes)
