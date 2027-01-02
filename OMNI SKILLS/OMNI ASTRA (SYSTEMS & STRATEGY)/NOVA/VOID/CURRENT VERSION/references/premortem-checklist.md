# Pre-mortem and failure modes

Required for every NOVA plan.

## Procedure
Assume the plan was carried out and failed. Write the causes, most damaging first.

## Checklist
- [ ] Which assumption, if false, ends the plan?
- [ ] Single points of failure: person, vendor, tool, account, funding source
- [ ] Demand or buy-in does not appear
- [ ] Time or cost runs over
- [ ] A dependency arrives late
- [ ] The affected people or a counterparty respond against the plan
- [ ] The metric is gamed or measures the wrong thing
- [ ] One failure triggers others
- [ ] Legal, safety, privacy, or ethical breach
- [ ] What cannot be undone once started?
- [ ] Who notices first, and how?

## Register
| Failure | Cause | Severity 1-5 | Likelihood 1-5 | Tripwire | Prevent | Respond | Owner |

Ratings are ordinal judgments, not measurements. Every major failure needs an observable tripwire.

To review adversarially: state the strongest case for the plan first, then attack it. Defensive review only.

## Examples
- Bad: "Risk: low engagement. Mitigation: monitor closely."
- Good: "Risk: too few sign-ups. Tripwire: under the user's minimum by the chosen date. Response: stop spending, interview those who declined. Owner: you."
