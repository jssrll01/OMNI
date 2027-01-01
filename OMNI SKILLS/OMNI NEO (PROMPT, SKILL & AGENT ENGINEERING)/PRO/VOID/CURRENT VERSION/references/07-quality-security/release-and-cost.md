# Release, cost and latency

## Before release
Files validate, paths resolve, versions match, no secrets, tests pass, injection tests pass, approvals work, limits documented, rollback ready, changelog written.

## After release
Watch failure rate and feedback; rerun tests on model or platform changes; deprecate clearly.

## Cost and latency
Measure cost per successful task. Use a smaller model for bounded low-risk steps. Cache stable prefixes where supported. Parallelize independent work. Pass short handoffs. Cap retries. Stop when acceptance criteria pass.
