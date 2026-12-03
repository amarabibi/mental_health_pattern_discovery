from pathlib import Path

import pandas as pd

from src.preprocessing.audit_dataset import audit_csv


def test_audit_csv_reports_structure_and_missingness(tmp_path: Path) -> None:
    source = tmp_path / "sample.csv"
    pd.DataFrame(
        {
            "score": [1, 2, None],
            "group": ["A", "A", "B"],
        }
    ).to_csv(source, index=False)

    report = audit_csv(source)

    assert report["row_count"] == 3
    assert report["column_count"] == 2
    assert report["duplicate_rows"] == 0
    assert report["columns"][0]["name"] == "score"
    assert report["columns"][0]["missing_count"] == 1
    assert report["numeric_summary"]["score"]["min"] == 1.0
