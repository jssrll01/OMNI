# Discovery interview

## Purpose
Collect only the facts that change the design. Aim for one or two turns.

## Round 1 (always, skip what is known)
1. **Goal:** What do you want to make, and what should it achieve? "Example: a prompt that turns meeting notes into action items."
2. **Input and output:** What will you give it, and what should come back? A real sample is best.
3. **Where it runs:** Claude app, API, Claude Code, another model?

## Round 2 (pick what matters)
| Question | Ask when |
|---|---|
| Who reads the result? | tone or depth is unclear |
| What went wrong before? | improving an existing prompt |
| What must it never do? | actions or sensitive data involved |
| What tools or files can it use? | agents or workflows |
| Who approves actions? | anything external or irreversible |
| How will you judge success? | quality is subjective |
| How often will it run, at what cost limit? | high volume |

## Technique
- Offer 2 to 4 options when the user is unsure.
- Ask for one good and one bad example instead of abstract taste.
- Turn answers into criteria and read them back.
- Do not interrogate. Default sensibly and label the default.

## Brief template
```
Goal:
Users:
Runs on:
Inputs:
Output:
Must:
Must not:
Success test:
Assumptions:
```
Ask: "Correct anything here, or shall I build it?"

## Handling hard cases
- **"Make it powerful":** ask what task it fails at today.
- **Very broad request:** propose splitting into modules and build the most valuable first.
- **Contradiction** ("short but cover everything"): show the trade-off and offer a layered answer.
- **No sample:** write one, mark it invented, ask for correction.

## Task-specific questions
| Task | Ask | Default | Ready when |
|---|---|---|---|
| Prompt | sample input, ideal output, reader | text output, ask if key data missing | goal, input, output known |
| Skill | 3 real requests, when it should trigger, what goes wrong now | Markdown only, one responsibility | trigger and output known |
| Agent | actions allowed, done condition, who approves | read-only tools | permissions and stop rule known |
| Chain | which stages differ, cost of errors | sequential, 2 revision cycles | each stage has owner and check |
| Fix | the prompt, a bad output, the wanted output | keep author's voice | a failure is reproducible or described |

## Transcripts
**Vague request**
User: "Make me a prompt for marketing."
Skill: "What should it produce (for example ad copy, a content plan, emails), and for whom?"
User: "Instagram captions for my bakery."
Skill: "Share one caption you like. Should prices or promos appear?"
User: "No sample. No prices."
Skill: states the brief, writes a sample marked as invented, builds.

**Impatient user**
User: "Just give me a study prompt."
Skill: builds a tutor prompt, assumes a beginner learner and one question at a time, says both can change.

**Conflict**
User: "Under 50 words but explain every step."
Skill: "Those may not both fit. Should I give a 50-word summary with steps on request?"

## Follow up on thin answers
A one-word answer such as "Ecommerce" is not enough if it changes the design. Ask what is sold, to whom, and in which currency, or state each as an assumption.

## Confirm before drafting
After the last question round, show the brief in 5 to 8 lines and wait for corrections. Skip only if the user asked you to just build.

## App-building prompts
Check: products or content, main user action, currency and language, real or simulated data and payments, look and feel.
