"""Typed experiment configuration."""

from pathlib import Path
from typing import Any

import yaml
from pydantic import BaseModel, Field


class ExperimentConfig(BaseModel):
    """Configuration for the Week 1 classification baseline."""

    experiment_name: str = "logistic_regression_baseline"
    random_seed: int = 42
    test_size: float = Field(default=0.2, gt=0.0, lt=1.0)
    max_iterations: int = Field(default=1000, gt=0)
    model_path: Path = Path("models/classifier.joblib")
    report_path: Path = Path("reports/metrics.json")


def load_config(path: Path) -> ExperimentConfig:
    """Load and validate a YAML experiment configuration."""
    with path.open(encoding="utf-8") as config_file:
        raw: Any = yaml.safe_load(config_file)
    if not isinstance(raw, dict):
        raise ValueError(f"Expected a YAML mapping in {path}")
    return ExperimentConfig.model_validate(raw)

