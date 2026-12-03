import pandas as pd
import pytest

from src.analysis.clustering import REVISED_ITEMS, prepare_features, run_experiment


def fixture_frame(n=30):
    data = {item: [1 + ((row + index) % 4) for row in range(n)]
            for index, item in enumerate(REVISED_ITEMS)}
    data.update({
        "DASS_D": [row % 10 for row in range(n)],
        "DASS_A": [row % 8 for row in range(n)],
        "DASS_S": [row % 9 for row in range(n)],
        "PWB_sel": [20 + row % 10 for row in range(n)],
        "PWB_pos": [20 + row % 10 for row in range(n)],
        "PWB_aut": [20 + row % 10 for row in range(n)],
        "PWB_env": [20 + row % 10 for row in range(n)],
        "PWB_pur": [20 + row % 10 for row in range(n)],
        "PWB_per": [20 + row % 10 for row in range(n)],
    })
    return pd.DataFrame(data)


def test_prepare_features_uses_27_items_and_excludes_outcomes():
    features = prepare_features(fixture_frame())
    assert features.shape == (30, 27)
    assert "EU21" not in features.columns
    assert "EU25" not in features.columns
    assert not any(c.startswith(("DASS", "PWB")) for c in features.columns)


def test_prepare_features_rejects_invalid_response_codes():
    frame = fixture_frame()
    frame.loc[0, "EU1"] = 5
    with pytest.raises(ValueError, match="outside expected"):
        prepare_features(frame)


def test_run_experiment_returns_both_methods():
    result = run_experiment(fixture_frame(), [2, 3], hierarchical_n=20)
    assert len(result["kmeans"]) == 2
    assert len(result["hierarchical_ordinal_distance"]) == 2
    assert "DASS_D" in result["excluded_from_clustering"]
