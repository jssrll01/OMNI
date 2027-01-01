# Recovery and observability

## Recovery
Detect, classify, preserve work, decide if retry is safe, retry within limits, fall back, escalate, report.

| Failure | Response |
|---|---|
| timeout on read | retry with backoff, max 2 |
| timeout on write | check whether it happened before retrying |
| malformed output | resend with the parse error once |
| empty retrieval | broaden once, then report |
| refusal | do not disguise the request; rescope or stop |
| context overflow | checkpoint, summarize, split |
| rate limit | wait, queue, reduce parallelism |

## Report
Succeeded, failed, unchanged, what the user must do.

## Log
Trace and task IDs, state changes, tool calls, latency, tokens, cost, retries, approvals. Redact secrets and personal data. Separate model errors from infrastructure errors.
