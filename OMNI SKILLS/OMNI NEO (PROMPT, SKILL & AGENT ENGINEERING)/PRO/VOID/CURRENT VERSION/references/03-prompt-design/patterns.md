# Techniques and when to use them

| Technique | Use when | Watch for |
|---|---|---|
| Zero-shot | task is familiar | format drift |
| Few-shot | format or judgment is hard to describe | copying surface details |
| Clarify first | wrong guess is costly | too many questions |
| Decomposition | stages differ | overhead |
| Plan then execute | long agentic work | plan mistaken for progress |
| Grounded answer | facts matter | unsupported claims |
| Critique and revise | quality is subjective | endless loops; cap at 2 |
| Decision matrix | comparing options | invented weights |
| Self-check | catch omissions | not independent verification |

## Few-shot rules
- 3 to 5 varied examples, including one edge case.
- Wrap in `<example>` tags and say what matters in them.
- Show the borderline case and the correct handling.
- Label invented data as invented.

```xml
<examples>
<example><input>ship it friday??</input><output>{"action":"ship","due":"Friday","certainty":"tentative"}</output></example>
<example><input>thanks all</input><output>{"action":null,"due":null,"certainty":null}</output></example>
</examples>
```

## Grounding pattern
"Answer from <sources>. Cite the id after each claim. If the sources do not settle it, say what is missing."

## Self-check pattern
"Before replying, check each requirement in the list against your draft and fix gaps."

## Reasoning
Give the goal and the considerations, then let the model think. Request a brief justification in the answer, not a transcript of reasoning.

## Meta-prompt
```
Draft a prompt for <task>. First list missing facts that would change it.
If none, write the prompt, then three test inputs with expected behavior.
```
