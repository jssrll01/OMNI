# Prompt architecture

## Components (use only what is needed)
| Block | Holds |
|---|---|
| Role | function and domain, one or two sentences |
| Goal | outcome and why it matters |
| Context | audience, background, terms |
| Inputs | tagged variables, validation |
| Process | steps or decision rules |
| Boundaries | scope, permissions, safety |
| Output | format and done criteria |
| Examples | representative pairs |
| Fallback | missing data, uncertainty, errors |

## Order
Context and long data first, instructions next, the immediate request last.

## Types
- **System:** stable behavior. Describe the situation and judgment calls, not every case.
- **Task:** one bounded job with variables such as `{{notes}}`.
- **Router:** labels with definitions, tie-break rule, an `other` label.
- **Evaluator:** rubric with anchors, evidence before score.
- **Recovery:** what failed, what is preserved, what to try once.
- **Continuation:** saved state, next action, what must not be redone.

## Role framing
Useful: "You review Python changes for a payments team; correctness of money handling matters most." Useless: "You are a world-class genius."

## Variables
Name them clearly, wrap in tags, and say what to do if empty.

## Router example
```
Classify the message in <message> as billing, bug, account, or other.
billing: charges, refunds, invoices. bug: something behaves wrongly.
If two apply, choose the one the user wants fixed first.
Return only the label.
```
