"""Dataset loading and splitting."""

from dataclasses import dataclass

import numpy as np
from numpy.typing import NDArray
from sklearn.datasets import load_breast_cancer
from sklearn.model_selection import train_test_split


@dataclass(frozen=True)
class DatasetSplit:
    """Train/test arrays and feature metadata."""

    x_train: NDArray[np.float64]
    x_test: NDArray[np.float64]
    y_train: NDArray[np.int64]
    y_test: NDArray[np.int64]
    feature_names: tuple[str, ...]
    target_names: tuple[str, ...]


def load_dataset(test_size: float, random_seed: int) -> DatasetSplit:
    """Load the bundled dataset and create a stratified split."""
    dataset = load_breast_cancer()
    x_train, x_test, y_train, y_test = train_test_split(
        dataset.data,
        dataset.target,
        test_size=test_size,
        random_state=random_seed,
        stratify=dataset.target,
    )
    return DatasetSplit(
        x_train=x_train,
        x_test=x_test,
        y_train=y_train,
        y_test=y_test,
        feature_names=tuple(str(name) for name in dataset.feature_names),
        target_names=tuple(str(name) for name in dataset.target_names),
    )

