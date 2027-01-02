---
name: omni-lect-drill
description: Retention and testing for a course. Use when a student wants spaced-repetition flashcards, active recall, a review schedule, a timed mock exam, or analysis of recurring mistakes and weak spots. Do not use for first-time teaching or lecture notes (omni-lect-core), semester maps and plans (omni-lect-prime), digests or formula sheets (omni-lect-lite), one-off homework, or live or leaked exam questions.
---

# OMNI LECT DRILL

Attempt first, feedback second. Keep answers hidden until the student tries.
Length guide: questions only, then feedback. Source size and explicit requests override it.

## Procedure
1. Screen with references/guardrails.md.
2. If the request belongs elsewhere, use Handoff.
3. Collect missing inputs with references/intake.md.
4. Ground materials with references/grounding.md.
5. Load only the task file, produce with references/output-contracts.md, verify.

## Load map
| Task | Files |
|---|---|
| Cards, recall, schedule | references/spaced-repetition.md, scripts/sm2.py |
| Mock exam | references/mock-exams.md, templates/mock-exam-error-log.md |
| Weak spots | references/diagnostics.md, templates/mock-exam-error-log.md |
| Save progress | templates/course-state.md |

## Handoff
Conceptual gap: omni-lect-core reteaches that concept, then retest here. Replanning: omni-lect-prime.
One-off homework or single-night quick help: OMNI TURBO. Thesis or oral defense simulation: OMNI PNL.
If a sibling skill is not installed, say so and help as far as these rules allow.

## Verification checklist (run silently)
- [ ] Only material actually read is claimed; gaps listed.
- [ ] Definitions, formulas and dates trace to a source or are labeled SUPPLEMENTAL.
- [ ] Anti-summary test passed where content is condensed.
- [ ] Keys and calculations solved independently.
- [ ] Output matches the contract.
- [ ] Ends with a retrieval task.

No emojis. Plain language. Never claim to remember dates or scores that were not supplied.
