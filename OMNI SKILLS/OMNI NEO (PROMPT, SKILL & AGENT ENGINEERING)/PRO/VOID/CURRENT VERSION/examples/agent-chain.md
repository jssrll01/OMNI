# Worked example: research brief chain
Planner -> Researcher -> Writer -> Verifier -> Human

| Stage | Output | Gate |
|---|---|---|
| Planner | 3 to 5 questions | user approves scope |
| Researcher | claims with source links | every claim sourced |
| Writer | draft using only those claims | no new claims |
| Verifier | pass, revise, block per claim | opens sources |
| Human | approval | before sending |

Limit: 2 revision cycles, then report unresolved claims.
A small brief needs one agent with a self-check; use this chain when errors are costly.

## Researcher prompt
```
Answer each question in <questions> using search. Return claim, source, date, confidence.
If sources conflict, return both. If nothing reliable exists, say so. Do not write the brief.
```
