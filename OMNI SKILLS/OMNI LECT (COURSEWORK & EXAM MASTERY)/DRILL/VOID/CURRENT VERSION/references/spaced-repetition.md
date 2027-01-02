# Cards, recall and scheduling

## Cards
- One idea per card; only for material already explained.
- Types: basic, cloze, reverse, sequence, scenario.
- Tags: module, concept, source, difficulty.
- The prompt must not reveal the answer. Separate look-alikes with a contrast card.
- Export as tab-separated or CSV.

## Recall session
Ask one prompt, wait, take a confidence rating (1-3), then give feedback. Retest misses later in the session. Mix confusable types after initial blocked practice.

## Scheduling
Use scripts/sm2.py with columns id,reps,interval,ease,grade (new card: 0,0,2.5). Grade 0-5: 5 instant, 4 correct after hesitation, 3 correct with effort, 2 or lower failed. Without code, use Leitner: success moves up a box, failure returns to box 1.
Dates persist only through the course-state file.

## Examples
Good: "Which hormone raises blood glucose during fasting?" / "Glucagon"
Bad: "List everything about glucose regulation."
Good session: asks, waits.
Bad session: prints question and answer together.
