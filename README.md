# RootLens AI

**Evidence-grounded incident investigation for faster, safer root-cause
analysis.**

RootLens AI is an incident investigation copilot for on-call engineers and
incident commanders. It brings together alerts, logs, metric summaries,
deployment changes, runbooks, and historical incidents to create a traceable
view of what happened, what may have caused it, and what should be checked next.

Instead of presenting a single confident explanation, RootLens produces ranked,
falsifiable hypotheses. Each hypothesis includes supporting evidence,
counter-evidence, assumptions, uncertainty, and citations to the source
material. When the available evidence is weak or conflicting, the system
abstains and requests human review.

## The problem

Incident investigation is usually fragmented across dashboards, log explorers,
deployment systems, documentation, and previous postmortems. Engineers must
manually reconstruct timelines, distinguish facts from assumptions, search for
relevant operational knowledge, and decide which diagnostic step will reduce
uncertainty.

This process is slow, difficult to reproduce, and vulnerable to anchoring on
the first plausible explanation. Traditional chatbots can make the problem
worse when they generate polished answers without verifiable evidence.

RootLens is designed around the investigation workflow rather than around a
chat interface.

## How it works

1. **Intake** — Accept an incident bundle containing alerts, selected logs,
   metric summaries, recent changes, and service context.
2. **Route** — Estimate severity and likely service ownership with calibrated
   confidence, abstaining when human review is safer.
3. **Structure** — Extract typed facts, identify missing or conflicting
   information, and construct an evidence-linked timeline.
4. **Retrieve** — Find relevant runbooks and historical incidents using hybrid,
   version-aware retrieval.
5. **Reason** — Generate and rank root-cause hypotheses with explicit support,
   counter-evidence, assumptions, and uncertainty.
6. **Recommend** — Propose a bounded, read-only diagnostic check intended to
   reduce uncertainty.
7. **Review** — Present the investigation to a human, who confirms the root
   cause and decides whether any operational action should be taken.

## What makes RootLens different

- **Evidence provenance** — Facts, claims, timeline entries, and hypotheses
  reference stable evidence IDs.
- **Counter-evidence by design** — The system records facts that weaken a
  hypothesis instead of constructing a one-sided narrative.
- **Falsifiable hypotheses** — Proposed causes include assumptions and signals
  that would strengthen or disprove them.
- **Calibrated abstention** — Low-confidence routing and insufficient evidence
  lead to human review rather than forced answers.
- **Version-aware retrieval** — Stale, environment-mismatched, or
  version-incompatible operational documents are flagged or down-ranked.
- **Safe next checks** — Recommendations are specific, bounded, and read-only;
  they are never executed automatically.
- **Evaluation-first engineering** — Routing quality, extraction accuracy,
  retrieval recall, citation validity, faithfulness, latency, cost, and
  reliability are measured independently.

## Human-control boundary

RootLens supports investigation; it does not operate production systems.

The system may organize evidence, classify incidents, retrieve documents,
generate hypotheses, express uncertainty, and recommend diagnostic checks. A
human must confirm the root cause, execute queries, change severity or
ownership, communicate externally, deploy, roll back, modify configuration, or
perform remediation.

## Project scope

The portfolio version uses a synthetic six-service SaaS environment and
reproducible incident scenarios. Its first major outcome is a Dockerized,
evidence-grounded retrieval-augmented generation MVP with a typed API,
PostgreSQL persistence, calibrated routing, hybrid retrieval, automated
evaluation, and repeatable acceptance tests.

The broader project extends that foundation with controlled tool workflows,
human approval for consequential actions, expanded safety and reliability
testing, observability, deployment, and a documented operational runbook.

RootLens is a portfolio engineering project, not a production incident-response
service and not a substitute for experienced operational judgment.

## Intended outcome

RootLens aims to help an investigator answer five questions clearly:

1. What do we know?
2. What evidence supports it?
3. What are the most plausible explanations?
4. What evidence contradicts each explanation?
5. What is the safest next check that would reduce uncertainty?

Detailed user needs, product boundaries, and success criteria are documented in
the [customer discovery brief](docs/CUSTOMER_DISCOVERY.md).
