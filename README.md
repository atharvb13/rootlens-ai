# RootLens AI

RootLens AI is an evidence-grounded incident investigation copilot. It
correlates alerts, logs, metric summaries, deployment changes, runbooks, and
historical incidents to build a sourced timeline and produce ranked,
falsifiable root-cause hypotheses. Every hypothesis must identify supporting
and counter-evidence, state uncertainty, and recommend a bounded, read-only
diagnostic check. Production actions and root-cause confirmation always remain
under human control.

The project follows a 60-day path from a Dockerized retrieval-augmented
generation (RAG) MVP to an evaluated, monitored, and deployed workflow product.
See the [customer discovery brief](docs/CUSTOMER_DISCOVERY.md) for the target
user, use cases, decision boundaries, non-goals, and success criteria.

## Current milestone

**Month 1, Days 1–6: product discovery and synthetic data**

- define the customer workflow and human-control boundary;
- design the evidence-first root-cause-analysis workflow;
- establish the architecture and repository boundaries;
- model a six-service synthetic SaaS system;
- create versioned runbooks and historical incidents;
- generate reproducible, leakage-safe incident bundles.

The existing scikit-learn classifier is an educational foundation. It will be
replaced by the RootLens incident router, which predicts severity and likely
service ownership from synthetic incident data with calibrated confidence and
an abstention policy.

## Repository layout

```text
rootlens-ai/
├── configs/                 # Versioned experiment settings
├── docs/                    # Discovery, architecture, roadmap, and learning notes
├── models/                  # Generated model artifacts (gitignored)
├── notebooks/               # Exploratory work only
├── reports/                 # Generated evaluation reports (gitignored)
├── src/rootlens/            # Importable application package
├── tests/                   # Fast, deterministic tests
├── .env.example
├── Makefile
└── pyproject.toml
```

## Quick start

Python 3.11–3.14 is supported.

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
python -m pip install -e ".[dev]"
make check
make train
```

The current educational baseline writes:

- `models/classifier.joblib`
- `reports/metrics.json`

Run a prediction from a JSON object containing the baseline's 30 dataset
features:

```bash
rootlens predict --model models/classifier.joblib --input sample.json
```

## Useful commands

```bash
make test       # run unit tests
make lint       # lint source and tests
make format     # format source and tests
make typecheck  # run static type checking
make check      # lint + typecheck + test
make train      # train and evaluate the baseline
```

## Working agreement

Use notebooks to explore, then move reusable logic into `src/rootlens`. Every
experiment should record its configuration, metric choice, error analysis, and
limitations. Commit at the end of each study session with a short note in
`docs/learning-log.md`.

Start with [docs/CUSTOMER_DISCOVERY.md](docs/CUSTOMER_DISCOVERY.md). See
[docs/ROADMAP.md](docs/ROADMAP.md) for the staged project plan and
[CONTRIBUTING.md](CONTRIBUTING.md) for the daily workflow.
