# ULTRA NANO V1.0.0: Quick Website Tasks

Best for: Small, laser-focused website jobs.  
Use when: Fixing one bug, tweaking CSS or editing a single section.  
Weight: Ultra-light. Focus: Specific web tasks, max token savings.

## Layout

- `SKILL.md`: entry point. Claude reads it first.
- `INDEX.md`: which skill file to open for which task.
- `references/`: 3 skill files, loaded only when needed.

| Folder | Covers | Files |
|---|---|---|
| `references/design-ui/` | Design and UI | 1 |
| `references/web-frontend/` | Web code and frameworks | 1 |
| `references/testing-tooling/` | Testing, tooling and maintenance | 1 |

## Install

Zip the `ultra-nano` folder on its own and upload it in Claude's Skills settings (code execution must be on).

Or attach that zip to a chat and send:

> Unzip the pack, read SKILL.md first and follow it. Task: [your task]
