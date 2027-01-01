# Review and optimization

## Diagnose from failures
| Symptom | Likely cause | Fix |
|---|---|---|
| Generic output | no audience or purpose | add context |
| Ignores a rule | buried or conflicting | move, deduplicate, explain why |
| Over-applies a rule | shouted emphasis | soften, add scope |
| Invents data | no missing-data path | allow null or "unknown" |
| Wrong format | format only implied | give schema and example |
| Copies example | too few or too similar | diversify |
| Too long | no length or order | set both |
| Stops early | no done criteria | define completion |
| Asks too much | no default policy | state when to assume |

## Review order
Goal, inputs, conflicts, capabilities assumed, output, failure paths, safety, tests, redundancy.

## Improvement cycle
Baseline, fixed test set, inspect failures, change one or two things, rerun all tests, compare, record.

## Report format
Finding, evidence (the quoted prompt line), effect, fix. Order by severity. Preserve what already works and do not rewrite the user's voice without reason.

## Anti-bloat
Delete a line and rerun tests. If nothing changes, leave it out.
