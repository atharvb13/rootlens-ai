from pathlib import Path

import pytest
from pydantic import ValidationError

from rootlens.config import load_config


def test_load_config() -> None:
    config = load_config(Path("configs/baseline.yaml"))
    assert config.random_seed == 42
    assert config.test_size == 0.2


def test_rejects_invalid_test_size(tmp_path: Path) -> None:
    path = tmp_path / "invalid.yaml"
    path.write_text("test_size: 2\n", encoding="utf-8")
    with pytest.raises(ValidationError):
        load_config(path)

