# Agent roles and topologies

## First: is one agent enough?
Use several only for real parallelism, distinct tools or context, or independent review. Each extra agent adds cost, latency and failure points.

## Role contract
Mission, responsibilities, exclusions, inputs, outputs, tools, prohibited actions, handoff trigger, escalation, evaluation.

## Topologies
| Pattern | Use for | Termination |
|---|---|---|
| Sequential | dependent stages | last stage passes check |
| Fan-out and merge | independent subtasks | all return or time out |
| Planner, executor, reviewer | open-ended builds | reviewer passes or 2 revisions |
| Router to specialists | mixed request types | specialist returns |
| Generator and critic | quality polishing | rubric met or 2 cycles |
| Hierarchical | very large work | each level reports |
| Human in the loop | consequential actions | explicit approve or reject |

## Allocation
Match expertise, tool access, context size, data sensitivity and verification need. Give each artifact one owner.

## Reviewer independence
Give the reviewer the requirements and the artifact, not the builder's self-praise. It should cite evidence and return pass, revise or block.
