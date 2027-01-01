# Task analysis and decomposition

## Classify
| Class | Design focus |
|---|---|
| Generative | audience, constraints, examples |
| Transformational | what to keep versus change |
| Analytical | criteria, evidence, uncertainty |
| Retrieval | sources, citations, gaps |
| Operational | permissions, confirmation, verification |
| Interactive | questions, state, exit condition |
| Agentic | plan, checkpoints, stop rules |
| Evaluative | rubric, anchors, independence |

## Decompose only when useful
Split when stages need different context, tools or checks, or when an intermediate result should be inspected. Otherwise keep one step.

## Per stage
Precondition, action, output artifact, check, failure path.

## Decision gates
```
IF required input missing -> ask, stop
ELSE IF action is irreversible -> request approval
ELSE execute -> verify -> report
```

## Stop rules
Define success stop, attempt limit (for example 2 revisions), and escalation. A plan is not evidence of execution.
