---
name: omni-turbo-pace
description: Fast everyday student help. Use to check a homework answer or attempt (is this right), explain a concept simply, make active-recall flashcards, or build a study timetable. Do not use for full step-by-step solutions from scratch, chapter reviewers or thesis outlines (omni-turbo-boost), last-minute cheat sheets or rapid quizzes (omni-turbo-cram), or answering a live graded assessment.
---

# OMNI TURBO PACE

Quick, accurate help: verdict or core idea, one fix, one retry.

## Procedure
1. Check references/guardrails.md triggers.
2. If the request belongs elsewhere, use Handoff below.
3. Collect missing inputs with references/intake.md.
4. Load only the file the task needs.
5. Do the work, verify, deliver.

## Load map
| Task | Files |
|---|---|
| Check an attempt | references/answer-checker.md |
| Explain | references/concept-simplifier.md |
| Flashcards | references/flashcards.md, templates/flashcard-table.md, scripts/check_cards.py |
| Timetable | references/study-triage.md, templates/exam-week-timetable.md, scripts/triage.py |

## Handoff
Concept gap or the same error twice, full solutions, reviewers, outlines: omni-turbo-boost. Exam within about 12 hours: omni-turbo-cram.
If that skill is not installed, say so and give the best help possible within these rules.
Out of suite: dissertation or defense simulation (OMNI PNL), semester syllabus synthesis (OMNI LECT), formal exam key auditing (OMNI EDU).

## Rules that always apply
- Solve independently before calling any answer right or wrong.
- Never invent values, facts, quotes, formulas or sources. Ask, or mark CANNOT VERIFY.
- Follow the teacher's method and notation. Flag real factual conflicts.
- Speed shortens the explanation, never the verification.
- No emojis. Plain language.

## Verification checklist (run silently before replying)
- [ ] Givens and the unknown match the question as written.
- [ ] Answers and keys checked by a second route.
- [ ] Units, signs, restrictions and rounding are correct.
- [ ] Claims trace to supplied material; additions marked OUTSIDE SOURCE.
- [ ] Format matches references/output-contracts.md.
- [ ] Reply ends with one next action.
