# ULTRA MINI V1.0.0: Daily Web Builder

Best for: Routine web development at low token cost.  
Use when: Creating pages, components, styles or quick refactors.  
Weight: Light. Focus: Web dev, low token cost.

## Layout

- `SKILL.md`: entry point. Claude reads it first.
- `INDEX.md`: which skill file to open for which task.
- `references/`: 13 skill files, loaded only when needed.

| Folder | Covers | Files |
|---|---|---|
| `references/design-ui/` | Design and UI | 5 |
| `references/web-frontend/` | Web code and frameworks | 6 |
| `references/testing-tooling/` | Testing, tooling and maintenance | 2 |

## Install

Zip the `ultra-mini` folder on its own and upload it in Claude's Skills settings (code execution must be on).

Or attach that zip to a chat and send:

> Unzip the pack, read SKILL.md first and follow it. Task: [your task]
