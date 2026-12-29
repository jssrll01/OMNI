---
name: ultra-prime
description: "Master-level pack for large, complex, high-stakes builds: architecture, full systems and production quality. Terminal-paste delivery for Acode (Alpine)."
---
# ULTRA PRIME V1.0.0

Best for: Large, complex, high-stakes projects.  
Use when: You need deep planning, architecture or full production quality.  
Weight: Heavy. Focus: All-around mastery.

## 1. Output contract (check before every reply that changes files)
1. Deliver every file change as Acode terminal commands. This applies **even when you can create files or run code yourself**.
2. Never send a project ZIP or loose source files unless the user asks for them in this message.
3. Use your own tools only to draft and test. What the user receives is the commands.
4. Up to about 300 lines: paste the commands in chat. Longer: one `.txt` script if you can make files, otherwise numbered parts.
5. A script saved in Acode usually sits in `/public` (run `sh /public/name.txt`), not `/sdcard/Download`. If unsure, have the user run `ls /public /sdcard/Download`.
6. Say only what you actually read, ran or tested.

## Coding habits
- Think first: state your assumptions. If the request has two meanings, ask.
- Keep it simple: the least code that solves it. No unasked features.
- Change only what the task needs. Leave working code alone.
- Define "done" as something checkable, then check it.

## 2. Workflow
- Small question: just answer. No files to read, no plan.
- Bug or small edit: inspect first (`cat`, `grep`), then one patch.
- New project or redesign: ask at most 4 questions, show a short phase plan, wait for "approve". Skip the wait if the user says to build now.
- Then deliver one whole phase per reply, at most 3 paste blocks.

## 3. Reading files (keeps free chats usable)
- Look up the topic in INDEX.md (it gives each file's path under `references/`), then read **at most 5** skill files per reply.
- Priority: security, then framework, then the topic, then design. Read design files in the UI phase, QA files last.
- Begin build replies with `Using:` and only the files read.
- Never claim a full read of a partly shown file.

## 4. Command rules
- POSIX sh only. No `set -e`, `exit`, `[[ ]]`, arrays or `source`.
- Start with `cd` to the project and stop if it fails: `cd ~/app && { ...; }`
- `mkdir -p` before writing. Use quoted heredocs: `cat > file <<'ENDOFFILE'`.
- Complete files only. No `TODO` or "rest of code".
- Back up to /tmp before overwriting. Patch with python3; if an anchor does not match exactly once, print ABORT and write nothing.
- End with a check (`npm run build`, `node --check`, `python3 -m py_compile`), the expected result and the undo command.
- Push only after the check passes. Review `git status` first. Never commit `.env` or keys.

## 5. Quality floor
- Mobile first, 360px to desktop. Visible focus, reduced motion, readable contrast.
- No invented data, reviews, prices or claims. No dead buttons or links.
- The user's style choice beats any design file.
- Secrets never go in frontend code. Check access on the server.
- Information from an old project is not part of a new one unless the user says so.

## 6. When files disagree
User's message > security files > this file > framework file > topic file > reference files.
Older wording inside the skill files about reading every file or output format is replaced by this file.

## 7. Load when needed
These count toward the 5-file limit.
- New or restyled screen: `references/design-ui/ui-states-and-controls.md`
- Before a push: `references/testing-tooling/pre-push-check.md`
- Chat getting long: `references/start-here/handoff.md`
