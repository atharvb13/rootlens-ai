# RootLens AI roadmap

This roadmap translates the supplied 60-day study plan into repository
milestones. Keep each milestone demonstrable and evaluated before adding the
next one.

## Milestone 1 — Production ML foundation (Days 1–7)

- [x] Establish package, configuration, logging, tests, and linting.
- [x] Train a deterministic scikit-learn baseline.
- [x] Report accuracy, precision, recall, F1, ROC-AUC, and confusion matrix.
- [ ] Add incorrect-prediction analysis and a confusion-matrix plot.
- [ ] Build a small PyTorch network and track train/validation loss.
- [ ] Compare the baseline and neural network.
- [ ] Document metric choice, failure modes, and deployment approach.

Exit criterion: `make check` and `make train` pass from a clean environment.

## Milestone 2 — Transformers and prompting (Days 8–14)

- Tokenization, embeddings, attention exercise, and hosted/local inference.
- Compare zero-shot, few-shot, retrieval-enhanced, and PEFT approaches.
- Record quality, latency, cost, and complexity.

## Milestone 3 — Production AI service (Days 15–21)

- FastAPI endpoints: `/health`, `/chat`, `/history`, and `/feedback`.
- Provider and mock-provider interfaces, PostgreSQL, authentication, retries,
  rate limiting, request IDs, usage tracking, integration tests, and a small UI.

## Milestone 4 — Enterprise knowledge assistant (Days 22–28)

- PDF/text ingestion, chunking experiments, pgvector retrieval, reranking,
  citations, evidence-aware refusal, and a 30–50 question evaluation dataset.

## Milestone 5 — Safe operations agent (Days 29–35)

- Typed tools, deterministic workflow/state machine, approval-gated writes,
  failure recovery, injection tests, idempotency, and audit logs.

## Milestone 6 — Reliability and evaluation (Days 36–42)

- Golden datasets, deterministic and model-based evaluators, tracing, latency
  and cost reporting, security testing, and measurable optimization.

## Milestone 7 — Deployment (Days 43–49)

- Docker, Compose, CI, cloud deployment, migrations, secrets, monitoring,
  architecture diagram, runbook, and a production-readiness review.

## Milestone 8 — Support operations capstone (Days 50–60)

- Customer discovery, architecture, ticket RAG, account lookup, suggested
  response/action, human approval, 40+ eval cases, deployment, demo, portfolio,
  system-design practice, and interview preparation.

