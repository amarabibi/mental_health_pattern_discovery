import pandas as pd

from src.preprocessing.validate_ussq import (
    EFA_DERIVED_MODEL,
    ORIGINAL_MODEL,
    validate_item_models,
)


def test_factor_mappings_match_authors_script() -> None:
    assert sum(map(len, ORIGINAL_MODEL.values())) == 29
    assert sum(map(len, EFA_DERIVED_MODEL.values())) == 27
    assert "EU9" in EFA_DERIVED_MODEL["F3"]
    assert "EU9" not in EFA_DERIVED_MODEL["F2"]
    assert "EU21" not in [x for xs in EFA_DERIVED_MODEL.values() for x in xs]
    assert "EU25" not in [x for xs in EFA_DERIVED_MODEL.values() for x in xs]


def test_validate_item_models_reports_structure() -> None:
    data = {f"EU{i}": [1, 2, 3] for i in range(1, 30)}
    result = validate_item_models(pd.DataFrame(data))
    assert result["row_count"] == 3
    assert result["item_count"] == 29
    assert result["missing_cells"] == 0
    assert result["observed_values"] == [1, 2, 3]
