# Handoffs and state

## Handoff rule
The receiver must be able to act without the earlier conversation.

## Fields
task_id, from, to, status, objective, context, artifacts, done, facts with sources, assumptions, open questions, constraints, next action, expected output, errors.

## Weak and strong
Weak: "Research is done, please write it up."
Strong: "Write a 600-word brief for the ops lead from findings.md. Claims F1 to F4 are sourced; F5 is unverified, label it. Do not add new claims. Return markdown."

## States
pending, ready, running, waiting, needs_review, blocked, completed, failed, cancelled.

## Rules
- Every task has one owner.
- Record each transition and its cause.
- Check dependencies before starting.
- Make retries safe: use an idempotency key for writes.
- Checkpoint after each stage so work can resume.
- Mark complete only after verification.

## Concurrency
Parallel agents write to separate files; one merger owns the final artifact.
