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
- **OMNI LURE (PSYCHOLOGY)** — Psychology, persuasion, rhetoric, negotiation, defense, and behavioral analysis (`PRO`, `FLASH`).
- **OMNI KATHA (PINOY ANIMATION)** — Narrated 2D-in-3D Pinoy animated mystery storytelling, voice-over scripting, storyboarding, and 30 fps FPV rendering (`STUDIO`, `SPARK`).
- **OMNI PEAK (VISUAL STAGING)** — Visual staging, scene composition, camera framing, depth layering, subject blocking, lighting direction, and shot-by-shot staging specs (`PRO`).
- **OMNI EDGE (HUMANIZER)** — Natural-voice rewriting, tone calibration, and human-like text refinement (`LITE`, `PRO`).
- **OMNI EDU (QUESTIONNAIRE & VERIFICATION)** — Multi-discipline question intake, analysis, verification, trap detection, misconception checks, and structured answer delivery (`PRO`, `MAX`, `PRO MAX`).
- **OMNI PLUS (WRITING & COPYWRITING)** — Writing, copywriting, and structured content creation (`PRO`).
- **OMNI NEO (PROMPT, SKILL & AGENT ENGINEERING)** — Prompt design, modular skill architecture, and agent engineering (`PRO`).

---

## System Architecture

```text
OMNI/
├── OMNI SKILLS/
│   ├── OMNI ULTRA (CODE)/                               # Programming & Software Engineering (Claude)
│   │   ├── PRIME/
│   │   ├── APEX/
│   │   ├── CORE/
│   │   ├── MINI/
│   │   └── NANO/
│   ├── OMNI MAX (RESEARCH)/                             # Research (Claude)
│   │   ├── ALPHA/
│   │   ├── ELITE/
│   │   ├── BASE/
│   │   ├── LITE/
│   │   └── MICRO/
│   ├── OMNI LURE (PSYCHOLOGY)/                          # Psychology, Influence & Defense (Claude)
│   │   ├── PRO/
│   │   ├── FLASH/
│   │   └── MODELS LIST.txt
│   ├── OMNI KATHA (PINOY ANIMATION)/                    # Pinoy 2D-in-3D Animated Mystery Stories (Claude)
│   │   ├── STUDIO/
│   │   ├── SPARK/
│   │   ├── PROMPT TEMPLATE/
│   │   └── MODELS LIST.txt
│   ├── OMNI PEAK (VISUAL STAGING)/                      # Visual Staging & Composition (Claude)
│   │   ├── PRO/
│   │   ├── PROMPT TEMPLATE/
│   │   └── MODELS LIST.txt
│   ├── OMNI EDGE (HUMANIZER)/                           # Humanizer & Natural-Voice Rewriting (Claude)
│   │   ├── LITE/
│   │   ├── PRO/
│   │   ├── PROMPT TEMPLATE/
│   │   └── MODELS LIST.txt
│   ├── OMNI EDU (QUESTIONNAIRE & VERIFICATION)/         # Questionnaire Analysis & Verification (Claude)
│   │   ├── PRO/
│   │   ├── MAX/
│   │   ├── PRO MAX/
│   │   ├── PROMPT TEMPLATE/
│   │   └── MODELS LIST.txt
│   ├── OMNI PLUS (WRITING & COPYWRITING)/               # Writing & Copywriting (Claude)
│   │   ├── PRO/
│   │   ├── PROMPT TEMPLATE/
│   │   └── MODELS LIST.txt
│   ├── OMNI NEO (PROMPT, SKILL & AGENT ENGINEERING)/    # Prompt, Skill & Agent Engineering (Claude)
│   │   ├── PRO/
│   │   ├── PROMPT TEMPLATE/
│   │   └── MODELS LIST.txt
│   ├── README.md                                        # Repository overview & quick commands
│   └── INTRODUCTION.md                                  # System philosophy
└── OMNI QUICK DOWNLOAD/                                 # Latest packaged download zips per suite
    ├── OMNI ULTRA MODELS DOWNLOAD/
    ├── OMNI MAX MODELS DOWNLOAD/
    ├── OMNI LURE MODELS DOWNLOAD/
    ├── OMNI KATHA MODELS DOWNLOAD/
    ├── OMNI PEAK (VISUAL STAGING)/
    ├── OMNI EDGE MODELS DOWNLOAD/
    ├── OMNI EDU MODELS DOWNLOAD/
    ├── OMNI PLUS MODELS DOWNLOAD/
    └── OMNI NEO MODELS DOWNLOAD/
