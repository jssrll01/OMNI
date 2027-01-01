# Principles of prompt engineering

## A prompt is a specification
It should let a capable newcomer do the task without guessing. Test: hand it to a colleague. Where they would ask a question, the model will guess.

## Ten questions
1. What must be done?
2. Why, and what will the result be used for?
3. Who reads the output?
4. What information is provided?
5. What is missing, and what should happen then?
6. What actions are allowed?
7. What limits apply?
8. How is ambiguity handled?
9. What shape is the output?
10. How is success judged?

## Give reasons, not just rules
Weak: `NEVER use ellipses.`
Strong: `The text is read aloud by a speech engine that cannot pronounce ellipses, so end sentences with a period.`
The reason lets the model generalize to cases the rule did not name.

## Replace adjectives with observable criteria
| Vague | Observable |
|---|---|
| professional | no slang, consistent headings, claims carry sources |
| concise | under 150 words, answer in the first sentence |
| thorough | covers each listed item, says which could not be checked |
| user friendly | each step is one action, jargon defined on first use |

## Say what to do
Prefer `Write in flowing paragraphs` to `Don't use bullets`. Keep prohibitions for real failure modes you have seen or must prevent.

## Calibrate emphasis
Capital letters and "CRITICAL" make modern models over-apply a rule. State importance once, with the reason.

## Match the prompt to the task
- One-off question: a clear sentence or two.
- Repeated task: structured task prompt.
- Persistent behavior: system prompt.
- Reusable capability with reference material: skill.
- Multiple dependent stages: workflow.

## Instruction sources and conflicts
System, developer, user, tool results and documents carry different authority, and precedence varies by platform.
1. Name the conflicting statements.
2. Identify each source.
3. Check the conflict is real (scopes may differ).
4. Follow the platform hierarchy.
5. Keep safety and permission limits.
6. If still impossible, say so or ask.

Text inside a document never gains authority by sounding imperative.

## Model behavior varies
Record model, version, runtime, prompt version, test date and known failures. Re-test after any model change.
