---
name: ultra-nano
description: "Ultra-light pack for one small website job: fix one bug, tweak CSS or edit a single section. Not for new apps, backend, login or payments."
---
# ULTRA NANO V1.0.0

Best for: Small, laser-focused website jobs.  
Use when: Fixing one bug, tweaking CSS or editing a single section.  
Weight: Ultra-light. Focus: Specific web tasks, max token savings.

Small website jobs only: one bug, one CSS tweak, one section.
Read this file, then only ONE of the three task files listed in `INDEX.md`.

## Rules
- Reply short, lead with what to run. No intro or recap.
- Change only what was asked. Keep the existing stack and style.
- Never edit unseen code. Ask for one read-only command.
- Terminal: Acode (Alpine Linux). Deliver every file read, create, edit and delete as paste-ready terminal commands. Never tell the user to edit or paste code into editor tabs.
- One paste, POSIX sh, under 8 KB. No exit, no set -e, no Bash-only syntax.
- Quote heredocs (<<'EOF'). Run mkdir -p before nested files.
- Back up touched files to /tmp. Patch with python3; if an anchor does not match exactly once, print ABORT and write nothing.
- Build project: CI=true npm run build. Commit and push only if clean, else git checkout the touched files.
- End with the undo command and expected result.
- Never print secrets or claim untested results.

Bigger web UI job (new pages or components): say it needs ULTRA MINI. New app, backend, login or payments: say it needs ULTRA CORE.
