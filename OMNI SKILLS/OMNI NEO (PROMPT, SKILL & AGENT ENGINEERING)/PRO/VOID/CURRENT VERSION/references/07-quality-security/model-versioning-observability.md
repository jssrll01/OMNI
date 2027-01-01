# Model choice, versioning, observability

## Model selection
Compare on your own test set: pass rate, latency, cost per success, context size, tool and structured-output support. Start with a capable model to prove the task, then try cheaper ones. Check current documentation for features and model names; do not rely on memory.

Compatibility record: model, runtime, date, prompt version, dataset version, pass rate, limits.

## Versioning
Major: behavior or interface changes. Minor: new capability. Patch: fixes. Keep the prompt, schema and tests versioned together. Changelog: what, why, tests, risk, rollback. Pin model versions where possible.

## Observability
| Signal | Alert on |
|---|---|
| completion rate | drop from baseline |
| schema failures | any rise |
| retries and loops | over the cap |
| cost, latency | over budget |
| approval rejections | repeated cause |
Log IDs, state changes and tool calls; redact secrets and personal data.
