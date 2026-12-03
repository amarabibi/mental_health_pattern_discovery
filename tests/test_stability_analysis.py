import pandas as pd

from src.analysis.ordinal_clustering import ITEMS
from src.analysis.stability_analysis import predict_nearest_medoids, run


def test_nearest_medoid_prediction():
    medoids = [[1, 1], [4, 4]]
    predicted = predict_nearest_medoids(
        __import__("numpy").array([[1, 2], [4, 3], [2, 2]]),
        __import__("numpy").array(medoids),
    )
    assert predicted.tolist() == [0, 1, 0]


def test_stability_pipeline_returns_pairwise_ari():
    n = 100
    data = {item: [1 + ((row // 10 + col) % 4) for row in range(n)]
            for col, item in enumerate(ITEMS)}
    frame = pd.DataFrame(data)
    result = run(frame, [2], [11, 23, 37])
    assert result["results"][0]["successful_model_pairs"] == 3
    assert result["results"][0]["ari_mean"] is not None
