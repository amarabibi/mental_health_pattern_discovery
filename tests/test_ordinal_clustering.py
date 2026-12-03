import numpy as np
import pandas as pd
import pytest

from src.analysis.ordinal_clustering import ITEMS, fit_medoids, simple_matching_distance


def test_simple_matching_distance_is_symmetric_and_bounded():
    frame = pd.DataFrame([[1, 1], [1, 2], [2, 2]], columns=["a", "b"])
    distance = simple_matching_distance(frame)
    assert np.allclose(distance, distance.T)
    assert np.allclose(np.diag(distance), 0)
    assert distance[0, 1] == pytest.approx(0.5)
    assert distance.min() >= 0 and distance.max() <= 1


def test_medoid_fit_assigns_every_row():
    distance = np.array([
        [0.0, 0.1, 0.9, 1.0],
        [0.1, 0.0, 0.8, 0.9],
        [0.9, 0.8, 0.0, 0.1],
        [1.0, 0.9, 0.1, 0.0],
    ])
    labels, medoids = fit_medoids(distance, 2)
    assert len(labels) == 4
    assert len(medoids) == 2
    assert len(set(labels)) == 2
