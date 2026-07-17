# Contributing

## Daily loop

1. Choose one small, testable outcome from `docs/ROADMAP.md`.
2. Create or activate `.venv` and pull the latest changes.
3. Spend no more than 45 minutes on concepts before implementing.
4. Put reusable code in `src/rootlens`; keep notebooks exploratory.
5. Run `make check`.
6. Record results and one lesson in `docs/learning-log.md`.
7. Commit a focused change with an imperative commit message.

## Definition of done

- behavior is covered by a deterministic test;
- configuration and secrets are not hard-coded;
- failures produce useful errors or logs;
- generated artifacts and credentials are not committed;
- the README reflects user-facing behavior;
- metric choice and limitations are documented.

