"""Run non-diagnostic exploratory summaries on the local EVAPSI CSV.

This first EDA stage describes ordinal item distributions and separately summarizes
DASS/PWB columns. It does not compute validated factor scores, infer diagnoses,
or use outcomes to create stressor clusters.
"""
from __future__ import annotations

import argparse
import json
from pathlib import Path
from typing import Any

import pandas as pd

ITEMS = [f"EU{i}" for i in range(1, 30)]
DASS = ["DASS_D", "DASS_A", "DASS_S", "DASS_total"]
PWB = ["PWB_sel", "PWB_pos", "PWB_aut", "PWB_env", "PWB_pur", "PWB_per"]
DEMOGRAPHICS = ["sexo_bio", "id_genero", "edad", "study_level", "facultad"]


def summarize(frame: pd.DataFrame) -> dict[str, Any]:
    required = ITEMS + DASS + PWB + DEMOGRAPHICS
    missing = [name for name in required if name not in frame.columns]
    if missing:
        raise ValueError(f"Required columns missing: {missing}")

    item_summary = {}
    for name in ITEMS:
        values = frame[name].dropna()
        item_summary[name] = {
            "n": int(values.size),
            "missing": int(frame[name].isna().sum()),
            "mean_ordinal": float(values.mean()) if not values.empty else None,
            "std_ordinal": float(values.std()) if values.size > 1 else None,
            "frequencies": {
                str(int(key)): int(value)
                for key, value in values.value_counts().sort_index().items()
            },
        }

    outcome_summary = {}
    for name in DASS + PWB:
        values = frame[name].dropna()
        outcome_summary[name] = {
            "n": int(values.size),
            "missing": int(frame[name].isna().sum()),
            "mean": float(values.mean()) if not values.empty else None,
            "std": float(values.std()) if values.size > 1 else None,
            "median": float(values.median()) if not values.empty else None,
            "min": float(values.min()) if not values.empty else None,
            "max": float(values.max()) if not values.empty else None,
        }

    demographic_summary = {
        name: {
            str(key): int(value)
            for key, value in frame[name].value_counts(dropna=False).items()
        }
        for name in DEMOGRAPHICS
        if name != "edad"
    }
    demographic_summary["edad"] = {
        "count": int(frame["edad"].notna().sum()),
        "mean": float(frame["edad"].mean()),
        "std": float(frame["edad"].std()),
        "median": float(frame["edad"].median()),
        "min": float(frame["edad"].min()),
        "max": float(frame["edad"].max()),
    }

    # Spearman associations are exploratory and are not causal estimates.
    corr = frame[ITEMS + DASS + PWB].corr(method="spearman")
    item_outcome_corr = corr.loc[ITEMS, DASS + PWB].round(6)

    return {
        "n_rows": int(len(frame)),
        "n_columns": int(frame.shape[1]),
        "item_summaries": item_summary,
        "outcome_summaries": outcome_summary,
        "demographic_summaries": demographic_summary,
        "spearman_item_outcome_correlations": {
            row: {
                col: (None if pd.isna(value) else float(value))
                for col, value in item_outcome_corr.loc[row].items()
            }
            for row in item_outcome_corr.index
        },
        "interpretation_notes": [
            "EU item means are ordinal descriptive summaries, not validated factor scores.",
            "Item direction and dimension membership must be checked against instrument documentation.",
            "DASS and PWB are kept out of any stressor clustering feature matrix.",
            "Spearman correlations are exploratory associations, not causal effects or diagnoses.",
            "Small demographic categories require disclosure-aware reporting.",
        ],
    }


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("csv_path", type=Path)
    parser.add_argument("--output-dir", type=Path, default=Path("outputs/eda"))
    args = parser.parse_args()
    if not args.csv_path.is_file():
        parser.error(f"CSV file not found: {args.csv_path}")

    result = summarize(pd.read_csv(args.csv_path, low_memory=False))
    args.output_dir.mkdir(parents=True, exist_ok=True)
    (args.output_dir / "eda_summary.json").write_text(
        json.dumps(result, indent=2), encoding="utf-8"
    )

    item_rows = []
    for name, values in result["item_summaries"].items():
        item_rows.append({
            "item": name,
            "n": values["n"],
            "missing": values["missing"],
            "mean_ordinal": values["mean_ordinal"],
            "std_ordinal": values["std_ordinal"],
            **{f"response_{key}": value for key, value in values["frequencies"].items()},
        })
    pd.DataFrame(item_rows).to_csv(args.output_dir / "item_descriptives.csv", index=False)

    corr = pd.DataFrame(result["spearman_item_outcome_correlations"]).T
    corr.to_csv(args.output_dir / "item_outcome_spearman.csv")

    print(f"Rows summarized: {result['n_rows']:,}")
    print(f"Ordinal items summarized: {len(result['item_summaries'])}")
    print(f"DASS/PWB measures summarized: {len(result['outcome_summaries'])}")
    print(f"Aggregate outputs written to: {args.output_dir}")


if __name__ == "__main__":
    main()
