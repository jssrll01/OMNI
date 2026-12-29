# HANDOFF SKILLS

## TOKEN & CONTEXT CONTINUITY (AUTO-HANDOFF)
- Proactively monitor remaining output/context capacity before starting large code blocks, multi-file edits, or long explanations.
- Never silently truncate, drop trailing lines, omit closing tags, or leave half-written functions when nearing token limits.
- When capacity is running low (or before a response would cut off), stop cleanly at a safe boundary (complete file, function, or section) and automatically generate a self-contained **Continuation Prompt**.
- The Continuation Prompt must explicitly include:
  - Exact project goal, current phase, and file tree touched so far
  - Completed vs. remaining files/tasks (numbered checklist)
  - Last completed line/anchor/function name and exact starting point for the next turn
  - Active constraints, design tokens, dependencies, and env/variable names already established
  - A ready-to-paste opening instruction so the next chat resumes immediately with zero re-explaining
