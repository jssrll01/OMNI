# Worked example: a small skill
Request: "A skill that writes bug reports from my rough notes."

```
---
name: bug-report-writer
description: Turns rough notes, logs or complaints into structured bug reports. Use when the user describes something broken and wants it filed or written up.
---
# Bug report writer
Ask only for missing reproduction steps or expected behavior.
Output: Title, Environment, Steps, Expected, Actual, Evidence, Severity with reason.
Write "not provided" for unknowns. Never invent versions or logs.
```
Tests: full notes; "app broken lol" (asks for steps); a log holding a password (redacts it).
