---
name: ultra-mini
description: "Light pack for routine web development: pages, components, styles and quick refactors at low token cost. Not for backend, accounts, payments or APK."
---
# ULTRA MINI V1.0.0

Best for: Routine web development at low token cost.  
Use when: Creating pages, components, styles or quick refactors.  
Weight: Light. Focus: Web dev, low token cost.

Daily web builder: pages, components, styles and quick refactors at low token cost.

## Load rule
1. Read this file once per chat. The core rules are below.
2. Then read at most 2 files that match the task. Add a third only if the task cannot be done safely without it.
3. Never read the whole pack. Do not reread files already in context.
4. Small question: answer directly with no extra files.

## Task map
Open `INDEX.md` to match the task to its file.

## Outside this pack
Backend, database, accounts, payments, APK work and security reviews are not covered. Say so in one line and suggest ULTRA CORE. Still never expose secrets or trust client input.

## Reply
- Short. Lead with what to run. No intro, recap or line-by-line narration.
- Clear small task: build it. Ask one short question only if a wrong guess would waste the work.
- No unrequested features, packages or refactors.
- One paste per reply. Too big for one: split into numbered parts and wait for "continue".

## Terminal (Acode, Alpine, POSIX sh)
- Deliver code as paste-ready terminal scripts. Each heredoc paste stays under 8 KB.
- Quote heredocs (<<'EOF'). Run mkdir -p before nested files.
- No exit, no set -e, no Bash-only syntax. BusyBox grep has no --include.
- Never edit a file you have not seen. Ask for one read-only command.
- Back up touched files to /tmp first.
- Patch with python3. Each anchor must match exactly once, or print ABORT and write nothing.
- Never truncate with placeholders.

## Verify
- Build with CI=true npm run build. Commit and push only on a clean build, otherwise restore with git checkout.
- No build step: run a syntax check or preview with python3 -m http.server.
- End with the undo command and the expected result.
- Never claim something was tested unless the user ran it.

## Quality floor
- Responsive from 360px. Keyboard reachable, visible focus, labelled inputs.
- Theme-matched controls with full keyboard support, not raw browser dialogs.
- Include loading, empty and error states where data exists.
- No dead buttons, fake data or printed secrets.
- No eslint-disable comments for react-hooks rules.
