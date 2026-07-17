"""Model construction, evaluation, persistence, and inference."""

import json
from pathlib import Path
from typing import Any

import joblib
import numpy as np
from numpy.typing import NDArray
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import (
    accuracy_score,
    confusion_matrix,
    precision_recall_fscore_support,
    roc_auc_score,
)
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import StandardScaler


def build_pipeline(max_iterations: int, random_seed: int) -> Pipeline:
    """Build a leakage-safe preprocessing and classification pipeline."""
    return Pipeline(
        steps=[
            ("scale", StandardScaler()),
            (
                "classifier",
                LogisticRegression(
                    max_iter=max_iterations,
                    random_state=random_seed,
                    class_weight="balanced",
                ),
            ),
        ]
    )


def evaluate(
    pipeline: Pipeline,
    features: NDArray[np.float64],
    labels: NDArray[np.int64],
) -> dict[str, Any]:
    """Evaluate predictions using classification and ranking metrics."""
    predictions = pipeline.predict(features)
    probabilities = pipeline.predict_proba(features)[:, 1]
    precision, recall, f1, _ = precision_recall_fscore_support(
        labels, predictions, average="binary", zero_division=0
    )
    return {
        "accuracy": float(accuracy_score(labels, predictions)),
        "precision": float(precision),
        "recall": float(recall),
        "f1": float(f1),
        "roc_auc": float(roc_auc_score(labels, probabilities)),
        "confusion_matrix": confusion_matrix(labels, predictions).tolist(),
        "test_examples": int(labels.shape[0]),
    }


def save_artifacts(
    pipeline: Pipeline,
    model_path: Path,
    report: dict[str, Any],
    report_path: Path,
) -> None:
    """Persist the fitted pipeline and its evaluation report."""
    model_path.parent.mkdir(parents=True, exist_ok=True)
    report_path.parent.mkdir(parents=True, exist_ok=True)
    joblib.dump(pipeline, model_path)
    report_path.write_text(
        json.dumps(report, indent=2, sort_keys=True) + "\n", encoding="utf-8"
    )


def predict_record(model_path: Path, values: list[float]) -> dict[str, Any]:
    """Run one prediction using a persisted pipeline."""
    pipeline: Pipeline = joblib.load(model_path)
    features = np.asarray([values], dtype=np.float64)
    prediction = int(pipeline.predict(features)[0])
    probability = float(pipeline.predict_proba(features)[0, prediction])
    return {"class_id": prediction, "confidence": probability}

