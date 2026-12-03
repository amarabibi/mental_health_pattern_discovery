import pandas as pd
import pytest

from src.analysis.exploratory_analysis import ITEMS, summarize


def make_frame() -> pd.DataFrame:
    data = {name: [1, 2, 3, 4] for name in ITEMS}
    data.update({
        "DASS_D": [0, 1, 2, 3],
        "DASS_A": [1, 1, 2, 2],
        "DASS_S": [0, 1, 1, 2],
        "DASS_total": [2, 6, 10, 14],
        "PWB_sel": [30, 31, 32, 33],
        "PWB_pos": [30, 31, 32, 33],
        "PWB_aut": [30, 31, 32, 33],
        "PWB_env": [30, 31, 32, 33],
        "PWB_pur": [30, 31, 32, 33],
        "PWB_per": [30, 31, 32, 33],
        "sexo_bio": ["A", "B", "A", "B"],
        "id_genero": ["A", "B", "A", "B"],
        "edad": [18, 19, 20, 21],
        "study_level": ["UG", "UG", "PG", "PG"],
        "facultad": ["X", "Y", "X", "Y"],
    })
    return pd.DataFrame(data)


def test_summarize_keeps_items_and_outcomes_separate() -> None:
    result = summarize(make_frame())
    assert result["n_rows"] == 4
    assert len(result["item_summaries"]) == 29
    assert result["item_summaries"]["EU1"]["frequencies"] == {
        "1": 1, "2": 1, "3": 1, "4": 1
    }
    assert "DASS_D" in result["outcome_summaries"]
    assert "DASS_D" in result["spearman_item_outcome_correlations"]["EU1"]


def test_summarize_rejects_missing_required_columns() -> None:
    frame = make_frame().drop(columns=["EU29"])
    with pytest.raises(ValueError, match="Required columns missing"):
        summarize(frame)
