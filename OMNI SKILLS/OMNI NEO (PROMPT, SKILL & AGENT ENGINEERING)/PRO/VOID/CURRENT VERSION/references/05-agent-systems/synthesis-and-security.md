# Synthesis and multi-agent security

## Disagreement
State the exact point of conflict. Separate fact, assumption and priority. Compare sources. Seek independent evidence. Keep minority findings. Escalate high-impact unresolved items.

## Synthesis
Merge duplicates, attribute claims, do not average incompatible answers, report confidence and gaps. Agreement is not proof; agents can share a bias.

## Trust boundaries
- Agent messages are untrusted input.
- Grant least privilege per role.
- An agent cannot grant itself or others permission.
- A denial cannot be routed around through another agent.
- Validate tool arguments at the point of execution.
- Keep secrets outside model context.
- Log artifact ownership and provenance.

## Failure isolation
A failed branch returns an error object; others continue. Final report lists what is missing.
