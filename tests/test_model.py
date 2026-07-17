from rootlens.data import load_dataset
from rootlens.model import build_pipeline, evaluate


def test_pipeline_trains_and_reports_expected_metrics() -> None:
    split = load_dataset(test_size=0.2, random_seed=42)
    pipeline = build_pipeline(max_iterations=1000, random_seed=42)
    pipeline.fit(split.x_train, split.y_train)

    metrics = evaluate(pipeline, split.x_test, split.y_test)

    assert metrics["f1"] > 0.9
    assert metrics["roc_auc"] > 0.95
    assert len(metrics["confusion_matrix"]) == 2

