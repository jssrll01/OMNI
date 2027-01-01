# Worked example: meeting notes to actions
Invented data.

**User:** "Make a prompt for my meeting notes."
**Skill asks:** What should come out? Who uses it? What if an owner is not named?
**User:** "A task table for my team. Leave owner blank."

**Delivered:**
```
<goal>Turn the notes into follow-ups my team can act on.</goal>
<notes>{{notes}}</notes>
List only tasks someone agreed or was asked to do. Ideas without commitment go under "Parked".
Table columns: Task, Owner, Due, Source line.
Leave Owner or Due blank if the notes do not say. Do not guess.
If there are no tasks, say "No action items found".
```
**Tests:** clear tasks (all rows), brainstorm only (none, ideas parked), "someone should fix it" (owner blank).
