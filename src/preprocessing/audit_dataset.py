"""Create a privacy-conscious structural audit of a local CSV dataset.

This script reports aggregate schema and quality information only. It does not
print participant rows, infer clinical meaning, or modify the input file.
"""
from __future__ import annotations

import argparse
import json
from pathlib import Path
from typing import Any

import pandas as pd


def audit_csv(path: Path) -> dict[str, Any]:
    """Return an aggregate structural audit for a CSV file."""
    frame = pd.read_csv(path, low_memory=False)

    missing = frame.isna().sum()
    numeric = frame.select_dtypes(include="number")
    numeric_summary: dict[str, dict[str, float | int | None]] = {}

    for column in numeric.columns:
        series = numeric[column].dropna()
        numeric_summary[str(column)] = {
            "count": int(series.count()),
            "min": float(series.min()) if not series.empty else None,
            "max": float(series.max()) if not series.empty else None,
            "mean": float(series.mean()) if not series.empty else None,
            "unique_values": int(series.nunique()),
        }

    columns = []
    for column in frame.columns:
        columns.append(
            {
                "name": str(column),
                "dtype": str(frame[column].dtype),
                "missing_count": int(missing[column]),
                "missing_percent": round(float(missing[column] / max(len(frame), 1) * 100), 2),
                "unique_values": int(frame[column].nunique(dropna=True)),
            }
        )

    return {
        "file_name": path.name,
        "row_count": int(frame.shape[0]),
        "column_count": int(frame.shape[1]),
        "duplicate_rows": int(frame.duplicated().sum()),
        "columns": columns,
        "numeric_summary": numeric_summary,
        "notes": [
            "Structural audit only; no clinical interpretation is performed.",
            "Review source documentation before assigning meaning to variables.",
            "Inspect potential identifiers and remove them from feature matrices.",
            "Confirm questionnaire scoring and licensing before analysis.",
        ],
    }


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("csv_path", type=Path, help="Path to a local CSV file")
    parser.add_argument(
        "--output",
        type=Path,
        default=Path("outputs/dataset_audit.json"),
        help="Aggregate JSON report path (default: outputs/dataset_audit.json)",
    )
    args = parser.parse_args()

    if not args.csv_path.is_file():
        parser.error(f"CSV file does not exist: {args.csv_path}")

    report = audit_csv(args.csv_path)
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(report, indent=2), encoding="utf-8")

    print(f"Dataset: {report['file_name']}")
    print(f"Rows: {report['row_count']:,}")
    print(f"Columns: {report['column_count']:,}")
    print(f"Duplicate rows: {report['duplicate_rows']:,}")
    print(f"Aggregate audit saved to: {args.output}")
    print("\nColumns:")
    for column in report["columns"]:
        print(
            f"- {column['name']}: {column['dtype']}; "
            f"missing={column['missing_count']} ({column['missing_percent']}%); "
            f"unique={column['unique_values']}"
        )


if __name__ == "__main__":
    main()
