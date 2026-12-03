"""Validate the local EVAPSI/USSQ item schema without exposing participant rows.

This is a structural validation only. It does not calculate validated scale scores,
diagnoses, factor scores, or clusters.
"""
from __future__ import annotations

import argparse
import json
from pathlib import Path

import pandas as pd

ORIGINAL_MODEL = {
    "F1": [f"EU{i}" for i in range(1, 6)],
    "F2": [f"EU{i}" for i in range(6, 10)],
    "F3": [f"EU{i}" for i in range(10, 14)],
    "F4": [f"EU{i}" for i in range(14, 18)],
    "F5": [f"EU{i}" for i in range(18, 22)],
    "F6": [f"EU{i}" for i in range(22, 26)],
    "F7": [f"EU{i}" for i in range(26, 30)],
}

EFA_DERIVED_MODEL = {
    "F1": [f"EU{i}" for i in range(1, 6)],
    "F2": [f"EU{i}" for i in range(6, 9)],
    "F3": [f"EU{i}" for i in range(9, 14)],
    "F4": [f"EU{i}" for i in range(14, 18)],
    "F5": [f"EU{i}" for i in range(18, 21)],
    "F6": [f"EU{i}" for i in range(22, 25)],
    "F7": [f"EU{i}" for i in range(26, 30)],
}


def validate_item_models(frame: pd.DataFrame) -> dict:
    """Check presence, integer coding, and observed response values."""
    expected = [f"EU{i}" for i in range(1, 30)]
    missing_columns = [column for column in expected if column not in frame.columns]
    if missing_columns:
        raise ValueError(f"Missing expected EU item columns: {missing_columns}")

    item_frame = frame[expected]
    non_numeric = [
        column for column in expected
        if not pd.api.types.is_numeric_dtype(item_frame[column])
    ]
    if non_numeric:
        raise ValueError(f"Non-numeric EU item columns: {non_numeric}")

    observed_values = sorted(
        int(value) for value in pd.unique(item_frame.to_numpy().ravel())
        if pd.notna(value)
    )

    return {
        "row_count": int(len(frame)),
        "item_count": len(expected),
        "missing_cells": int(item_frame.isna().sum().sum()),
        "observed_values": observed_values,
        "original_model_item_count": sum(map(len, ORIGINAL_MODEL.values())),
        "efa_derived_model_item_count": sum(map(len, EFA_DERIVED_MODEL.values())),
        "items_excluded_from_efa_derived_model": sorted(
            set(expected) - {item for items in EFA_DERIVED_MODEL.values() for item in items}
        ),
        "efa_derived_factor_mapping": EFA_DERIVED_MODEL,
        "note": (
            "Structural check only. Confirm item wording, response anchors, "
            "reverse coding, and scoring against the official instrument materials."
        ),
    }


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("csv_path", type=Path)
    parser.add_argument(
        "--output",
        type=Path,
        default=Path("outputs/ussq_item_validation.json"),
    )
    args = parser.parse_args()

    if not args.csv_path.is_file():
        parser.error(f"CSV file not found: {args.csv_path}")

    result = validate_item_models(pd.read_csv(args.csv_path, low_memory=False))
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(result, indent=2), encoding="utf-8")

    print(f"Rows checked: {result['row_count']:,}")
    print(f"EU item columns: {result['item_count']}")
    print(f"Missing EU item cells: {result['missing_cells']}")
    print(f"Observed response values: {result['observed_values']}")
    print(f"Original model items: {result['original_model_item_count']}")
    print(f"EFA-derived model items: {result['efa_derived_model_item_count']}")
    print(f"Excluded from EFA-derived model: {result['items_excluded_from_efa_derived_model']}")
    print(f"Aggregate report: {args.output}")


if __name__ == "__main__":
    main()
