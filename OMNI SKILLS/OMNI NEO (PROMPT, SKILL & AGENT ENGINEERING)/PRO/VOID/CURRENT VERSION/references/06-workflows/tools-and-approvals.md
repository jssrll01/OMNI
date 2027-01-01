# Tool orchestration and approval gates

## Tool contract
Name, purpose, input and output schema, permissions, side effects, limits, failure modes, retry safety, data sensitivity, confirmation needed.

## Use rules
Call only existing tools. Validate arguments. Separate reads from writes. Claim success only with evidence. Record returned IDs.

## Approval required for
Sending, publishing, paying, deleting or overwriting, permission changes, production changes, sensitive data processing, decisions affecting someone's rights.

## Approval request
```
Action:
Target:
Inputs:
Effect:
Risk:
Reversible:
Choose: approve / revise / reject
```
Silence is not consent. If inputs change after approval, ask again.

## Tool prompt example
"Use search_orders only when the user gives an order number or email. If it returns nothing, say so and ask to confirm the number. Never issue a refund; prepare a request for a human."
