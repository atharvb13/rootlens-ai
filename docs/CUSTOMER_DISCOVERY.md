# RootLens AI Customer Discovery Brief

## Product hypothesis

RootLens AI is an evidence-grounded incident investigation copilot for a
fictional mid-size SaaS company. It helps an on-call engineer correlate alerts,
logs, metric summaries, deployment changes, runbooks, and historical incidents.
It produces an evidence-linked timeline, ranked and falsifiable root-cause
hypotheses, and a safe next diagnostic check. It does not replace the engineer
or take production actions.

## Fictional customer

Northstar Commerce operates a business-to-business commerce platform used by
hundreds of customers. Its engineering organization has approximately 80
engineers and runs six primary services:

- `gateway`: receives and routes public API requests;
- `auth`: authenticates users and issues access tokens;
- `catalog`: serves product and inventory data;
- `orders`: creates and manages customer orders;
- `payments`: communicates with the external payment provider;
- `notifications`: sends email and webhook notifications.

The services run in a production environment with centralized logs, metrics,
deployment records, service-specific runbooks, and an archive of incident
postmortems. The company has an on-call rotation but no dedicated 24-hour
operations center.

## Primary persona

The primary user is a software engineer serving a one-week on-call rotation.
The engineer knows one or two services deeply but may not understand every
dependency. During an incident, the engineer must quickly determine impact,
identify the likely owning team, gather evidence, form and test hypotheses, and
keep the incident commander informed.

The engineer needs a concise investigation workspace, not a conversational
system that hides its sources or presents guesses as facts.

## Current workflow

1. An alert arrives through the paging system.
2. The engineer checks dashboards to understand scope and severity.
3. They search logs across several services and compare timestamps manually.
4. They check recent deployments and configuration changes.
5. They search service runbooks and previous incident reports.
6. They form possible explanations and run diagnostic queries.
7. They share findings with the incident commander, who decides whether to
   mitigate, roll back, escalate, or continue investigating.
8. After recovery, the team writes a postmortem.

## Pain points

- Evidence is scattered across tools and must be correlated manually.
- Similar symptoms can have different causes, so keyword matching is
  insufficient.
- Engineers may anchor on the first plausible explanation and overlook
  counter-evidence.
- Runbooks may be stale or apply to a different service version or environment.
- Facts, assumptions, and hypotheses are easily mixed in status updates.
- Engineers unfamiliar with the affected service lose time deciding which
  diagnostic check will reduce uncertainty.
- Investigation quality is difficult to measure or reproduce after an incident.

## Available inputs

The Month 1 prototype will accept synthetic incident bundles containing:

- alert text, timestamps, severity signals, and affected resources;
- selected log events with stable evidence IDs;
- metric summaries and SLO symptoms;
- recent deployment and configuration changes;
- service ownership and dependency metadata;
- versioned runbook sections;
- compact historical incident reports and postmortems.

Every input used in an analysis must retain provenance and a stable evidence ID.

## Three primary use cases

### 1. Build an evidence-linked timeline

The engineer submits an incident bundle. RootLens extracts typed facts, orders
events by time, identifies missing or conflicting information, and links every
timeline entry to its source evidence.

Success means the timeline conforms to its schema, preserves provenance, and
does not invent events.

### 2. Produce ranked, falsifiable hypotheses

RootLens retrieves relevant runbooks and historical incidents, then returns a
small ranked list of possible root causes. Each hypothesis includes supporting
evidence, counter-evidence, assumptions, uncertainty, and citations to evidence
available in the supplied pack.

Success means every citation resolves, unsupported factual claims are absent,
and the system abstains when evidence is insufficient.

### 3. Recommend the next safe diagnostic check

For the leading hypotheses, RootLens recommends one bounded, read-only query or
observation that would most reduce uncertainty. It explains the expected result
and how that result would strengthen or weaken each relevant hypothesis.

Success means the recommendation is specific, read-only, relevant to the
available evidence, and never executed automatically.

## Product decision boundary

RootLens may:

- classify likely severity and owning service with calibrated confidence;
- request human review when routing confidence is low;
- extract facts and mark missing or conflicting information;
- retrieve and rank relevant documents;
- generate evidence-linked hypotheses and counter-evidence;
- recommend a bounded, read-only diagnostic check.

A human must:

- declare or close an incident;
- confirm the root cause;
- change severity or ownership when business context requires it;
- execute any diagnostic query against a real system;
- restart a service, modify configuration, deploy, roll back, or remediate;
- communicate externally or approve a customer-facing status update.

## Five explicit non-goals

1. RootLens will not execute production commands or diagnostic queries.
2. RootLens will not perform automatic remediation, deployment, or rollback.
3. RootLens will not replace the on-call engineer or incident commander.
4. RootLens will not claim a verified root cause solely from model output.
5. The portfolio version will not ingest real customer or private production
   telemetry.

## Success criteria

The Month 1 MVP is successful when it can:

- process synthetic incidents reproducibly from a clean checkout;
- produce valid structured extraction responses after validation and retry;
- ensure every cited evidence ID exists in the supplied evidence pack;
- avoid unsupported factual claims in five manually reviewed acceptance cases;
- report routing performance and show that accepted high-confidence predictions
  are more accurate than predictions overall;
- target retrieval recall@5 of at least 0.80 on the initial benchmark;
- expose latency, token usage, estimated cost, and evaluation results;
- start through Docker Compose and run all five acceptance scenarios.

## Scope validation

The problem is measurable through routing, extraction, retrieval, citation,
faithfulness, latency, cost, and reliability metrics. It can be demonstrated
with synthetic services, telemetry, runbooks, and incident histories. A useful
60-day implementation is feasible because Month 1 limits the product to
read-only analysis and Month 2 adds controlled workflows, broader evaluation,
deployment, and portfolio polish.

