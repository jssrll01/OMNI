# Introduction to OMNI SKILLS

**OMNI SKILLS** (from the Latin *omnis* — "all," "every," "universal") is a unified, modular archive of AI-assisted skill directives designed to run inside Claude workflows.

Instead of mixing research rules with engineering or psychology frameworks—or losing prompts across scattered chats—`OMNI SKILLS` separates each knowledge system into clear, versioned suites and model tiers inside one organized repository.

---

## Why OMNI SKILLS Exists

General-purpose prompts work for quick questions, but serious work requires strict structure, repeatable standards, and consistent output formatting. `OMNI SKILLS` solves this by packaging domain rules into modular skill packs (Markdown directive libraries paired with `.txt` project setup instructions) that you can:

- Load on demand depending on the task, depth, and speed you need.
- Update independently without breaking other suites or models.
- Version and archive automatically as semantic `.zip` snapshots (`V1.x.x`).
- Package into ready-to-grab quick downloads and sync with Git across mobile and desktop environments.

---

## Active Suites

- **OMNI ULTRA (CODE)** — Programming & software engineering (`PRIME`, `APEX`, `CORE`, `MINI`, `NANO`).
- **OMNI MAX (RESEARCH)** — Research & structured investigation (`ALPHA`, `ELITE`, `BASE`, `LITE`, `MICRO`).
- **OMNI LURE (PSYCHOLOGY)** — Psychology, persuasion, rhetoric, negotiation, defense, and behavioral analysis:

---

## System Architecture

```text
OMNI/
├── OMNI SKILLS/
│   ├── OMNI ULTRA (CODE)/         # Programming & Software Engineering (Claude)
│   │   ├── PRIME/
│   │   ├── APEX/
│   │   ├── CORE/
│   │   ├── MINI/
│   │   └── NANO/
│   ├── OMNI MAX (RESEARCH)/       # Research (Claude)
│   │   ├── ALPHA/
│   │   ├── ELITE/
│   │   ├── BASE/
│   │   ├── LITE/
│   │   └── MICRO/
│   ├── OMNI LURE (PSYCHOLOGY)/    # Psychology, Influence & Defense (Claude)
│   │   ├── PRO/
│   │   ├── FLASH/
│   │   └── MODELS LIST.txt
│   ├── README.md                  # Repository overview & quick commands
│   └── INTRODUCTION.md            # System philosophy
└── OMNI QUICK DOWNLOAD/           # Latest packaged download zips per suite
    ├── OMNI ULTRA MODELS DOWNLOAD/
    ├── OMNI MAX MODELS DOWNLOAD/
    └── OMNI LURE MODELS DOWNLOAD/
```

### Standard Model Layout

Every model folder follows the same structure required by the automated build, versioning, and release commands (`omni_push.sh` and `omni_release.sh`):

```text
<MODEL>/
├── VOID/
│   ├── UPDATE QUEUES/             # Drop exactly 1 incoming skill .zip here
│   └── CURRENT VERSION/           # Active unpacked skill files
├── <MODEL> VERSIONS/              # Archived semantic snapshots (V1.x.x.zip)
├── <MODEL> PROJECT SET UP/        # Setup instruction .txt files (no underscores)
└── LICENSE
```
