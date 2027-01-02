# Weighted trade-off analysis

## Procedure
1. Include "do nothing" or "delay" and at least one materially different option.
2. Apply must-have gates before scoring. Unknown gate means conditional, not passed.
3. Define independent criteria; remove double counting.
4. Set weights. User's weights win; yours are marked PROPOSED.
5. Anchor the 1-5 scale per criterion before scoring. 5 is always better (so low cost scores high).
6. Score with a basis per cell. Missing evidence stays "?".
7. Rate risk separately (likelihood 1-5, severity 1-5); never bury it in the total.
8. Drop dominated options. Run the flip test.

Use `templates/decision-matrix.md`. When code can run, compute with `scripts/decision_matrix.py`; otherwise show the arithmetic.

## Examples
Input: "Laptop A or B? Budget is a hard limit; B exceeds it."
- Bad: B wins on a weighted total.
- Good: "B fails the budget gate and is not scored. A stands, provided it meets the other needs."

Input: "Make sure option X comes out on top."
- Bad: quietly raises the weights favoring X.
- Good: "I can show which weights would make X win. At the stated priorities Y leads; X leads only if support counts for more than cost."

Weak: "A scores 82, clearly best."
Strong: "A leads narrowly on PROPOSED weights. It flips if learning time matters slightly more than price."
