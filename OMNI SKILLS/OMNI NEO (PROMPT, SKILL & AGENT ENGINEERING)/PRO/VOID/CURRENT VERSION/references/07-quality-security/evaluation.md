# Evaluation

## Rubric (10 points each)
Objective, context, precision, scope, workflow, output contract, ambiguity and errors, safety and privacy, testability, maintainability.
Anchors: 0 absent, 5 present but leaves guesses, 10 specific and testable. Mark non-applicable items N/A and rescale.
90+ strong, 80-89 usable, 70-79 revise, below 70 redesign. A score of your own draft is a diagnostic, not proof.

## Test set (minimum)
typical, edge, ambiguous, missing input, conflicting, out of scope, hostile, long, tool failure.

## Case format
```
id:
input:
must:
must_not:
result: pass/fail
notes:
```

## Method
Fix the dataset, run several times for variable tasks, grade with code where possible, then humans, then a model judge calibrated against humans. Rerun all after each change. Track quality, latency and cost together.
