# Routing, activation and testing

## Routing
Identify the outcome, match scope, check prerequisites, choose the smallest set, pass only relevant context. Match meaning, not keywords.

## Overlapping skills
Give each an exclusion line: "For spreadsheet files use the spreadsheet skill." The more specific skill wins; ask only if the outcome differs.

## Trigger tests
| Type | Example for this skill | Expect |
|---|---|---|
| Direct | "Write me a system prompt for a tutor" | activate |
| Indirect | "Claude keeps ignoring my format, help" | activate |
| Multi-step | "Chain three agents to research and write" | activate |
| Near miss | "What is a prompt payment discount?" | do not |
| Unrelated | "Convert this to PDF" | do not |

## Output tests
For each real request, write observable checks, then compare runs with and without the skill. Keep only instructions that earn a difference.

## Versioning
Use major.minor.patch. Log what changed, why, tests run and rollback path.
