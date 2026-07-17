"""Command-line interface."""

import argparse
import json
import logging
import os
from pathlib import Path
from typing import Any

from rootlens.model import predict_record
from rootlens.train import run_training


def _parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog="rootlens")
    subcommands = parser.add_subparsers(dest="command", required=True)

    train = subcommands.add_parser("train", help="train the baseline classifier")
    train.add_argument(
        "--config", type=Path, default=Path("configs/baseline.yaml")
    )

    predict = subcommands.add_parser("predict", help="predict one JSON record")
    predict.add_argument("--model", type=Path, required=True)
    predict.add_argument("--input", type=Path, required=True)
    return parser


def _load_values(path: Path) -> list[float]:
    raw: Any = json.loads(path.read_text(encoding="utf-8"))
    is_numeric_list = isinstance(raw, list) and all(
        isinstance(item, (int, float)) for item in raw
    )
    if not is_numeric_list:
        raise ValueError(
            "Prediction input must be a JSON list of numeric feature values"
        )
    return [float(item) for item in raw]


def main() -> None:
    """Run the RootLens CLI."""
    logging.basicConfig(
        level=os.getenv("ROOTLENS_LOG_LEVEL", "INFO"),
        format="%(asctime)s %(levelname)s %(name)s %(message)s",
    )
    args = _parser().parse_args()
    if args.command == "train":
        result = run_training(args.config)
    else:
        result = predict_record(args.model, _load_values(args.input))
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
