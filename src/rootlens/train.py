"""Training orchestration."""

import logging
from pathlib import Path
from typing import Any

from rootlens.config import load_config
from rootlens.data import load_dataset
from rootlens.model import build_pipeline, evaluate, save_artifacts

LOGGER = logging.getLogger(__name__)


def run_training(config_path: Path) -> dict[str, Any]:
    """Train, evaluate, and save the configured baseline."""
    config = load_config(config_path)
    LOGGER.info("starting_experiment name=%s", config.experiment_name)
    split = load_dataset(config.test_size, config.random_seed)
    pipeline = build_pipeline(config.max_iterations, config.random_seed)
    pipeline.fit(split.x_train, split.y_train)
    metrics = evaluate(pipeline, split.x_test, split.y_test)
    report = {
        "experiment": config.experiment_name,
        "random_seed": config.random_seed,
        "target_names": split.target_names,
        "metrics": metrics,
    }
    save_artifacts(pipeline, config.model_path, report, config.report_path)
    LOGGER.info("experiment_complete f1=%.4f", metrics["f1"])
    return report

