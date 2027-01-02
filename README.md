<div align="center">

<img src="CLIENT/public/omni_icon.jpg" alt="OMNI icon" width="160">

# OMNI

**Modular AI skill packs for coding, research, study, writing and creative work**

13 suites · 34 models · plain Markdown instructions · free for personal, educational and non-commercial use

[Website](https://jssrll01.github.io/OMNI/) · [Downloads](https://github.com/jssrll01/OMNI/releases) · [Report an issue](https://github.com/jssrll01/OMNI/issues) · [Legal](MORE/OMNI%20LEGALS)

</div>

---

## Table of contents

1. [Introduction](#introduction)
2. [Why OMNI](#why-omni)
3. [How OMNI works](#how-omni-works)
4. [Quick start](#quick-start)
5. [Installation guides](#installation-guides)
6. [Choosing a suite and model](#choosing-a-suite-and-model)
7. [Suite and model reference](#suite-and-model-reference)
8. [Getting better results](#getting-better-results)
9. [Combining suites](#combining-suites)
10. [Versions and updates](#versions-and-updates)
11. [Repository layout](#repository-layout)
12. [The OMNI website](#the-omni-website)
13. [Troubleshooting](#troubleshooting)
14. [FAQ](#faq)
15. [Compatibility](#compatibility)
16. [Feedback and update requests](#feedback-and-update-requests)
17. [License and legal](#license-and-legal)
18. [Glossary](#glossary)

---

## Introduction

**OMNI** takes its name from the Latin *omnis*, meaning "all" or "every".
It is a single, organised archive of AI skill packs that you load into an assistant such as Claude or Gemini.

A skill pack is a ZIP of written instructions. It tells the assistant how to approach one kind of work:
what to read first, how to structure the answer, what to check, and what it must not do.

OMNI is not an AI model and not an app you install. It does not run on its own.
It is the instructions you give to the assistant you already use.

The word "model" in this repository means a **tier of a skill pack**, such as ULTRA NANO or MAX ALPHA.
It does not mean a trained neural network.

OMNI is owned and maintained by **Jessrell Molon Custodio** ([@jssrll01](https://github.com/jssrll01)).

## Why OMNI

General prompts work for quick questions. Serious work needs repeatable standards.

- **One place.** No more prompts scattered across old chats.
- **Separated by field.** Research rules are not mixed with coding rules.
- **Sized by tier.** Small packs for small jobs, large packs for deep work.
- **Readable.** Instructions are Markdown and text files you can open and read.
- **Versioned.** Every pack carries a version number such as `V1.0.0`.
- **Independent.** One suite can be updated without changing the others.
- **Phone friendly.** Several packs are written with phone and free-tier use in mind.

### What OMNI does not promise

- It does not make an AI model smarter than it is.
- It does not guarantee correct answers. Check anything that matters.
- It does not replace a doctor, lawyer, financial adviser or teacher.
- Behaviour can differ between platforms and model versions.

## How OMNI works

### The short version

1. You choose a suite and a model tier.
2. You download the ZIP for the version you want.
3. You attach it to your AI assistant as a skill or project file.
4. You add the project instructions, if the pack provides them.
5. You ask for your task as usual.

### The flow

```text
 You ──► choose suite + tier ──► download ZIP ──► attach to AI assistant
                                                        │
                                                        ▼
                               assistant reads SKILL.md (rules and routing)
                                                        │
                                                        ▼
                               opens only the reference files the task needs
                                                        │
                                                        ▼
                                    answers in the pack's output format
```

### Inside a pack

| File or folder | Purpose |
| --- | --- |
| `SKILL.md` | The entry point: when to use the skill, core rules and routing. |
| `README.md` | A short description of the pack. |
| `INDEX.md` | A list of the reference files and what each covers. |
| `references/` | Detailed instructions, opened when a task needs them. |
| `templates/` | Reusable output shapes, such as note or timetable layouts. |
| `scripts/` | Small helper programs, in packs that need calculation or checks. |
| `tests/` | Example prompts for checking that a pack behaves as intended. |

Not every pack has every folder. Each model section below lists what its package actually contains.

### Why tiers exist

Every file an assistant reads uses part of its context and your usage allowance.
A six-file pack is cheap to load; a pack with over a hundred files covers much more but costs more.
Most packs read a small entry file first and then open only what the task calls for.
Pick the smallest tier that covers your job.

## Quick start

1. Open the [OMNI website](https://jssrll01.github.io/OMNI/) or the [releases page](https://github.com/jssrll01/OMNI/releases).
2. Pick a suite. If unsure, use the table in [Choosing a suite and model](#choosing-a-suite-and-model).
3. Download the ZIP. Release files are named like `OMNI_ULTRA_NANO_V1.0.0.zip`.
4. Unzip it. Inside you may find the skill ZIP, setup instructions, a prompt file and a license.
5. Attach the **skill ZIP** to your assistant.
6. Paste the prompt or setup instructions into the project instructions.
7. Send a first task, or ask: `Confirm <model name> is active.`

> A confirmation reply only shows the assistant saw the instruction. The real test is whether
> its answers follow the pack, for example by naming the files it actually read.

## Installation guides

### Claude: Projects

1. Create a new Project and name it after the model, for example `OMNI ULTRA APEX`.
2. Add the skill ZIP to the project files, or attach it in the first message of a chat.
3. Open the model's `PROMPT` or `PROJECT SET UP` file.
4. Copy its full contents into the project instructions.
5. Save, then start a new chat inside the project.
6. Keep one tier of a suite per project so instructions do not conflict.

### Claude: Skills

If your plan and app allow adding skills:

1. Download the inner skill ZIP, the one that contains `SKILL.md`.
2. Open the skills area of the app's settings and upload it.
3. Enable the skill.
4. Ask for a task that matches it, or mention the skill by name.

Menus and plan limits change over time, so follow what your app shows.

### Gemini and other assistants

1. Attach the ZIP if the assistant can open archives.
2. If it cannot, unzip it and attach `SKILL.md` and `INDEX.md` first.
3. Paste the prompt file into the system or custom instructions field.
4. Attach further reference files when the assistant asks for them.
5. Treat results as best effort: behaviour outside Claude may differ.

### Phone workflow (Android with Acode)

1. Download the ZIP in your browser.
2. Extract it with your file manager.
3. Upload the skill ZIP to your assistant's app or website.
4. For ULTRA, paste the setup instructions before your first coding task.
5. Copy each command block into the Acode terminal, one at a time.
6. Read the output before pasting the next block.
7. Keep the undo command until you have checked the result.

### Desktop editors

The packs are Markdown and text, so you can read them in VS Code, Acode or any editor.
Reading is encouraged. Editing is not permitted; see [License and legal](#license-and-legal).

## Choosing a suite and model

### By task

| I want to... | Suite | Start with |
| --- | --- | --- |
| fix a bug on my website | ULTRA | NANO |
| build a web app or APK | ULTRA | CORE |
| work on my thesis | MAX | BASE |
| format a citation | MAX | MICRO |
| understand behaviour or persuasion | LURE | FLASH |
| make an animated mystery story | KATHA | SPARK |
| stage app screenshots | PEAK | PRO |
| make text sound natural | EDGE | LITE |
| solve a questionnaire | EDU | PRO |
| survive tonight's exam | TURBO | CRAM |
| master a whole course | LECT | PRIME |
| rehearse my defense | PNL | CORE |
| make a hard decision | ASTRA | NOVA |
| write a system prompt | NEO | PRO |
| write sales copy | PLUS | PRO |

### By suite

| Suite | Focus | Models |
| --- | --- | --- |
| ULTRA | Programming and software engineering | PRIME, APEX, CORE, MINI, NANO |
| MAX | Research, study and academic writing | ALPHA, ELITE, BASE, LITE, MICRO |
| LURE | Psychology, influence, rhetoric and defense | PRO, FLASH |
| KATHA | Narrated Pinoy animated mystery stories | STUDIO, SPARK |
| PEAK | Screenshot staging and visual composition | PRO |
| EDGE | Natural-voice rewriting | LITE, PRO |
| EDU | Question solving and answer checking | PRO, MAX, PRO MAX |
| TURBO | Everyday student survival | BOOST, PACE, CRAM |
| LECT | Long-term coursework mastery | PRIME, CORE, DRILL, LITE |
| PNL | Thesis and panel defense preparation | PRIME, CORE, LITE |
| ASTRA | Systems thinking and decisions | NOVA, HALO |
| NEO | Prompts, skills and agents | PRO |
| PLUS | Writing and copywriting | PRO |

### Three rules of thumb

1. Start small. Move up a tier only when the answer lacks depth.
2. Use one tier of a suite at a time.
3. Start a new chat or project when you switch suites.

---

## Suite and model reference

Package contents below were read from the skill ZIPs in this repository at the time of writing.
Example prompts are suggestions; adapt them to your task.

### 1. OMNI ULTRA (CODE)

*Programming and software engineering*

ULTRA is the coding suite. Its tiers scale from a one-line CSS fix to a multi-part production build. The setup files are written for people who code on a phone with the Acode terminal (Alpine Linux), so file changes come back as copy-and-paste terminal commands.

[Browse the suite folder](OMNI%20SKILLS/OMNI%20ULTRA%20%28CODE%29)

**Which model?**

| Situation | Model |
| --- | --- |
| Fix one bug or tweak CSS | NANO |
| Build pages or components | MINI |
| Full web app or APK | CORE |
| Complete result at low cost | APEX |
| Large, high-stakes build | PRIME |

**Tips for this suite**

- Send the exact error message and the file that fails.
- Say which folder your project is in.
- Say "approve" only after you have read the plan.
- Ask for the run command, the expected result and how to undo.

#### OMNI ULTRA PRIME

**Tier:** Master, heavy

**Best for:** Large, complex, high-stakes builds: architecture, full systems, production quality.

**Not meant for:** Small fixes; it loads far more than they need.

**Package:** `ULTRA_PRIME_V1.0.0.zip`, 130 files
- Top level: `INDEX.md`, `README.md`, `SKILL.md`
- `references/`: 127 files

**Set up**

1. [Open the model folder](OMNI%20SKILLS/OMNI%20ULTRA%20%28CODE%29/PRIME) or download it from the releases.
2. Attach `ULTRA_PRIME_V1.0.0.zip` (or the newer version you downloaded).
3. Follow [ULTRA PRIME SET UP INSTRUCTION.txt](OMNI%20SKILLS/OMNI%20ULTRA%20%28CODE%29/PRIME/PRIME%20PROJECT%20SET%20UP/ULTRA%20PRIME%20SET%20UP%20INSTRUCTION.txt).
4. Check with: `Confirm OMNI ULTRA PRIME is active.`

**Example prompts**

```text
Plan a multi-user booking system in phases. Wait for my approve before building.

Review this architecture and list the three riskiest decisions.
```

#### OMNI ULTRA APEX

**Tier:** Complete, token saver

**Best for:** Complete end-to-end results at low cost.

**Not meant for:** Tiny one-file tweaks, where NANO is cheaper.

**Package:** `ULTRA_APEX_V1.0.0.zip`, 128 files
- Top level: `INDEX.md`, `README.md`, `SKILL.md`
- `references/`: 125 files

**Set up**

1. [Open the model folder](OMNI%20SKILLS/OMNI%20ULTRA%20%28CODE%29/APEX) or download it from the releases.
2. Attach `ULTRA_APEX_V1.0.0.zip` (or the newer version you downloaded).
3. Follow [ULTRA APEX SET UP INSTRUCTION.txt](OMNI%20SKILLS/OMNI%20ULTRA%20%28CODE%29/APEX/APEX%20PROJECT%20SET%20UP/ULTRA%20APEX%20SET%20UP%20INSTRUCTION.txt).
4. Check with: `Confirm OMNI ULTRA APEX is active.`

**Example prompts**

```text
Fix the model list on my website. Read the code first, change only that.

Add offline support to my web app. Give paste-ready commands.
```

#### OMNI ULTRA CORE

**Tier:** Web and Android APK, heavy

**Best for:** Serious web development and APK work: features, APIs, UI systems, mobile apps.

**Not meant for:** Single-section edits.

**Package:** `ULTRA_CORE_V1.0.0.zip`, 116 files
- Top level: `INDEX.md`, `README.md`, `SKILL.md`
- `references/`: 113 files

**Set up**

1. [Open the model folder](OMNI%20SKILLS/OMNI%20ULTRA%20%28CODE%29/CORE) or download it from the releases.
2. Attach `ULTRA_CORE_V1.0.0.zip` (or the newer version you downloaded).
3. Follow [ULTRA CORE SET UP INSTRUCTION.txt](OMNI%20SKILLS/OMNI%20ULTRA%20%28CODE%29/CORE/CORE%20PROJECT%20SET%20UP/ULTRA%20CORE%20SET%20UP%20INSTRUCTION.txt).
4. Check with: `Confirm OMNI ULTRA CORE is active.`

**Example prompts**

```text
Wrap my web app as an Android APK. Tell me what I need first.

Add a REST endpoint and a screen that uses it.
```

#### OMNI ULTRA MINI

**Tier:** Daily web, light

**Best for:** Routine pages, components, styles and quick refactors.

**Not meant for:** Backend, accounts, payments or APK work.

**Package:** `ULTRA_MINI_V1.0.0.zip`, 16 files
- Top level: `INDEX.md`, `README.md`, `SKILL.md`
- `references/`: 13 files

**Set up**

1. [Open the model folder](OMNI%20SKILLS/OMNI%20ULTRA%20%28CODE%29/MINI) or download it from the releases.
2. Attach `ULTRA_MINI_V1.0.0.zip` (or the newer version you downloaded).
3. Follow [ULTRA MINI SET UP INSTRUCTION.txt](OMNI%20SKILLS/OMNI%20ULTRA%20%28CODE%29/MINI/MINI%20PROJECT%20SET%20UP/ULTRA%20MINI%20SET%20UP%20INSTRUCTION.txt).
4. Check with: `Confirm OMNI ULTRA MINI is active.`

**Example prompts**

```text
Create a responsive pricing section in my page.

Refactor this component without changing how it looks.
```

#### OMNI ULTRA NANO

**Tier:** Quick tasks, ultra-light

**Best for:** One small website job: a bug, a CSS tweak, or one section.

**Not meant for:** New apps, backend, login or payments.

**Package:** `ULTRA_NANO_V1.0.0.zip`, 6 files
- Top level: `INDEX.md`, `README.md`, `SKILL.md`
- `references/`: 3 files

**Set up**

1. [Open the model folder](OMNI%20SKILLS/OMNI%20ULTRA%20%28CODE%29/NANO) or download it from the releases.
2. Attach `ULTRA_NANO_V1.0.0.zip` (or the newer version you downloaded).
3. Follow [ULTRA NANO SET UP INSTRUCTION.txt](OMNI%20SKILLS/OMNI%20ULTRA%20%28CODE%29/NANO/NANO%20PROJECT%20SET%20UP/ULTRA%20NANO%20SET%20UP%20INSTRUCTION.txt).
4. Check with: `Confirm OMNI ULTRA NANO is active.`

**Example prompts**

```text
The menu button does nothing on mobile. Here is the code.

Make these cards scroll sideways in one line.
```

[Back to top](#omni)

---

### 2. OMNI MAX (RESEARCH)

*Research, study and academic writing*

MAX is the research suite. It covers everything from checking one citation to publication-grade, multidisciplinary work. Its setup files tell the assistant never to invent sources, authors, DOIs, quotes, data or results, and to mark what it could not verify.

[Browse the suite folder](OMNI%20SKILLS/OMNI%20MAX%20%28RESEARCH%29)

**Which model?**

| Situation | Model |
| --- | --- |
| Citation, grammar or search string | MICRO |
| Drafting, slides or exam plan | LITE |
| Full thesis, statistics or literature review | BASE |
| Full scope with fewer tokens | ELITE |
| Everything, including math, grants and IP | ALPHA |

**Tips for this suite**

- Give your school or journal format guide when it matters.
- Paste the actual source text instead of describing it.
- Treat any item marked unverified as something you must check.
- Check your school or workplace rules on AI help before using it on assessed work.

#### OMNI MAX ALPHA

**Tier:** Master, heavy

**Best for:** High-stakes, multidisciplinary or publication-grade work, including statistics, math, education, grants and IP.

**Not meant for:** Quick checks; it is the largest MAX pack.

**Package:** `MAX_ALPHA_V1.0.0.zip`, 153 files
- Top level: `INDEX.md`, `README.md`, `SKILL.md`
- `references/`: 150 files

**Set up**

1. [Open the model folder](OMNI%20SKILLS/OMNI%20MAX%20%28RESEARCH%29/ALPHA) or download it from the releases.
2. Attach `MAX_ALPHA_V1.0.0.zip` (or the newer version you downloaded).
3. Paste [PROMPT.txt](OMNI%20SKILLS/OMNI%20MAX%20%28RESEARCH%29/ALPHA/ALPHA%20PROMPT/PROMPT.txt) into your project instructions.
4. Follow [MAX ALPHA SET UP INSTRUCTION.txt](OMNI%20SKILLS/OMNI%20MAX%20%28RESEARCH%29/ALPHA/ALPHA%20PROJECT%20SET%20UP/MAX%20ALPHA%20SET%20UP%20INSTRUCTION.txt).
5. Check with: `Confirm OMNI MAX ALPHA is active.`

**Example prompts**

```text
Critique my methodology chapter. Give a short plan first.

Help me structure a grant proposal for this study.
```

#### OMNI MAX ELITE

**Tier:** Complete, lower token cost

**Best for:** Full academic coverage in a distilled form.

**Not meant for:** Single micro-tasks, where MICRO is enough.

**Package:** `MAX_ELITE_V1.0.0.zip`, 151 files
- Top level: `INDEX.md`, `README.md`, `SKILL.md`
- `references/`: 148 files

**Set up**

1. [Open the model folder](OMNI%20SKILLS/OMNI%20MAX%20%28RESEARCH%29/ELITE) or download it from the releases.
2. Attach `MAX_ELITE_V1.0.0.zip` (or the newer version you downloaded).
3. Paste [PROMPT.txt](OMNI%20SKILLS/OMNI%20MAX%20%28RESEARCH%29/ELITE/ELITE%20PROMPT/PROMPT.txt) into your project instructions.
4. Follow [MAX ELITE SET UP INSTRUCTION.txt](OMNI%20SKILLS/OMNI%20MAX%20%28RESEARCH%29/ELITE/ELITE%20PROJECT%20SET%20UP/MAX%20ELITE%20SET%20UP%20INSTRUCTION.txt).
5. Check with: `Confirm OMNI MAX ELITE is active.`

**Example prompts**

```text
Synthesise these five abstracts and mark what is unverified.

Help me choose a statistical test for this design.
```

#### OMNI MAX BASE

**Tier:** Research and thesis workhorse

**Best for:** Theses, capstones, journal articles, reviews, sampling, statistics, ethics and defense.

**Not meant for:** Math, grants or IP work; use ALPHA.

**Package:** `MAX_BASE_V1.0.0.zip`, 95 files
- Top level: `INDEX.md`, `README.md`, `SKILL.md`
- `references/`: 92 files

**Set up**

1. [Open the model folder](OMNI%20SKILLS/OMNI%20MAX%20%28RESEARCH%29/BASE) or download it from the releases.
2. Attach `MAX_BASE_V1.0.0.zip` (or the newer version you downloaded).
3. Paste [PROMPT.txt](OMNI%20SKILLS/OMNI%20MAX%20%28RESEARCH%29/BASE/BASE%20PROMPT/PROMPT.txt) into your project instructions.
4. Follow [MAX BASE SET UP INSTRUCTION.txt](OMNI%20SKILLS/OMNI%20MAX%20%28RESEARCH%29/BASE/BASE%20PROJECT%20SET%20UP/MAX%20BASE%20SET%20UP%20INSTRUCTION.txt).
5. Check with: `Confirm OMNI MAX BASE is active.`

**Example prompts**

```text
Build a literature review outline from my sources.

Check whether my sample size reasoning holds.
```

#### OMNI MAX LITE

**Tier:** Daily academic builder

**Best for:** Writing, editing, literature basics, slides and exam preparation.

**Not meant for:** Full statistics, thesis chapters or systematic reviews.

**Package:** `MAX_LITE_V1.0.0.zip`, 21 files
- Top level: `INDEX.md`, `README.md`, `SKILL.md`
- `references/`: 18 files

**Set up**

1. [Open the model folder](OMNI%20SKILLS/OMNI%20MAX%20%28RESEARCH%29/LITE) or download it from the releases.
2. Attach `MAX_LITE_V1.0.0.zip` (or the newer version you downloaded).
3. Paste [PROMPT.txt](OMNI%20SKILLS/OMNI%20MAX%20%28RESEARCH%29/LITE/LITE%20PROMPT/PROMPT.txt) into your project instructions.
4. Follow [MAX LITE SET UP INSTRUCTION.txt](OMNI%20SKILLS/OMNI%20MAX%20%28RESEARCH%29/LITE/LITE%20PROJECT%20SET%20UP/MAX%20LITE%20SET%20UP%20INSTRUCTION.txt).
5. Check with: `Confirm OMNI MAX LITE is active.`

**Example prompts**

```text
Tighten this paragraph but keep my voice.

Turn these notes into a ten-slide outline.
```

#### OMNI MAX MICRO

**Tier:** Quick single tasks

**Best for:** Citations, grammar, search strings, screening, terms and titles.

**Not meant for:** Long drafting or analysis.

**Package:** `MAX_MICRO_V1.0.0.zip`, 11 files
- Top level: `INDEX.md`, `README.md`, `SKILL.md`
- `references/`: 8 files

**Set up**

1. [Open the model folder](OMNI%20SKILLS/OMNI%20MAX%20%28RESEARCH%29/MICRO) or download it from the releases.
2. Attach `MAX_MICRO_V1.0.0.zip` (or the newer version you downloaded).
3. Paste [PROMPT.txt](OMNI%20SKILLS/OMNI%20MAX%20%28RESEARCH%29/MICRO/MICRO%20PROMPT/PROMPT.txt) into your project instructions.
4. Follow [MAX MICRO SET UP INSTRUCTION.txt](OMNI%20SKILLS/OMNI%20MAX%20%28RESEARCH%29/MICRO/MICRO%20PROJECT%20SET%20UP/MAX%20MICRO%20SET%20UP%20INSTRUCTION.txt).
5. Check with: `Confirm OMNI MAX MICRO is active.`

**Example prompts**

```text
Format this reference in APA.

Write a database search string for my research question.
```

[Back to top](#omni)

---

### 3. OMNI LURE (PSYCHOLOGY)

*Psychology, influence, rhetoric and defense*

LURE covers why people think, feel and act the way they do: persuasion and rhetoric, negotiation and conflict, leadership and group behaviour, and how to recognise and resist manipulation.

[Browse the suite folder](OMNI%20SKILLS/OMNI%20LURE%20%28PSYCHOLOGY%29)

**Which model?**

| Situation | Model |
| --- | --- |
| Deep, multi-angle or long-form work | PRO |
| Fast replies and low token use | FLASH |

**Tips for this suite**

- Describe the audience, the goal and what you have already tried.
- Use influence techniques honestly and never against someone's interest.
- LURE output is not therapy, diagnosis or professional advice.

#### OMNI LURE PRO

**Tier:** Full reference library

**Best for:** Deep analysis, strategy, persuasive writing and negotiation, with 87 reference modules in 32 domains.

**Not meant for:** Quick chats, where FLASH is lighter.

**Package:** `LURE_PRO_V1.0.0.zip`, 90 files
- Top level: `INDEX.md`, `README.md`, `SKILL.md`
- `references/`: 87 files

**Set up**

1. [Open the model folder](OMNI%20SKILLS/OMNI%20LURE%20%28PSYCHOLOGY%29/PRO) or download it from the releases.
2. Attach `LURE_PRO_V1.0.0.zip` (or the newer version you downloaded).
3. Paste [PROMPT.txt](OMNI%20SKILLS/OMNI%20LURE%20%28PSYCHOLOGY%29/PRO/PRO%20PROMPT/PROMPT.txt) into your project instructions.
4. Follow [LURE PRO SET UP INSTRUCTION.txt](OMNI%20SKILLS/OMNI%20LURE%20%28PSYCHOLOGY%29/PRO/PRO%20PROJECT%20SET%20UP/LURE%20PRO%20SET%20UP%20INSTRUCTION.txt).
5. Check with: `Confirm OMNI LURE PRO is active.`

**Example prompts**

```text
Analyse why this announcement upset my team and suggest a better one.

Prepare me for a salary negotiation.
```

#### OMNI LURE FLASH

**Tier:** Fast and lightweight

**Best for:** Quick questions and short tasks with very little context loaded.

**Not meant for:** Forensic or multi-angle analysis.

**Package:** `LURE_FLASH_V1.0.0.zip`, 3 files
- Top level: `INDEX.md`, `README.md`, `SKILL.md`

**Set up**

1. [Open the model folder](OMNI%20SKILLS/OMNI%20LURE%20%28PSYCHOLOGY%29/FLASH) or download it from the releases.
2. Attach `LURE_FLASH_V1.0.0.zip` (or the newer version you downloaded).
3. Paste [FLASH PROMPT.txt](OMNI%20SKILLS/OMNI%20LURE%20%28PSYCHOLOGY%29/FLASH/FLASH%20PROMPT/FLASH%20PROMPT.txt) into your project instructions.
4. Check with: `Confirm OMNI LURE FLASH is active.`

**Example prompts**

```text
Why do people delay decisions? Answer briefly.

Make this pitch opener stronger and stay honest.
```

[Back to top](#omni)

---

### 4. OMNI KATHA (PINOY ANIMATION)

*Narrated Pinoy animated mystery stories*

KATHA helps produce narrated Pinoy mystery stories in a 2D cartoon character style, in Tagalog, English or another language. SPARK is for drafting and STUDIO is for production.

[Browse the suite folder](OMNI%20SKILLS/OMNI%20KATHA%20%28PINOY%20ANIMATION%29)

**Which model?**

| Situation | Model |
| --- | --- |
| Brainstorming and scripting | SPARK |
| Storyboard and final video | STUDIO |

**Tips for this suite**

- Activate only one KATHA model at a time.
- Draft in SPARK, lock the handoff package, deactivate SPARK, then activate STUDIO.
- For STUDIO, check `python3 --version && ffmpeg -version` first.
- The shared prompt template and guide are in the suite's `PROMPT TEMPLATE` folder.

#### OMNI KATHA STUDIO

**Tier:** Full production

**Best for:** Story idea to voice-over script, storyboard image and final 30 fps MP4 with FPV-style rendering.

**Not meant for:** Environments without Python 3 and FFmpeg.

**Package:** `KATHA_STUDIO_V1.0.0.zip`, 23 files
- Top level: `ANIMATION.md`, `CAMERA.md`, `SKILL.md`, `STYLE.md`
- `assets/`: 6 files
- `examples/`: 3 files
- `scripts/`: 10 files
- Helper scripts: `characters.py`, `drone3d.py`, `fpv.py`, `fpv_continuous.py`, `pamilya_style.py`, `render.py`, `render3d.py`, `sets.py`

**Set up**

1. [Open the model folder](OMNI%20SKILLS/OMNI%20KATHA%20%28PINOY%20ANIMATION%29/STUDIO) or download it from the releases.
2. Attach `KATHA_STUDIO_V1.0.0.zip` (or the newer version you downloaded).
3. Paste [PROMPT.txt](OMNI%20SKILLS/OMNI%20KATHA%20%28PINOY%20ANIMATION%29/STUDIO/STUDIO%20PROMPT/PROMPT.txt) into your project instructions.
4. Follow [KATHA STUDIO SET UP INSTRUCTION.txt](OMNI%20SKILLS/OMNI%20KATHA%20%28PINOY%20ANIMATION%29/STUDIO/STUDIO%20PROJECT%20SET%20UP/KATHA%20STUDIO%20SET%20UP%20INSTRUCTION.txt).
5. Check with: `Confirm OMNI KATHA STUDIO is active.`

**Example prompts**

```text
Take this 2-scene handoff and give me the storyboard breakdown and render steps.

Draft the voice-over in Tagalog for this mystery.
```

#### OMNI KATHA SPARK

**Tier:** Fast, lightweight

**Best for:** Pitches, voice-over drafts, character and setting notes, rough camera outlines. Its setup file describes it as text-only with no installs. The shipped package also contains Python scripts for quick 2D cartoon video, which need an environment that can run Python.

**Not meant for:** Full production renders; use STUDIO.

**Package:** `KATHA_SPARK_V1.0.0.zip`, 5 files
- Top level: `SKILL.md`
- `scripts/`: 4 files
- Helper scripts: `characters.py`, `pamilya_style.py`, `sets.py`, `spark.py`

**Set up**

1. [Open the model folder](OMNI%20SKILLS/OMNI%20KATHA%20%28PINOY%20ANIMATION%29/SPARK) or download it from the releases.
2. Attach `KATHA_SPARK_V1.0.0.zip` (or the newer version you downloaded).
3. Paste [SPARK PROMPT.txt](OMNI%20SKILLS/OMNI%20KATHA%20%28PINOY%20ANIMATION%29/SPARK/SPARK%20PROMPT/SPARK%20PROMPT.txt) into your project instructions.
4. Follow [KATHA SPARK SET UP INSTRUCTION.txt](OMNI%20SKILLS/OMNI%20KATHA%20%28PINOY%20ANIMATION%29/SPARK/SPARK%20PROJECT%20SET%20UP/KATHA%20SPARK%20SET%20UP%20INSTRUCTION.txt).
5. Check with: `Confirm OMNI KATHA SPARK is active.`

**Example prompts**

```text
Pitch three mystery stories set in a fishing village.

Write a 60-second voice-over script with a twist.
```

[Back to top](#omni)

---

### 5. OMNI PEAK (VISUAL STAGING)

*Screenshot staging and visual composition*

PEAK turns app, web or game screenshots into showcase images such as store screenshots, portfolio shots, hero images, social posts and device mockups. It also produces staging specs: focal point, depth layers, subject blocking, camera framing and lighting.

[Browse the suite folder](OMNI%20SKILLS/OMNI%20PEAK%20%28VISUAL%20STAGING%29)

**Which model?**

| Situation | Model |
| --- | --- |
| Any staging or showcase task | PRO |

**Tips for this suite**

- Attach full-resolution screenshots.
- State the target size or platform.
- Say which screen should be the focal point.

#### OMNI PEAK PRO

**Tier:** Visual staging system

**Best for:** Scene composition, camera framing, depth layering, lighting direction, shot lists and screenshot showcases. Includes a Python renderer.

**Not meant for:** Photo retouching or general illustration.

**Package:** `PEAK_PRO_V1.0.0.zip`, 33 files
- Top level: `INDEX.md`, `README.md`, `SKILL.md`
- `references/`: 28 files
- `scripts/`: 2 files
- Helper scripts: `selftest.py`, `stage.py`

**Set up**

1. [Open the model folder](OMNI%20SKILLS/OMNI%20PEAK%20%28VISUAL%20STAGING%29/PRO) or download it from the releases.
2. Attach `PEAK_PRO_V1.0.0.zip` (or the newer version you downloaded).
3. Paste [PROMPT.txt](OMNI%20SKILLS/OMNI%20PEAK%20%28VISUAL%20STAGING%29/PRO/PRO%20PROMPT/PROMPT.txt) into your project instructions.
4. Follow [PEAK PRO SET UP INSTRUCTION.txt](OMNI%20SKILLS/OMNI%20PEAK%20%28VISUAL%20STAGING%29/PRO/PRO%20PROJECT%20SET%20UP/PEAK%20PRO%20SET%20UP%20INSTRUCTION.txt).
5. Check with: `Confirm OMNI PEAK PRO is active.`

**Example prompts**

```text
Stage these three screenshots as a landing page hero.

Stage a 9:16 keyframe of a lone figure under a flickering streetlight in a rainy alley at 2 AM.
```

[Back to top](#omni)

---

### 6. OMNI EDGE (HUMANIZER)

*Natural-voice rewriting*

EDGE rewrites stiff or generic text into natural writing while keeping the meaning the same, at the writing level you choose.

[Browse the suite folder](OMNI%20SKILLS/OMNI%20EDGE%20%28HUMANIZER%29)

**Which model?**

| Situation | Model |
| --- | --- |
| Fast cleanup in one pass | LITE |
| Tone matching or full rewrite | PRO |

**Tips for this suite**

- Paste a sample of your own writing for tone matching.
- Check names, numbers and claims after any rewrite.
- Do not use it to hide AI help where you must disclose it.

#### OMNI EDGE LITE

**Tier:** Fast pass

**Best for:** Short posts, emails, captions and drafts that only need robotic phrasing removed.

**Not meant for:** Full structural rewrites.

**Package:** `EDGE_LITE_V1.0.0.zip`, 6 files
- Top level: `INDEX.md`, `README.md`, `SKILL.md`
- `references/`: 3 files

**Set up**

1. [Open the model folder](OMNI%20SKILLS/OMNI%20EDGE%20%28HUMANIZER%29/LITE) or download it from the releases.
2. Attach `EDGE_LITE_V1.0.0.zip` (or the newer version you downloaded).
3. Paste [PROMPT.txt](OMNI%20SKILLS/OMNI%20EDGE%20%28HUMANIZER%29/LITE/LITE%20PROMPT/PROMPT.txt) into your project instructions.
4. Follow [EDGE LITE SET UP INSTRUCTION.txt](OMNI%20SKILLS/OMNI%20EDGE%20%28HUMANIZER%29/LITE/LITE%20PROJECT%20SET%20UP/EDGE%20LITE%20SET%20UP%20INSTRUCTION.txt).
5. Check with: `Confirm OMNI EDGE LITE is active.`

**Example prompts**

```text
Make this email sound natural. Keep it short.

Rewrite this caption at a casual level.
```

#### OMNI EDGE PRO

**Tier:** Precision calibration

**Best for:** Articles, essays, landing pages, scripts and proposals where voice matters. Includes a fidelity check script.

**Not meant for:** Quick one-line cleanups.

**Package:** `EDGE_PRO_V1.0.0.zip`, 29 files
- Top level: `INDEX.md`, `README.md`, `SKILL.md`
- `assets/`: 1 file
- `evals/`: 2 files
- `references/`: 22 files
- `scripts/`: 1 file
- Helper scripts: `check_fidelity.py`

**Set up**

1. [Open the model folder](OMNI%20SKILLS/OMNI%20EDGE%20%28HUMANIZER%29/PRO) or download it from the releases.
2. Attach `EDGE_PRO_V1.0.0.zip` (or the newer version you downloaded).
3. Paste [PROMPT.txt](OMNI%20SKILLS/OMNI%20EDGE%20%28HUMANIZER%29/PRO/PRO%20PROMPT/PROMPT.txt) into your project instructions.
4. Follow [EDGE PRO SET UP INSTRUCTION.txt](OMNI%20SKILLS/OMNI%20EDGE%20%28HUMANIZER%29/PRO/PRO%20PROJECT%20SET%20UP/EDGE%20PRO%20SET%20UP%20INSTRUCTION.txt).
5. Check with: `Confirm OMNI EDGE PRO is active.`

**Example prompts**

```text
Rewrite this article in an editorial voice without changing any claim.

Match the tone of the sample I pasted.
```

[Back to top](#omni)

---

### 7. OMNI EDU (QUESTIONNAIRE & VERIFICATION)

*Question solving and answer checking*

EDU reads questionnaires, reviewers, worksheets, modules and practice tests, solves them and checks the answers. The three tiers trade speed for depth of verification.

[Browse the suite folder](OMNI%20SKILLS/OMNI%20EDU%20%28QUESTIONNAIRE%20%26%20VERIFICATION%29)

**Which model?**

| Situation | Model |
| --- | --- |
| Single question or quick walkthrough | PRO |
| Researched explanations | MAX |
| Full questionnaire with answer key | PRO MAX |

**Tips for this suite**

- Upload clear images or paste the exact wording.
- Never use it during a test where help is not allowed.
- Check disputed items against your course material.

#### OMNI EDU PRO

**Tier:** Fast, token saving

**Best for:** Daily homework, study guides and single questions with short answers and light sanity checks.

**Not meant for:** High-stakes verification.

**Package:** `EDU_PRO_V1.0.0.zip`, 29 files
- Top level: `INDEX.md`, `README.md`, `SKILL.md`
- `evals/`: 1 file
- `references/`: 23 files
- `templates/`: 2 files

**Set up**

1. [Open the model folder](OMNI%20SKILLS/OMNI%20EDU%20%28QUESTIONNAIRE%20%26%20VERIFICATION%29/PRO) or download it from the releases.
2. Attach `EDU_PRO_V1.0.0.zip` (or the newer version you downloaded).
3. Paste [PROMPT.txt](OMNI%20SKILLS/OMNI%20EDU%20%28QUESTIONNAIRE%20%26%20VERIFICATION%29/PRO/PRO%20PROMPT/PROMPT.txt) into your project instructions.
4. Follow [EDU PRO SET UP INSTRUCTION.txt](OMNI%20SKILLS/OMNI%20EDU%20%28QUESTIONNAIRE%20%26%20VERIFICATION%29/PRO/PRO%20PROJECT%20SET%20UP/EDU%20PRO%20SET%20UP%20INSTRUCTION.txt).
5. Check with: `Confirm OMNI EDU PRO is active.`

**Example prompts**

```text
Solve number 4 and show the key step.

Quick check: is my answer B correct?
```

#### OMNI EDU MAX

**Tier:** Deep research

**Best for:** Researched, sourced and thoroughly explained answers with cross-checking.

**Not meant for:** Rapid one-line answers.

**Package:** `EDU_MAX_V1.0.0.zip`, 29 files
- Top level: `INDEX.md`, `README.md`, `SKILL.md`
- `evals/`: 1 file
- `references/`: 23 files
- `templates/`: 2 files

**Set up**

1. [Open the model folder](OMNI%20SKILLS/OMNI%20EDU%20%28QUESTIONNAIRE%20%26%20VERIFICATION%29/MAX) or download it from the releases.
2. Attach `EDU_MAX_V1.0.0.zip` (or the newer version you downloaded).
3. Paste [PROMPT.txt](OMNI%20SKILLS/OMNI%20EDU%20%28QUESTIONNAIRE%20%26%20VERIFICATION%29/MAX/MAX%20PROMPT/PROMPT.txt) into your project instructions.
4. Follow [EDU MAX SET UP INSTRUCTION.txt](OMNI%20SKILLS/OMNI%20EDU%20%28QUESTIONNAIRE%20%26%20VERIFICATION%29/MAX/MAX%20PROJECT%20SET%20UP/EDU%20MAX%20SET%20UP%20INSTRUCTION.txt).
5. Check with: `Confirm OMNI EDU MAX is active.`

**Example prompts**

```text
Answer these with sources and explain the tricky ones.

Explain why each wrong choice is wrong.
```

#### OMNI EDU PRO MAX

**Tier:** Dual verification

**Best for:** Whole questionnaires where accuracy matters: a research pass plus an independent blind second pass.

**Not meant for:** Casual single questions; it costs more.

**Package:** `EDU_PRO_MAX_V1.0.0.zip`, 31 files
- Top level: `INDEX.md`, `README.md`, `SKILL.md`
- `evals/`: 1 file
- `references/`: 24 files
- `scripts/`: 1 file
- `templates/`: 2 files
- Helper scripts: `compare_passes.py`

**Set up**

1. [Open the model folder](OMNI%20SKILLS/OMNI%20EDU%20%28QUESTIONNAIRE%20%26%20VERIFICATION%29/PRO%20MAX) or download it from the releases.
2. Attach `EDU_PRO_MAX_V1.0.0.zip` (or the newer version you downloaded).
3. Paste [PROMPT.txt](OMNI%20SKILLS/OMNI%20EDU%20%28QUESTIONNAIRE%20%26%20VERIFICATION%29/PRO%20MAX/PRO%20MAX%20PROMPT/PROMPT.txt) into your project instructions.
4. Follow [EDU PRO MAX SET UP INSTRUCTION.txt](OMNI%20SKILLS/OMNI%20EDU%20%28QUESTIONNAIRE%20%26%20VERIFICATION%29/PRO%20MAX/PRO%20MAX%20PROJECT%20SET%20UP/EDU%20PRO%20MAX%20SET%20UP%20INSTRUCTION.txt).
5. Check with: `Confirm OMNI EDU PRO MAX is active.`

**Example prompts**

```text
Solve this full practice test and give a consolidated answer key.

Flag every item where the two passes disagree.
```

[Back to top](#omni)

---

### 8. OMNI TURBO (STUDENT ASSISTANT)

*Everyday student survival*

TURBO is for daily academic momentum: homework walkthroughs, answer checks, reviewers, flashcards, study timetables and last-minute cram sheets.

[Browse the suite folder](OMNI%20SKILLS/OMNI%20TURBO%20%28STUDENT%20ASSISTANT%29)

**Which model?**

| Situation | Model |
| --- | --- |
| Reviewers and step-by-step solutions | BOOST |
| Checks, flashcards and timetables | PACE |
| Exam is very soon | CRAM |

**Tips for this suite**

- Keep only one TURBO tier in a project.
- For answer checks, paste the question and your attempt.
- For cram help, give your topics and the exact time left.

#### OMNI TURBO BOOST

**Tier:** Deep review

**Best for:** Full exam reviewers, chapter summaries, step-by-step math and science solutions, early project outlines.

**Not meant for:** Semester-long planning; use LECT.

**Package:** `TURBO_BOOST_V1.0.0.zip`, 12 files
- Top level: `INDEX.md`, `README.md`, `SKILL.md`
- `references/`: 6 files
- `templates/`: 2 files
- `tests/`: 1 file

**Set up**

1. [Open the model folder](OMNI%20SKILLS/OMNI%20TURBO%20%28STUDENT%20ASSISTANT%29/BOOST) or download it from the releases.
2. Attach `TURBO_BOOST_V1.0.0.zip` (or the newer version you downloaded).
3. Paste [PROMPT.txt](OMNI%20SKILLS/OMNI%20TURBO%20%28STUDENT%20ASSISTANT%29/BOOST/BOOST%20PROMPT/PROMPT.txt) into your project instructions.
4. Follow [TURBO BOOST SET UP INSTRUCTION.txt](OMNI%20SKILLS/OMNI%20TURBO%20%28STUDENT%20ASSISTANT%29/BOOST/BOOST%20PROJECT%20SET%20UP/TURBO%20BOOST%20SET%20UP%20INSTRUCTION.txt).
5. Check with: `Confirm OMNI TURBO BOOST is active.`

**Example prompts**

```text
Make a full reviewer from this chapter.

Outline a thesis on this topic.
```

#### OMNI TURBO PACE

**Tier:** Daily study

**Best for:** Answer checks that solve independently first, plain-language explanations, flashcards and exam-week timetables.

**Not meant for:** Long reviewers.

**Package:** `TURBO_PACE_V1.0.0.zip`, 15 files
- Top level: `INDEX.md`, `README.md`, `SKILL.md`
- `references/`: 7 files
- `scripts/`: 2 files
- `templates/`: 2 files
- `tests/`: 1 file
- Helper scripts: `check_cards.py`, `triage.py`

**Set up**

1. [Open the model folder](OMNI%20SKILLS/OMNI%20TURBO%20%28STUDENT%20ASSISTANT%29/PACE) or download it from the releases.
2. Attach `TURBO_PACE_V1.0.0.zip` (or the newer version you downloaded).
3. Paste [PROMPT.txt](OMNI%20SKILLS/OMNI%20TURBO%20%28STUDENT%20ASSISTANT%29/PACE/PACE%20PROMPT/PROMPT.txt) into your project instructions.
4. Follow [TURBO PACE SET UP INSTRUCTION.txt](OMNI%20SKILLS/OMNI%20TURBO%20%28STUDENT%20ASSISTANT%29/PACE/PACE%20PROJECT%20SET%20UP/TURBO%20PACE%20SET%20UP%20INSTRUCTION.txt).
5. Check with: `Confirm OMNI TURBO PACE is active.`

**Example prompts**

```text
Check this solution; solve it yourself first.

Make 20 flashcards from these notes.
```

#### OMNI TURBO CRAM

**Tier:** Last-minute prep

**Best for:** One-page cram sheets, rapid quizzes with answer keys and time-boxed cram plans.

**Not meant for:** Deep learning over weeks.

**Package:** `TURBO_CRAM_V1.0.0.zip`, 11 files
- Top level: `INDEX.md`, `README.md`, `SKILL.md`
- `references/`: 6 files
- `templates/`: 1 file
- `tests/`: 1 file

**Set up**

1. [Open the model folder](OMNI%20SKILLS/OMNI%20TURBO%20%28STUDENT%20ASSISTANT%29/CRAM) or download it from the releases.
2. Attach `TURBO_CRAM_V1.0.0.zip` (or the newer version you downloaded).
3. Paste [PROMPT.txt](OMNI%20SKILLS/OMNI%20TURBO%20%28STUDENT%20ASSISTANT%29/CRAM/CRAM%20PROMPT/PROMPT.txt) into your project instructions.
4. Follow [TURBO CRAM SET UP INSTRUCTION.txt](OMNI%20SKILLS/OMNI%20TURBO%20%28STUDENT%20ASSISTANT%29/CRAM/CRAM%20PROJECT%20SET%20UP/TURBO%20CRAM%20SET%20UP%20INSTRUCTION.txt).
5. Check with: `Confirm OMNI TURBO CRAM is active.`

**Example prompts**

```text
My exam is in 3 hours on these topics. Make a cram plan.

Quiz me fast on cell respiration.
```

[Back to top](#omni)

---

### 9. OMNI LECT (COURSEWORK & EXAM MASTERY)

*Long-term coursework mastery*

LECT turns lectures, textbooks, PDFs and messy notes into a learning system with prerequisite order, structured notes, Feynman explanations, spaced repetition and timed mock exams.

[Browse the suite folder](OMNI%20SKILLS/OMNI%20LECT%20%28COURSEWORK%20%26%20EXAM%20MASTERY%29)

**Which model?**

| Situation | Model |
| --- | --- |
| Map a whole syllabus | PRIME |
| Turn lectures into notes | CORE |
| Drill and test yourself | DRILL |
| Quick chapter digest | LITE |

**Tips for this suite**

- Upload the syllabus, exam weights and dates for PRIME.
- Keep only one LECT tier in a project.
- For emergency cramming use TURBO instead.

#### OMNI LECT PRIME

**Tier:** Semester architecture

**Best for:** Syllabus mapping, prerequisite ordering, cross-topic synthesis and course-state tracking.

**Not meant for:** One-off homework.

**Package:** `LECT_PRIME_V1.0.0.zip`, 12 files
- Top level: `INDEX.md`, `README.md`, `SKILL.md`
- `references/`: 5 files
- `scripts/`: 1 file
- `templates/`: 2 files
- `tests/`: 1 file
- Helper scripts: `prereq_order.py`

**Set up**

1. [Open the model folder](OMNI%20SKILLS/OMNI%20LECT%20%28COURSEWORK%20%26%20EXAM%20MASTERY%29/PRIME) or download it from the releases.
2. Attach `LECT_PRIME_V1.0.0.zip` (or the newer version you downloaded).
3. Paste [PROMPT.txt](OMNI%20SKILLS/OMNI%20LECT%20%28COURSEWORK%20%26%20EXAM%20MASTERY%29/PRIME/PRIME%20PROMPT/PROMPT.txt) into your project instructions.
4. Follow [LECT PRIME SET UP INSTRUCTION.txt](OMNI%20SKILLS/OMNI%20LECT%20%28COURSEWORK%20%26%20EXAM%20MASTERY%29/PRIME/PRIME%20PROJECT%20SET%20UP/LECT%20PRIME%20SET%20UP%20INSTRUCTION.txt).
5. Check with: `Confirm OMNI LECT PRIME is active.`

**Example prompts**

```text
Map this syllabus and order the topics by prerequisite.

Update my course state after week 6.
```

#### OMNI LECT CORE

**Tier:** Notes and mental models

**Best for:** Lectures, slides and notes turned into hierarchical notes, concept maps and Feynman explanations.

**Not meant for:** Timed drilling; use DRILL.

**Package:** `LECT_CORE_V1.0.0.zip`, 11 files
- Top level: `INDEX.md`, `README.md`, `SKILL.md`
- `references/`: 6 files
- `templates/`: 1 file
- `tests/`: 1 file

**Set up**

1. [Open the model folder](OMNI%20SKILLS/OMNI%20LECT%20%28COURSEWORK%20%26%20EXAM%20MASTERY%29/CORE) or download it from the releases.
2. Attach `LECT_CORE_V1.0.0.zip` (or the newer version you downloaded).
3. Paste [PROMPT.txt](OMNI%20SKILLS/OMNI%20LECT%20%28COURSEWORK%20%26%20EXAM%20MASTERY%29/CORE/CORE%20PROMPT/PROMPT.txt) into your project instructions.
4. Follow [LECT CORE SET UP INSTRUCTION.txt](OMNI%20SKILLS/OMNI%20LECT%20%28COURSEWORK%20%26%20EXAM%20MASTERY%29/CORE/CORE%20PROJECT%20SET%20UP/LECT%20CORE%20SET%20UP%20INSTRUCTION.txt).
5. Check with: `Confirm OMNI LECT CORE is active.`

**Example prompts**

```text
Turn this transcript into structured notes.

Make me explain this concept back and correct me.
```

#### OMNI LECT DRILL

**Tier:** Active recall

**Best for:** SM-2 spaced repetition, syllabus-matched mock exams and error logs that separate concept gaps from careless mistakes.

**Not meant for:** First-time note making.

**Package:** `LECT_DRILL_V1.0.0.zip`, 14 files
- Top level: `INDEX.md`, `README.md`, `SKILL.md`
- `references/`: 7 files
- `scripts/`: 1 file
- `templates/`: 2 files
- `tests/`: 1 file
- Helper scripts: `sm2.py`

**Set up**

1. [Open the model folder](OMNI%20SKILLS/OMNI%20LECT%20%28COURSEWORK%20%26%20EXAM%20MASTERY%29/DRILL) or download it from the releases.
2. Attach `LECT_DRILL_V1.0.0.zip` (or the newer version you downloaded).
3. Paste [PROMPT.txt](OMNI%20SKILLS/OMNI%20LECT%20%28COURSEWORK%20%26%20EXAM%20MASTERY%29/DRILL/DRILL%20PROMPT/PROMPT.txt) into your project instructions.
4. Follow [LECT DRILL SET UP INSTRUCTION.txt](OMNI%20SKILLS/OMNI%20LECT%20%28COURSEWORK%20%26%20EXAM%20MASTERY%29/DRILL/DRILL%20PROJECT%20SET%20UP/LECT%20DRILL%20SET%20UP%20INSTRUCTION.txt).
5. Check with: `Confirm OMNI LECT DRILL is active.`

**Example prompts**

```text
Give me a 30-minute mock exam.

Schedule my next reviews from these scores.
```

#### OMNI LECT LITE

**Tier:** Fast digests

**Best for:** Chapter digests, key terms and formula sheets grounded only in your source text.

**Not meant for:** Full course planning.

**Package:** `LECT_LITE_V1.0.0.zip`, 10 files
- Top level: `INDEX.md`, `README.md`, `SKILL.md`
- `references/`: 5 files
- `templates/`: 1 file
- `tests/`: 1 file

**Set up**

1. [Open the model folder](OMNI%20SKILLS/OMNI%20LECT%20%28COURSEWORK%20%26%20EXAM%20MASTERY%29/LITE) or download it from the releases.
2. Attach `LECT_LITE_V1.0.0.zip` (or the newer version you downloaded).
3. Paste [PROMPT.txt](OMNI%20SKILLS/OMNI%20LECT%20%28COURSEWORK%20%26%20EXAM%20MASTERY%29/LITE/LITE%20PROMPT/PROMPT.txt) into your project instructions.
4. Follow [LECT LITE SET UP INSTRUCTION.txt](OMNI%20SKILLS/OMNI%20LECT%20%28COURSEWORK%20%26%20EXAM%20MASTERY%29/LITE/LITE%20PROJECT%20SET%20UP/LECT%20LITE%20SET%20UP%20INSTRUCTION.txt).
5. Check with: `Confirm OMNI LECT LITE is active.`

**Example prompts**

```text
Digest this chapter.

Make a formula sheet from these pages.
```

[Back to top](#omni)

---

### 10. OMNI PNL (PANEL & DEFENSE)

*Thesis and panel defense preparation*

PNL rehearses oral defenses: mock panel questions, claim stress tests, slide structure and holding lines for hard questions.

[Browse the suite folder](OMNI%20SKILLS/OMNI%20PNL%20%28PANEL%20%26%20DEFENSE%29)

**Which model?**

| Situation | Model |
| --- | --- |
| Full rehearsal and weak-point scan | PRIME |
| Standard Q&A practice | CORE |
| Defense is very soon | LITE |

**Tips for this suite**

- Give the manuscript or the exact claims you must defend.
- Answer mock questions yourself before asking for a model answer.
- Start early enough to fix the weak points you find.

#### OMNI PNL PRIME

**Tier:** Full-depth preparation

**Best for:** Hostile panel simulation, manuscript-wide weak-point scan, rebuttal strategy and revision log.

**Not meant for:** A quick 30-second answer.

**Package:** `PNL_PRIME_V1.0.0.zip`, 15 files
- Top level: `INDEX.md`, `README.md`, `SKILL.md`
- `evals/`: 1 file
- `references/`: 8 files
- `scripts/`: 1 file
- `templates/`: 2 files
- Helper scripts: `check_matrix.py`

**Set up**

1. [Open the model folder](OMNI%20SKILLS/OMNI%20PNL%20%28PANEL%20%26%20DEFENSE%29/PRIME) or download it from the releases.
2. Attach `PNL_PRIME_V1.0.0.zip` (or the newer version you downloaded).
3. Paste [PRIME PROMPT.txt](OMNI%20SKILLS/OMNI%20PNL%20%28PANEL%20%26%20DEFENSE%29/PRIME/PRIME%20PROMPT/PRIME%20PROMPT.txt) into your project instructions.
4. Follow [PNL PRIME SET UP INSTRUCTION.txt](OMNI%20SKILLS/OMNI%20PNL%20%28PANEL%20%26%20DEFENSE%29/PRIME/PRIME%20PROJECT%20SET%20UP/PNL%20PRIME%20SET%20UP%20INSTRUCTION.txt).
5. Check with: `Confirm OMNI PNL PRIME is active.`

**Example prompts**

```text
Grill me on chapter 3 as a strict panelist.

Predict the five hardest questions from this manuscript.
```

#### OMNI PNL CORE

**Tier:** Balanced rehearsal

**Best for:** Mock Q&A, claim defense and timed defense slide structure.

**Not meant for:** Full manuscript attack scans.

**Package:** `PNL_CORE_V1.0.0.zip`, 12 files
- Top level: `INDEX.md`, `README.md`, `SKILL.md`
- `evals/`: 1 file
- `references/`: 6 files
- `scripts/`: 1 file
- `templates/`: 1 file
- Helper scripts: `check_matrix.py`

**Set up**

1. [Open the model folder](OMNI%20SKILLS/OMNI%20PNL%20%28PANEL%20%26%20DEFENSE%29/CORE) or download it from the releases.
2. Attach `PNL_CORE_V1.0.0.zip` (or the newer version you downloaded).
3. Paste [CORE PROMPT.txt](OMNI%20SKILLS/OMNI%20PNL%20%28PANEL%20%26%20DEFENSE%29/CORE/CORE%20PROMPT/CORE%20PROMPT.txt) into your project instructions.
4. Follow [PNL CORE SET UP INSTRUCTION.txt](OMNI%20SKILLS/OMNI%20PNL%20%28PANEL%20%26%20DEFENSE%29/CORE/CORE%20PROJECT%20SET%20UP/PNL%20CORE%20SET%20UP%20INSTRUCTION.txt).
5. Check with: `Confirm OMNI PNL CORE is active.`

**Example prompts**

```text
Ask me questions about this claim one at a time.

Structure my 10-minute presentation.
```

#### OMNI PNL LITE

**Tier:** Urgent help

**Best for:** Short answers, holding lines and quick outlines close to the defense.

**Not meant for:** Deep preparation.

**Package:** `PNL_LITE_V1.0.0.zip`, 9 files
- Top level: `INDEX.md`, `README.md`, `SKILL.md`
- `evals/`: 1 file
- `references/`: 5 files

**Set up**

1. [Open the model folder](OMNI%20SKILLS/OMNI%20PNL%20%28PANEL%20%26%20DEFENSE%29/LITE) or download it from the releases.
2. Attach `PNL_LITE_V1.0.0.zip` (or the newer version you downloaded).
3. Paste [LITE PROMPT.txt](OMNI%20SKILLS/OMNI%20PNL%20%28PANEL%20%26%20DEFENSE%29/LITE/LITE%20PROMPT/LITE%20PROMPT.txt) into your project instructions.
4. Follow [PNL LITE SET UP INSTRUCTION.txt](OMNI%20SKILLS/OMNI%20PNL%20%28PANEL%20%26%20DEFENSE%29/LITE/LITE%20PROJECT%20SET%20UP/PNL%20LITE%20SET%20UP%20INSTRUCTION.txt).
5. Check with: `Confirm OMNI PNL LITE is active.`

**Example prompts**

```text
Give me a 30-second answer to: why this method?

I do not know this answer. Give me an honest holding line.
```

[Back to top](#omni)

---

### 11. OMNI ASTRA (SYSTEMS & STRATEGY)

*Systems thinking and decisions*

ASTRA breaks down unclear or high-stakes problems: systems mapping, assumption audits, failure modes, premortems, weighted trade-offs and roadmaps.

[Browse the suite folder](OMNI%20SKILLS/OMNI%20ASTRA%20%28SYSTEMS%20%26%20STRATEGY%29)

**Which model?**

| Situation | Model |
| --- | --- |
| Big or hard-to-reverse decision | NOVA |
| Quick sanity check | HALO |

**Tips for this suite**

- State your constraints, budget and deadline.
- Say what would make the decision a failure.
- Treat the result as input to your judgment.

#### OMNI ASTRA NOVA

**Tier:** Full depth

**Best for:** Ambiguous, multi-variable or hard-to-reverse decisions. Includes a decision matrix script.

**Not meant for:** Simple yes-or-no checks.

**Package:** `ASTRA_NOVA_V1.0.0.zip`, 18 files
- Top level: `INDEX.md`, `README.md`, `SKILL.md`
- `evals/`: 1 file
- `references/`: 10 files
- `scripts/`: 1 file
- `templates/`: 3 files
- Helper scripts: `decision_matrix.py`

**Set up**

1. [Open the model folder](OMNI%20SKILLS/OMNI%20ASTRA%20%28SYSTEMS%20%26%20STRATEGY%29/NOVA) or download it from the releases.
2. Attach `ASTRA_NOVA_V1.0.0.zip` (or the newer version you downloaded).
3. Paste [NOVA PROMPT.txt](OMNI%20SKILLS/OMNI%20ASTRA%20%28SYSTEMS%20%26%20STRATEGY%29/NOVA/NOVA%20PROMPT/NOVA%20PROMPT.txt) into your project instructions.
4. Follow [ASTRA NOVA SET UP INSTRUCTION.txt](OMNI%20SKILLS/OMNI%20ASTRA%20%28SYSTEMS%20%26%20STRATEGY%29/NOVA/NOVA%20PROJECT%20SET%20UP/ASTRA%20NOVA%20SET%20UP%20INSTRUCTION.txt).
5. Check with: `Confirm OMNI ASTRA NOVA is active.`

**Example prompts**

```text
Help me decide between these two business plans. Weigh the trade-offs.

Run a premortem on this launch.
```

#### OMNI ASTRA HALO

**Tier:** Rapid check

**Best for:** Sanity checks, hidden assumptions, arithmetic and quick comparisons for reversible choices.

**Not meant for:** High-stakes strategy; use NOVA.

**Package:** `ASTRA_HALO_V1.0.0.zip`, 10 files
- Top level: `INDEX.md`, `README.md`, `SKILL.md`
- `evals/`: 1 file
- `references/`: 5 files
- `templates/`: 1 file

**Set up**

1. [Open the model folder](OMNI%20SKILLS/OMNI%20ASTRA%20%28SYSTEMS%20%26%20STRATEGY%29/HALO) or download it from the releases.
2. Attach `ASTRA_HALO_V1.0.0.zip` (or the newer version you downloaded).
3. Paste [HALO PROMPT.txt](OMNI%20SKILLS/OMNI%20ASTRA%20%28SYSTEMS%20%26%20STRATEGY%29/HALO/HALO%20PROMPT/HALO%20PROMPT.txt) into your project instructions.
4. Follow [ASTRA HALO SET UP INSTRUCTION.txt](OMNI%20SKILLS/OMNI%20ASTRA%20%28SYSTEMS%20%26%20STRATEGY%29/HALO/HALO%20PROJECT%20SET%20UP/ASTRA%20HALO%20SET%20UP%20INSTRUCTION.txt).
5. Check with: `Confirm OMNI ASTRA HALO is active.`

**Example prompts**

```text
Does this plan make sense?

Compare these two options quickly.
```

[Back to top](#omni)

---

### 12. OMNI NEO (PROMPT, SKILL & AGENT ENGINEERING)

*Prompts, skills and agents*

NEO designs prompts, system prompts, skills, agent roles and multi-step workflows through a short interview.

[Browse the suite folder](OMNI%20SKILLS/OMNI%20NEO%20%28PROMPT%2C%20SKILL%20%26%20AGENT%20ENGINEERING%29)

**Which model?**

| Situation | Model |
| --- | --- |
| Any prompt, skill or agent design | PRO |

**Tips for this suite**

- Describe who will use the prompt and what a good answer looks like.
- Provide two or three test inputs.
- Keep secrets and keys out of prompts.

#### OMNI NEO PRO

**Tier:** Engineering flagship

**Best for:** System prompts, modular skill packs, SKILL.md structure, agent loops, tool-use contracts and evaluation rubrics.

**Not meant for:** Ordinary writing tasks; use PLUS.

**Package:** `NEO_PRO_V1.0.0.zip`, 35 files
- Top level: `INDEX.md`, `README.md`, `SKILL.md`
- `examples/`: 4 files
- `references/`: 23 files
- `templates/`: 5 files

**Set up**

1. [Open the model folder](OMNI%20SKILLS/OMNI%20NEO%20%28PROMPT%2C%20SKILL%20%26%20AGENT%20ENGINEERING%29/PRO) or download it from the releases.
2. Attach `NEO_PRO_V1.0.0.zip` (or the newer version you downloaded).
3. Paste [PROMPT.txt](OMNI%20SKILLS/OMNI%20NEO%20%28PROMPT%2C%20SKILL%20%26%20AGENT%20ENGINEERING%29/PRO/PRO%20PROMPT/PROMPT.txt) into your project instructions.
4. Follow [NEO PRO SET UP INSTRUCTION.txt](OMNI%20SKILLS/OMNI%20NEO%20%28PROMPT%2C%20SKILL%20%26%20AGENT%20ENGINEERING%29/PRO/PRO%20PROJECT%20SET%20UP/NEO%20PRO%20SET%20UP%20INSTRUCTION.txt).
5. Check with: `Confirm OMNI NEO PRO is active.`

**Example prompts**

```text
Interview me and write a system prompt for a tutoring bot.

Review this prompt for conflicts and ambiguity.
```

[Back to top](#omni)

---

### 13. OMNI PLUS (WRITING & COPYWRITING)

*Writing and copywriting*

PLUS writes, edits, shortens, proofreads, translates and repurposes text, from captions and headlines to sales pages and email sequences.

[Browse the suite folder](OMNI%20SKILLS/OMNI%20PLUS%20%28WRITING%20%26%20COPYWRITING%29)

**Which model?**

| Situation | Model |
| --- | --- |
| Any writing or copy task | PRO |

**Tips for this suite**

- Name the audience and the action you want from them.
- Supply real facts; never publish invented claims or reviews.
- Give word limits and the platform.

#### OMNI PLUS PRO

**Tier:** Writing engine

**Best for:** Sales pages, ad copy, product listings, email funnels, scripts, newsletters and guides. Includes a copy check script.

**Not meant for:** Research-grade academic writing; use MAX.

**Package:** `PLUS_PRO_V1.0.0.zip`, 34 files
- Top level: `CHANGELOG.md`, `INDEX.md`, `README.md`, `SKILL.md`
- `assets/`: 1 file
- `evals/`: 1 file
- `references/`: 27 files
- `scripts/`: 1 file
- Helper scripts: `check_copy.py`

**Set up**

1. [Open the model folder](OMNI%20SKILLS/OMNI%20PLUS%20%28WRITING%20%26%20COPYWRITING%29/PRO) or download it from the releases.
2. Attach `PLUS_PRO_V1.0.0.zip` (or the newer version you downloaded).
3. Paste [PROMPT.txt](OMNI%20SKILLS/OMNI%20PLUS%20%28WRITING%20%26%20COPYWRITING%29/PRO/PRO%20PROMPT/PROMPT.txt) into your project instructions.
4. Follow [PLUS PRO SET UP INSTRUCTION.txt](OMNI%20SKILLS/OMNI%20PLUS%20%28WRITING%20%26%20COPYWRITING%29/PRO/PRO%20PROJECT%20SET%20UP/PLUS%20PRO%20SET%20UP%20INSTRUCTION.txt).
5. Check with: `Confirm OMNI PLUS PRO is active.`

**Example prompts**

```text
Write a product listing for this item using only these facts.

Give me five honest headlines for this article.
```

[Back to top](#omni)

---

## Getting better results

### Write a clear request

A good request has four parts:

1. **Goal:** what you want at the end.
2. **Material:** the code, text, notes or data to work on.
3. **Limits:** what must not change, length, format, deadline.
4. **Check:** how you will know it is right.

Weak:

```text
Fix my site.
```

Better:

```text
On my phone the release buttons wrap onto two lines.
I want one line that scrolls sideways.
Change only that. Read the code first. Give me the undo command.
```

### Habits that help

- Send real files instead of descriptions of them.
- Quote error messages exactly.
- Ask for a plan before large work.
- Ask what was not checked.
- Start a fresh chat when a conversation becomes very long.
- Do not ask the assistant to re-read files it already read in the same chat.

### Signs a pack is not loaded

- The answer ignores the pack's output format.
- The assistant names files that do not exist.
- It cannot tell you what is in `SKILL.md`.

Attach the ZIP again and ask the assistant to list the files it can open.

## Combining suites

Use suites one after another, not all at once. Finish a stage, copy the result, then switch.

| Project | Stage 1 | Stage 2 | Stage 3 |
| --- | --- | --- | --- |
| Thesis | MAX BASE: draft | PNL PRIME: stress test | PNL LITE: holding lines |
| Course | LECT CORE: notes | LECT DRILL: practice | TURBO CRAM: final review |
| Web app | ASTRA NOVA: plan | ULTRA CORE: build | PEAK PRO: screenshots |
| Product launch | PLUS PRO: copy | EDGE PRO: voice | PEAK PRO: visuals |
| Animation | KATHA SPARK: draft | KATHA STUDIO: produce | PLUS PRO: caption |
| Custom assistant | NEO PRO: design | Test it | NEO PRO: revise |

### Writing a handoff

Before switching, ask the assistant:

```text
Write a handoff brief: the goal, decisions made, files involved,
what is finished, what is open, and what must not change.
```

Paste that brief into the new project.

## Versions and updates

- Versions use the form `V1.0.0`: major, minor, patch.
- Skill ZIPs sit in each model's `VERSIONS` folder.
- Ready-to-download packages are published as GitHub releases.
- Release tags look like `ultra-apex-v1.0.0`.
- Release files look like `OMNI_ULTRA_APEX_V1.0.0.zip`.

### Updating

1. Check the releases page for a newer version.
2. Download the new ZIP.
3. Remove the old ZIP from your project.
4. Attach the new one.
5. Replace the project instructions if the prompt or setup file changed.
6. Start a new chat.

Announcements also appear on the website.

## Repository layout

```text
OMNI/
├── ANNOUNCEMENTS/          announcement material
├── CLIENT/                 website source (React, Vite, Tailwind)
├── MORE/
│   ├── OMNI CONTRIBUTIONS/ idea and bug report form
│   ├── OMNI DOCS/          quick start, FAQ, compatibility, update requests
│   └── OMNI LEGALS/        terms and policies
├── OMNI QUICK DOWNLOAD/    packaged downloads
├── OMNI SKILLS/            the suites and models
├── LICENSE
└── README.md
```

A typical model folder:

```text
OMNI SKILLS/<SUITE>/<MODEL>/
├── <MODEL> PROJECT SET UP/   setup instructions
├── <MODEL> PROMPT/           project prompt (most models)
├── <MODEL> VERSIONS/         versioned skill ZIPs
├── VOID/                     maintainer working area
└── LICENSE
```

Users only need the setup, prompt and versions files.

## The OMNI website

The website at [jssrll01.github.io/OMNI](https://jssrll01.github.io/OMNI/) lists the published models.

- It reads the list of releases from GitHub in your browser.
- Suite buttons filter the list and scroll sideways on small screens.
- It includes a how-it-works guide, an FAQ and announcements.
- It is built from `CLIENT/` and deployed with GitHub Pages.

Because the list comes from GitHub, it can take a moment to load and needs a connection.
GitHub may temporarily limit repeated requests; wait a while and reload.

## Troubleshooting

| Problem | What to try |
| --- | --- |
| The assistant cannot open the ZIP | Unzip it and attach `SKILL.md` and `INDEX.md` first. |
| Answers ignore the pack | Paste the prompt file into project instructions and start a new chat. |
| You hit usage limits quickly | Move to a smaller tier and send only the files needed. |
| Two packs give conflicting behaviour | Keep one tier per project. |
| The download list is empty | Reload later, or download from the releases page. |
| The ZIP contains another ZIP | Attach the inner one, the one containing `SKILL.md`. |
| A helper script does not run | Use an environment with Python 3, or ask for the steps by hand. |
| KATHA STUDIO cannot render | Check that Python 3 and FFmpeg are installed and on PATH. |
| A terminal command printed `ABORT` | Nothing should be forced; send the output to the assistant. |
| A pasted command looks stuck | Make sure the closing `ENDOFFILE` line was pasted. |
| The old version still behaves the same | Remove the old ZIP and start a new chat. |

## FAQ

### Is OMNI free?

Yes, for personal, educational and non-commercial use, under the terms in `MORE/OMNI LEGALS`.

### Is OMNI open source?

No. OMNI is proprietary.

### Can I edit the files?

No. Only the owner may edit, update, fork or publish modified versions.

### Can I share the ZIP with a friend?

Share the official repository link instead, so they get the authentic version.

### Can I use it for paid client work or sell it?

Commercial use and resale are not permitted without prior written permission.

### Do I need to know how to code?

No. Only the ULTRA suite and a few helper scripts involve code.

### Does it work offline?

The files can be read offline. Your AI assistant usually needs a connection.

### Does OMNI collect my data?

The packs are text files. Your chats are handled by the AI provider you use, under its policy.
See the privacy policy in the legal folder.

### Which tier should I start with?

The smallest one that covers the task.

### Can I use several suites in one chat?

It is better not to. Finish one stage, write a handoff, and switch.

### Where do I ask for a new suite?

Use the contribution form or open a GitHub issue.

## Compatibility

- **Best supported:** Claude and Gemini.
- **Reading the files:** any Markdown or plain-text editor, including Acode and VS Code.
- **Scripts:** Python 3 where a pack includes `.py` files.
- **Video:** KATHA STUDIO also needs FFmpeg.

Third-party AI models change often, so exact behaviour may vary.
See the [compatibility guide](MORE/OMNI%20DOCS/COMPATIBILITY.md) and report problems to the email below.

## Feedback and update requests

OMNI accepts **ideas and written descriptions**, not pull requests or edited files.

1. Read the [contribution form](MORE/OMNI%20CONTRIBUTIONS/CONTRIBUTION_FORM.md) or the [update request template](MORE/OMNI%20DOCS/REQUEST_AN_UPDATE.md).
2. Describe the suite, model and version.
3. Say what happened and what you expected.
4. Add steps to reproduce for a bug.
5. Send it by email or as a GitHub issue.

- **Email:** custodiojessrell07@gmail.com
- **Issues:** [github.com/jssrll01/OMNI/issues](https://github.com/jssrll01/OMNI/issues)

Do not attach modified OMNI files, passwords, keys or private data.

## License and legal

Copyright (c) 2026 jssrll01. All rights reserved.

OMNI is **free to use for personal, educational and non-commercial workflows** and is **not open source**.
This is a summary only; the [LICENSE](LICENSE) file and the documents in [OMNI LEGALS](MORE/OMNI%20LEGALS) are what apply.

**You can**

- Download and use official OMNI packs for the permitted purposes.
- Run unmodified packs inside your own AI tools and devices.
- Request updates, fixes and features.

**You cannot**

- Modify, patch, fork or create derivatives.
- Redistribute, mirror, resell or re-upload.
- Use OMNI for AI training, scraping or datasets.
- Remove copyright headers or legal notices.

Third-party material remains the property of its owners.
OMNI is not affiliated with or endorsed by any AI provider named here.

### Legal documents

<details>
<summary><b>Acceptable Use And Safety</b> (8 documents)</summary>

- [Acceptable Use Policy](MORE/OMNI%20LEGALS/ACCEPTABLE_USE_AND_SAFETY/ACCEPTABLE_USE_POLICY.md)
- [Anti Abuse And Malicious Use Policy](MORE/OMNI%20LEGALS/ACCEPTABLE_USE_AND_SAFETY/ANTI_ABUSE_AND_MALICIOUS_USE_POLICY.md)
- [Child Safety And Content Restrictions](MORE/OMNI%20LEGALS/ACCEPTABLE_USE_AND_SAFETY/CHILD_SAFETY_AND_CONTENT_RESTRICTIONS.md)
- [Export Control And Sanctions](MORE/OMNI%20LEGALS/ACCEPTABLE_USE_AND_SAFETY/EXPORT_CONTROL_AND_SANCTIONS.md)
- [High Risk Use Prohibition](MORE/OMNI%20LEGALS/ACCEPTABLE_USE_AND_SAFETY/HIGH_RISK_USE_PROHIBITION.md)
- [Illegal Activity Prohibition](MORE/OMNI%20LEGALS/ACCEPTABLE_USE_AND_SAFETY/ILLEGAL_ACTIVITY_PROHIBITION.md)
- [Regulatory Compliance Responsibility](MORE/OMNI%20LEGALS/ACCEPTABLE_USE_AND_SAFETY/REGULATORY_COMPLIANCE_RESPONSIBILITY.md)
- [Sanctions And Embargo Compliance](MORE/OMNI%20LEGALS/ACCEPTABLE_USE_AND_SAFETY/SANCTIONS_AND_EMBARGO_COMPLIANCE.md)

</details>

<details>
<summary><b>Ai Scraping And Automation Restrictions</b> (9 documents)</summary>

- [Api And Automation Terms](MORE/OMNI%20LEGALS/AI_SCRAPING_AND_AUTOMATION_RESTRICTIONS/API_AND_AUTOMATION_TERMS.md)
- [Data Scraping And Extraction Policy](MORE/OMNI%20LEGALS/AI_SCRAPING_AND_AUTOMATION_RESTRICTIONS/DATA_SCRAPING_AND_EXTRACTION_POLICY.md)
- [No Ai Training And Model Use Policy](MORE/OMNI%20LEGALS/AI_SCRAPING_AND_AUTOMATION_RESTRICTIONS/NO_AI_TRAINING_AND_MODEL_USE_POLICY.md)
- [No Automated Ingestion Policy](MORE/OMNI%20LEGALS/AI_SCRAPING_AND_AUTOMATION_RESTRICTIONS/NO_AUTOMATED_INGESTION_POLICY.md)
- [No Dataset Inclusion Policy](MORE/OMNI%20LEGALS/AI_SCRAPING_AND_AUTOMATION_RESTRICTIONS/NO_DATASET_INCLUSION_POLICY.md)
- [No Extraction Or Reuse Policy](MORE/OMNI%20LEGALS/AI_SCRAPING_AND_AUTOMATION_RESTRICTIONS/NO_EXTRACTION_OR_REUSE_POLICY.md)
- [No Fine Tuning Or Rag Indexing Policy](MORE/OMNI%20LEGALS/AI_SCRAPING_AND_AUTOMATION_RESTRICTIONS/NO_FINE_TUNING_OR_RAG_INDEXING_POLICY.md)
- [No Template Extraction Policy](MORE/OMNI%20LEGALS/AI_SCRAPING_AND_AUTOMATION_RESTRICTIONS/NO_TEMPLATE_EXTRACTION_POLICY.md)
- [Prompt And Skill Protection Policy](MORE/OMNI%20LEGALS/AI_SCRAPING_AND_AUTOMATION_RESTRICTIONS/PROMPT_AND_SKILL_PROTECTION_POLICY.md)

</details>

<details>
<summary><b>Contact And Meta</b> (6 documents)</summary>

- [Contact And Legal Notices](MORE/OMNI%20LEGALS/CONTACT_AND_META/CONTACT_AND_LEGAL_NOTICES.md)
- [Effective Date And Revision History](MORE/OMNI%20LEGALS/CONTACT_AND_META/EFFECTIVE_DATE_AND_REVISION_HISTORY.md)
- [Legal Changelog](MORE/OMNI%20LEGALS/CONTACT_AND_META/LEGAL_CHANGELOG.md)
- [Legal Contact And Agent Info](MORE/OMNI%20LEGALS/CONTACT_AND_META/LEGAL_CONTACT_AND_AGENT_INFO.md)
- [Legal Index](MORE/OMNI%20LEGALS/CONTACT_AND_META/LEGAL_INDEX.md)
- [Notice Delivery Method](MORE/OMNI%20LEGALS/CONTACT_AND_META/NOTICE_DELIVERY_METHOD.md)

</details>

<details>
<summary><b>Copyright Ip And Ownership</b> (21 documents)</summary>

- [All Rights Reserved](MORE/OMNI%20LEGALS/COPYRIGHT_IP_AND_OWNERSHIP/ALL_RIGHTS_RESERVED.md)
- [Attribution And Credit Notice](MORE/OMNI%20LEGALS/COPYRIGHT_IP_AND_OWNERSHIP/ATTRIBUTION_AND_CREDIT_NOTICE.md)
- [Attribution Requirements](MORE/OMNI%20LEGALS/COPYRIGHT_IP_AND_OWNERSHIP/ATTRIBUTION_REQUIREMENTS.md)
- [Authorized Maintainer Notice](MORE/OMNI%20LEGALS/COPYRIGHT_IP_AND_OWNERSHIP/AUTHORIZED_MAINTAINER_NOTICE.md)
- [Brand Guidelines And Usage](MORE/OMNI%20LEGALS/COPYRIGHT_IP_AND_OWNERSHIP/BRAND_GUIDELINES_AND_USAGE.md)
- [Copyright And Ownership Notice](MORE/OMNI%20LEGALS/COPYRIGHT_IP_AND_OWNERSHIP/COPYRIGHT_AND_OWNERSHIP_NOTICE.md)
- [Copyright Reservation Notice](MORE/OMNI%20LEGALS/COPYRIGHT_IP_AND_OWNERSHIP/COPYRIGHT_RESERVATION_NOTICE.md)
- [Intellectual Property Notice](MORE/OMNI%20LEGALS/COPYRIGHT_IP_AND_OWNERSHIP/INTELLECTUAL_PROPERTY_NOTICE.md)
- [Moral Rights Notice](MORE/OMNI%20LEGALS/COPYRIGHT_IP_AND_OWNERSHIP/MORAL_RIGHTS_NOTICE.md)
- [Notice Of Rights Reserved](MORE/OMNI%20LEGALS/COPYRIGHT_IP_AND_OWNERSHIP/NOTICE_OF_RIGHTS_RESERVED.md)
- [No Affiliation Or Endorsement Notice](MORE/OMNI%20LEGALS/COPYRIGHT_IP_AND_OWNERSHIP/NO_AFFILIATION_OR_ENDORSEMENT_NOTICE.md)
- [No Debranding Notice](MORE/OMNI%20LEGALS/COPYRIGHT_IP_AND_OWNERSHIP/NO_DEBRANDING_NOTICE.md)
- [No Removal Of Copyright Headers](MORE/OMNI%20LEGALS/COPYRIGHT_IP_AND_OWNERSHIP/NO_REMOVAL_OF_COPYRIGHT_HEADERS.md)
- [Owner Exclusive Rights](MORE/OMNI%20LEGALS/COPYRIGHT_IP_AND_OWNERSHIP/OWNER_EXCLUSIVE_RIGHTS.md)
- [Prohibited Removal Of Notices](MORE/OMNI%20LEGALS/COPYRIGHT_IP_AND_OWNERSHIP/PROHIBITED_REMOVAL_OF_NOTICES.md)
- [Proprietary Rights Statement](MORE/OMNI%20LEGALS/COPYRIGHT_IP_AND_OWNERSHIP/PROPRIETARY_RIGHTS_STATEMENT.md)
- [Reservation Of All Other Rights](MORE/OMNI%20LEGALS/COPYRIGHT_IP_AND_OWNERSHIP/RESERVATION_OF_ALL_OTHER_RIGHTS.md)
- [Third Party Dependency Exclusion](MORE/OMNI%20LEGALS/COPYRIGHT_IP_AND_OWNERSHIP/THIRD_PARTY_DEPENDENCY_EXCLUSION.md)
- [Third Party Notices](MORE/OMNI%20LEGALS/COPYRIGHT_IP_AND_OWNERSHIP/THIRD_PARTY_NOTICES.md)
- [Trademark Policy](MORE/OMNI%20LEGALS/COPYRIGHT_IP_AND_OWNERSHIP/TRADEMARK_POLICY.md)
- [Watermark And Notice Retention](MORE/OMNI%20LEGALS/COPYRIGHT_IP_AND_OWNERSHIP/WATERMARK_AND_NOTICE_RETENTION.md)

</details>

<details>
<summary><b>Core Terms And Licensing</b> (15 documents)</summary>

- [Access And License Grant](MORE/OMNI%20LEGALS/CORE_TERMS_AND_LICENSING/ACCESS_AND_LICENSE_GRANT.md)
- [End User License Agreement](MORE/OMNI%20LEGALS/CORE_TERMS_AND_LICENSING/END_USER_LICENSE_AGREEMENT.md)
- [License Addendum](MORE/OMNI%20LEGALS/CORE_TERMS_AND_LICENSING/LICENSE_ADDENDUM.md)
- [Limited Revocable License](MORE/OMNI%20LEGALS/CORE_TERMS_AND_LICENSING/LIMITED_REVOCABLE_LICENSE.md)
- [Multi Function Module Terms](MORE/OMNI%20LEGALS/CORE_TERMS_AND_LICENSING/MULTI_FUNCTION_MODULE_TERMS.md)
- [Non Transferability Notice](MORE/OMNI%20LEGALS/CORE_TERMS_AND_LICENSING/NON_TRANSFERABILITY_NOTICE.md)
- [No Implied License Notice](MORE/OMNI%20LEGALS/CORE_TERMS_AND_LICENSING/NO_IMPLIED_LICENSE_NOTICE.md)
- [Omni Skills Terms](MORE/OMNI%20LEGALS/CORE_TERMS_AND_LICENSING/OMNI_SKILLS_TERMS.txt)
- [Open Source Exclusion Notice](MORE/OMNI%20LEGALS/CORE_TERMS_AND_LICENSING/OPEN_SOURCE_EXCLUSION_NOTICE.md)
- [Proprietary Distribution Terms](MORE/OMNI%20LEGALS/CORE_TERMS_AND_LICENSING/PROPRIETARY_DISTRIBUTION_TERMS.md)
- [Proprietary Notice](MORE/OMNI%20LEGALS/CORE_TERMS_AND_LICENSING/PROPRIETARY_NOTICE.md)
- [Source Available Exclusion Notice](MORE/OMNI%20LEGALS/CORE_TERMS_AND_LICENSING/SOURCE_AVAILABLE_EXCLUSION_NOTICE.md)
- [Supplemental Terms](MORE/OMNI%20LEGALS/CORE_TERMS_AND_LICENSING/SUPPLEMENTAL_TERMS.md)
- [Terms Of Use](MORE/OMNI%20LEGALS/CORE_TERMS_AND_LICENSING/TERMS_OF_USE.md)
- [Usage And Modification Policy](MORE/OMNI%20LEGALS/CORE_TERMS_AND_LICENSING/USAGE_AND_MODIFICATION_POLICY.md)

</details>

<details>
<summary><b>Disclaimers Warranties And Liability</b> (12 documents)</summary>

- [Compatibility Disclaimer](MORE/OMNI%20LEGALS/DISCLAIMERS_WARRANTIES_AND_LIABILITY/COMPATIBILITY_DISCLAIMER.md)
- [Disclaimer And Limitation Of Liability](MORE/OMNI%20LEGALS/DISCLAIMERS_WARRANTIES_AND_LIABILITY/DISCLAIMER_AND_LIMITATION_OF_LIABILITY.md)
- [External Links Disclaimer](MORE/OMNI%20LEGALS/DISCLAIMERS_WARRANTIES_AND_LIABILITY/EXTERNAL_LINKS_DISCLAIMER.md)
- [Indemnification](MORE/OMNI%20LEGALS/DISCLAIMERS_WARRANTIES_AND_LIABILITY/INDEMNIFICATION.md)
- [Interoperability Limitations](MORE/OMNI%20LEGALS/DISCLAIMERS_WARRANTIES_AND_LIABILITY/INTEROPERABILITY_LIMITATIONS.md)
- [Medical Legal Financial Advice Disclaimer](MORE/OMNI%20LEGALS/DISCLAIMERS_WARRANTIES_AND_LIABILITY/MEDICAL_LEGAL_FINANCIAL_ADVICE_DISCLAIMER.md)
- [No Guarantee Of Uptime Or Availability](MORE/OMNI%20LEGALS/DISCLAIMERS_WARRANTIES_AND_LIABILITY/NO_GUARANTEE_OF_UPTIME_OR_AVAILABILITY.md)
- [Output Ownership And Responsibility](MORE/OMNI%20LEGALS/DISCLAIMERS_WARRANTIES_AND_LIABILITY/OUTPUT_OWNERSHIP_AND_RESPONSIBILITY.md)
- [Platform And Os Disclaimer](MORE/OMNI%20LEGALS/DISCLAIMERS_WARRANTIES_AND_LIABILITY/PLATFORM_AND_OS_DISCLAIMER.md)
- [Unofficial Builds Disclaimer](MORE/OMNI%20LEGALS/DISCLAIMERS_WARRANTIES_AND_LIABILITY/UNOFFICIAL_BUILDS_DISCLAIMER.md)
- [User Content And Prompt Liability](MORE/OMNI%20LEGALS/DISCLAIMERS_WARRANTIES_AND_LIABILITY/USER_CONTENT_AND_PROMPT_LIABILITY.md)
- [Warranty Disclaimer](MORE/OMNI%20LEGALS/DISCLAIMERS_WARRANTIES_AND_LIABILITY/WARRANTY_DISCLAIMER.md)

</details>

<details>
<summary><b>Distribution Hosting And Commercial Ban</b> (22 documents)</summary>

- [Commercial Use Restrictions](MORE/OMNI%20LEGALS/DISTRIBUTION_HOSTING_AND_COMMERCIAL_BAN/COMMERCIAL_USE_RESTRICTIONS.md)
- [Distribution Channel Policy](MORE/OMNI%20LEGALS/DISTRIBUTION_HOSTING_AND_COMMERCIAL_BAN/DISTRIBUTION_CHANNEL_POLICY.md)
- [Embedding And Integration Terms](MORE/OMNI%20LEGALS/DISTRIBUTION_HOSTING_AND_COMMERCIAL_BAN/EMBEDDING_AND_INTEGRATION_TERMS.md)
- [Non Commercial Use Policy](MORE/OMNI%20LEGALS/DISTRIBUTION_HOSTING_AND_COMMERCIAL_BAN/NON_COMMERCIAL_USE_POLICY.md)
- [No Ad Supported Distribution Policy](MORE/OMNI%20LEGALS/DISTRIBUTION_HOSTING_AND_COMMERCIAL_BAN/NO_AD_SUPPORTED_DISTRIBUTION_POLICY.md)
- [No Brokerage Or Marketplace Listing](MORE/OMNI%20LEGALS/DISTRIBUTION_HOSTING_AND_COMMERCIAL_BAN/NO_BROKERAGE_OR_MARKETPLACE_LISTING.md)
- [No Bundled Installer Policy](MORE/OMNI%20LEGALS/DISTRIBUTION_HOSTING_AND_COMMERCIAL_BAN/NO_BUNDLED_INSTALLER_POLICY.md)
- [No Commercial Hosting Terms](MORE/OMNI%20LEGALS/DISTRIBUTION_HOSTING_AND_COMMERCIAL_BAN/NO_COMMERCIAL_HOSTING_TERMS.md)
- [No Hosting Or Mirroring Terms](MORE/OMNI%20LEGALS/DISTRIBUTION_HOSTING_AND_COMMERCIAL_BAN/NO_HOSTING_OR_MIRRORING_TERMS.md)
- [No Mirroring And Rehosting Policy](MORE/OMNI%20LEGALS/DISTRIBUTION_HOSTING_AND_COMMERCIAL_BAN/NO_MIRRORING_AND_REHOSTING_POLICY.md)
- [No Paid Distribution Policy](MORE/OMNI%20LEGALS/DISTRIBUTION_HOSTING_AND_COMMERCIAL_BAN/NO_PAID_DISTRIBUTION_POLICY.md)
- [No Public Sharing Notice](MORE/OMNI%20LEGALS/DISTRIBUTION_HOSTING_AND_COMMERCIAL_BAN/NO_PUBLIC_SHARING_NOTICE.md)
- [No Redistribution Notice](MORE/OMNI%20LEGALS/DISTRIBUTION_HOSTING_AND_COMMERCIAL_BAN/NO_REDISTRIBUTION_NOTICE.md)
- [No Repackaging Policy](MORE/OMNI%20LEGALS/DISTRIBUTION_HOSTING_AND_COMMERCIAL_BAN/NO_REPACKAGING_POLICY.md)
- [No Resale And Sublicensing Policy](MORE/OMNI%20LEGALS/DISTRIBUTION_HOSTING_AND_COMMERCIAL_BAN/NO_RESALE_AND_SUBLICENSING_POLICY.md)
- [No Saas Wrapping Policy](MORE/OMNI%20LEGALS/DISTRIBUTION_HOSTING_AND_COMMERCIAL_BAN/NO_SAAS_WRAPPING_POLICY.md)
- [Official Download Verification Policy](MORE/OMNI%20LEGALS/DISTRIBUTION_HOSTING_AND_COMMERCIAL_BAN/OFFICIAL_DOWNLOAD_VERIFICATION_POLICY.md)
- [Official Releases Only Policy](MORE/OMNI%20LEGALS/DISTRIBUTION_HOSTING_AND_COMMERCIAL_BAN/OFFICIAL_RELEASES_ONLY_POLICY.md)
- [Redistribution Policy](MORE/OMNI%20LEGALS/DISTRIBUTION_HOSTING_AND_COMMERCIAL_BAN/REDISTRIBUTION_POLICY.md)
- [Skill Bundling Restrictions](MORE/OMNI%20LEGALS/DISTRIBUTION_HOSTING_AND_COMMERCIAL_BAN/SKILL_BUNDLING_RESTRICTIONS.md)
- [Upstream Source Exclusivity](MORE/OMNI%20LEGALS/DISTRIBUTION_HOSTING_AND_COMMERCIAL_BAN/UPSTREAM_SOURCE_EXCLUSIVITY.md)
- [White Labeling Prohibition](MORE/OMNI%20LEGALS/DISTRIBUTION_HOSTING_AND_COMMERCIAL_BAN/WHITE_LABELING_PROHIBITION.md)

</details>

<details>
<summary><b>Enforcement Remedies And Takedown</b> (14 documents)</summary>

- [Accountability And Enforcement Notice](MORE/OMNI%20LEGALS/ENFORCEMENT_REMEDIES_AND_TAKEDOWN/ACCOUNTABILITY_AND_ENFORCEMENT_NOTICE.md)
- [Attorneys Fees And Costs Notice](MORE/OMNI%20LEGALS/ENFORCEMENT_REMEDIES_AND_TAKEDOWN/ATTORNEYS_FEES_AND_COSTS_NOTICE.md)
- [Audit And Verification Notice](MORE/OMNI%20LEGALS/ENFORCEMENT_REMEDIES_AND_TAKEDOWN/AUDIT_AND_VERIFICATION_NOTICE.md)
- [Breach And Cure Notice](MORE/OMNI%20LEGALS/ENFORCEMENT_REMEDIES_AND_TAKEDOWN/BREACH_AND_CURE_NOTICE.md)
- [Cease And Desist Notice Template](MORE/OMNI%20LEGALS/ENFORCEMENT_REMEDIES_AND_TAKEDOWN/CEASE_AND_DESIST_NOTICE_TEMPLATE.md)
- [Compliance And Audit Rights](MORE/OMNI%20LEGALS/ENFORCEMENT_REMEDIES_AND_TAKEDOWN/COMPLIANCE_AND_AUDIT_RIGHTS.md)
- [Damages And Remedies Policy](MORE/OMNI%20LEGALS/ENFORCEMENT_REMEDIES_AND_TAKEDOWN/DAMAGES_AND_REMEDIES_POLICY.md)
- [Dmca And Takedown Policy](MORE/OMNI%20LEGALS/ENFORCEMENT_REMEDIES_AND_TAKEDOWN/DMCA_AND_TAKEDOWN_POLICY.md)
- [Equitable Relief Reservation](MORE/OMNI%20LEGALS/ENFORCEMENT_REMEDIES_AND_TAKEDOWN/EQUITABLE_RELIEF_RESERVATION.md)
- [Injunctive Relief Notice](MORE/OMNI%20LEGALS/ENFORCEMENT_REMEDIES_AND_TAKEDOWN/INJUNCTIVE_RELIEF_NOTICE.md)
- [Reporting Violations](MORE/OMNI%20LEGALS/ENFORCEMENT_REMEDIES_AND_TAKEDOWN/REPORTING_VIOLATIONS.md)
- [Revocation Of Access Policy](MORE/OMNI%20LEGALS/ENFORCEMENT_REMEDIES_AND_TAKEDOWN/REVOCATION_OF_ACCESS_POLICY.md)
- [Sanctions And Revocation Policy](MORE/OMNI%20LEGALS/ENFORCEMENT_REMEDIES_AND_TAKEDOWN/SANCTIONS_AND_REVOCATION_POLICY.md)
- [Termination And Enforcement](MORE/OMNI%20LEGALS/ENFORCEMENT_REMEDIES_AND_TAKEDOWN/TERMINATION_AND_ENFORCEMENT.md)

</details>

<details>
<summary><b>Governing Law Disputes And Boilerplate</b> (27 documents)</summary>

- [Acceptance By Use Clause](MORE/OMNI%20LEGALS/GOVERNING_LAW_DISPUTES_AND_BOILERPLATE/ACCEPTANCE_BY_USE_CLAUSE.md)
- [Arbitration And Venue Notice](MORE/OMNI%20LEGALS/GOVERNING_LAW_DISPUTES_AND_BOILERPLATE/ARBITRATION_AND_VENUE_NOTICE.md)
- [Assignment Restrictions](MORE/OMNI%20LEGALS/GOVERNING_LAW_DISPUTES_AND_BOILERPLATE/ASSIGNMENT_RESTRICTIONS.md)
- [Continuing Compliance Obligations](MORE/OMNI%20LEGALS/GOVERNING_LAW_DISPUTES_AND_BOILERPLATE/CONTINUING_COMPLIANCE_OBLIGATIONS.md)
- [Counterparts And Electronic Copy Notice](MORE/OMNI%20LEGALS/GOVERNING_LAW_DISPUTES_AND_BOILERPLATE/COUNTERPARTS_AND_ELECTRONIC_COPY_NOTICE.md)
- [Dispute Pre Arbitration Notice](MORE/OMNI%20LEGALS/GOVERNING_LAW_DISPUTES_AND_BOILERPLATE/DISPUTE_PRE_ARBITRATION_NOTICE.md)
- [Dispute Resolution Policy](MORE/OMNI%20LEGALS/GOVERNING_LAW_DISPUTES_AND_BOILERPLATE/DISPUTE_RESOLUTION_POLICY.md)
- [Document Authenticity Notice](MORE/OMNI%20LEGALS/GOVERNING_LAW_DISPUTES_AND_BOILERPLATE/DOCUMENT_AUTHENTICITY_NOTICE.md)
- [Electronic Acceptance Notice](MORE/OMNI%20LEGALS/GOVERNING_LAW_DISPUTES_AND_BOILERPLATE/ELECTRONIC_ACCEPTANCE_NOTICE.md)
- [Entire Agreement](MORE/OMNI%20LEGALS/GOVERNING_LAW_DISPUTES_AND_BOILERPLATE/ENTIRE_AGREEMENT.md)
- [Force Majeure](MORE/OMNI%20LEGALS/GOVERNING_LAW_DISPUTES_AND_BOILERPLATE/FORCE_MAJEURE.md)
- [Force Of Law And Enforceability](MORE/OMNI%20LEGALS/GOVERNING_LAW_DISPUTES_AND_BOILERPLATE/FORCE_OF_LAW_AND_ENFORCEABILITY.md)
- [Governing Language English Notice](MORE/OMNI%20LEGALS/GOVERNING_LAW_DISPUTES_AND_BOILERPLATE/GOVERNING_LANGUAGE_ENGLISH_NOTICE.md)
- [Governing Law And Jurisdiction](MORE/OMNI%20LEGALS/GOVERNING_LAW_DISPUTES_AND_BOILERPLATE/GOVERNING_LAW_AND_JURISDICTION.md)
- [Headings And Interpretation](MORE/OMNI%20LEGALS/GOVERNING_LAW_DISPUTES_AND_BOILERPLATE/HEADINGS_AND_INTERPRETATION.md)
- [Interpretation And Definitions](MORE/OMNI%20LEGALS/GOVERNING_LAW_DISPUTES_AND_BOILERPLATE/INTERPRETATION_AND_DEFINITIONS.md)
- [Jurisdiction Specific Notices](MORE/OMNI%20LEGALS/GOVERNING_LAW_DISPUTES_AND_BOILERPLATE/JURISDICTION_SPECIFIC_NOTICES.md)
- [Language And Translation Notice](MORE/OMNI%20LEGALS/GOVERNING_LAW_DISPUTES_AND_BOILERPLATE/LANGUAGE_AND_TRANSLATION_NOTICE.md)
- [Limitation Of Actions Clause](MORE/OMNI%20LEGALS/GOVERNING_LAW_DISPUTES_AND_BOILERPLATE/LIMITATION_OF_ACTIONS_CLAUSE.md)
- [Modification Of Terms](MORE/OMNI%20LEGALS/GOVERNING_LAW_DISPUTES_AND_BOILERPLATE/MODIFICATION_OF_TERMS.md)
- [No Class Action Waiver](MORE/OMNI%20LEGALS/GOVERNING_LAW_DISPUTES_AND_BOILERPLATE/NO_CLASS_ACTION_WAIVER.md)
- [No Third Party Beneficiaries](MORE/OMNI%20LEGALS/GOVERNING_LAW_DISPUTES_AND_BOILERPLATE/NO_THIRD_PARTY_BENEFICIARIES.md)
- [Precedence And Conflict Of Terms](MORE/OMNI%20LEGALS/GOVERNING_LAW_DISPUTES_AND_BOILERPLATE/PRECEDENCE_AND_CONFLICT_OF_TERMS.md)
- [Severability And Waiver](MORE/OMNI%20LEGALS/GOVERNING_LAW_DISPUTES_AND_BOILERPLATE/SEVERABILITY_AND_WAIVER.md)
- [Statutory Rights Preservation](MORE/OMNI%20LEGALS/GOVERNING_LAW_DISPUTES_AND_BOILERPLATE/STATUTORY_RIGHTS_PRESERVATION.md)
- [Successors And Assigns Notice](MORE/OMNI%20LEGALS/GOVERNING_LAW_DISPUTES_AND_BOILERPLATE/SUCCESSORS_AND_ASSIGNS_NOTICE.md)
- [Survival Of Terms](MORE/OMNI%20LEGALS/GOVERNING_LAW_DISPUTES_AND_BOILERPLATE/SURVIVAL_OF_TERMS.md)

</details>

<details>
<summary><b>Modification Derivatives And Edit Ban</b> (17 documents)</summary>

- [Anti Cloning And Replication Policy](MORE/OMNI%20LEGALS/MODIFICATION_DERIVATIVES_AND_EDIT_BAN/ANTI_CLONING_AND_REPLICATION_POLICY.md)
- [Contribution Restrictions](MORE/OMNI%20LEGALS/MODIFICATION_DERIVATIVES_AND_EDIT_BAN/CONTRIBUTION_RESTRICTIONS.md)
- [No Alternative Format Conversion Policy](MORE/OMNI%20LEGALS/MODIFICATION_DERIVATIVES_AND_EDIT_BAN/NO_ALTERNATIVE_FORMAT_CONVERSION_POLICY.md)
- [No Benchmarking Or Cloning Policy](MORE/OMNI%20LEGALS/MODIFICATION_DERIVATIVES_AND_EDIT_BAN/NO_BENCHMARKING_OR_CLONING_POLICY.md)
- [No Competing Product Clause](MORE/OMNI%20LEGALS/MODIFICATION_DERIVATIVES_AND_EDIT_BAN/NO_COMPETING_PRODUCT_CLAUSE.md)
- [No Decompilation Or Disassembly Notice](MORE/OMNI%20LEGALS/MODIFICATION_DERIVATIVES_AND_EDIT_BAN/NO_DECOMPILATION_OR_DISASSEMBLY_NOTICE.md)
- [No Derivatives Policy](MORE/OMNI%20LEGALS/MODIFICATION_DERIVATIVES_AND_EDIT_BAN/NO_DERIVATIVES_POLICY.md)
- [No Modification Notice](MORE/OMNI%20LEGALS/MODIFICATION_DERIVATIVES_AND_EDIT_BAN/NO_MODIFICATION_NOTICE.md)
- [No Patching Or Hotfix Policy](MORE/OMNI%20LEGALS/MODIFICATION_DERIVATIVES_AND_EDIT_BAN/NO_PATCHING_OR_HOTFIX_POLICY.md)
- [No Pull Request Acceptance Policy](MORE/OMNI%20LEGALS/MODIFICATION_DERIVATIVES_AND_EDIT_BAN/NO_PULL_REQUEST_ACCEPTANCE_POLICY.md)
- [No Submission Of Derivatives](MORE/OMNI%20LEGALS/MODIFICATION_DERIVATIVES_AND_EDIT_BAN/NO_SUBMISSION_OF_DERIVATIVES.md)
- [No Translation Or Adaptation Policy](MORE/OMNI%20LEGALS/MODIFICATION_DERIVATIVES_AND_EDIT_BAN/NO_TRANSLATION_OR_ADAPTATION_POLICY.md)
- [Owner Only Edit Policy](MORE/OMNI%20LEGALS/MODIFICATION_DERIVATIVES_AND_EDIT_BAN/OWNER_ONLY_EDIT_POLICY.md)
- [Reverse Engineering Prohibition](MORE/OMNI%20LEGALS/MODIFICATION_DERIVATIVES_AND_EDIT_BAN/REVERSE_ENGINEERING_PROHIBITION.md)
- [Unauthorized Forks And Copies Policy](MORE/OMNI%20LEGALS/MODIFICATION_DERIVATIVES_AND_EDIT_BAN/UNAUTHORIZED_FORKS_AND_COPIES_POLICY.md)
- [Version Lock And Immutability Notice](MORE/OMNI%20LEGALS/MODIFICATION_DERIVATIVES_AND_EDIT_BAN/VERSION_LOCK_AND_IMMUTABILITY_NOTICE.md)
- [Zero Trust Modification Notice](MORE/OMNI%20LEGALS/MODIFICATION_DERIVATIVES_AND_EDIT_BAN/ZERO_TRUST_MODIFICATION_NOTICE.md)

</details>

<details>
<summary><b>Privacy And Confidentiality</b> (4 documents)</summary>

- [Confidentiality Notice](MORE/OMNI%20LEGALS/PRIVACY_AND_CONFIDENTIALITY/CONFIDENTIALITY_NOTICE.md)
- [Cookies And Telemetry Disclaimer](MORE/OMNI%20LEGALS/PRIVACY_AND_CONFIDENTIALITY/COOKIES_AND_TELEMETRY_DISCLAIMER.md)
- [Data Retention And Privacy Addendum](MORE/OMNI%20LEGALS/PRIVACY_AND_CONFIDENTIALITY/DATA_RETENTION_AND_PRIVACY_ADDENDUM.md)
- [Privacy Policy](MORE/OMNI%20LEGALS/PRIVACY_AND_CONFIDENTIALITY/PRIVACY_POLICY.md)

</details>

<details>
<summary><b>Scope And Audience Use Terms</b> (18 documents)</summary>

- [Archive And Backup Restrictions](MORE/OMNI%20LEGALS/SCOPE_AND_AUDIENCE_USE_TERMS/ARCHIVE_AND_BACKUP_RESTRICTIONS.md)
- [Cloud Sync And Sharing Restrictions](MORE/OMNI%20LEGALS/SCOPE_AND_AUDIENCE_USE_TERMS/CLOUD_SYNC_AND_SHARING_RESTRICTIONS.md)
- [Consulting And Service Use Policy](MORE/OMNI%20LEGALS/SCOPE_AND_AUDIENCE_USE_TERMS/CONSULTING_AND_SERVICE_USE_POLICY.md)
- [Content Creator And Streaming Terms](MORE/OMNI%20LEGALS/SCOPE_AND_AUDIENCE_USE_TERMS/CONTENT_CREATOR_AND_STREAMING_TERMS.md)
- [Contractor And Client Use Restrictions](MORE/OMNI%20LEGALS/SCOPE_AND_AUDIENCE_USE_TERMS/CONTRACTOR_AND_CLIENT_USE_RESTRICTIONS.md)
- [Device And Local Storage Terms](MORE/OMNI%20LEGALS/SCOPE_AND_AUDIENCE_USE_TERMS/DEVICE_AND_LOCAL_STORAGE_TERMS.md)
- [Educational And Academic Use Terms](MORE/OMNI%20LEGALS/SCOPE_AND_AUDIENCE_USE_TERMS/EDUCATIONAL_AND_ACADEMIC_USE_TERMS.md)
- [Enterprise And Team Use Terms](MORE/OMNI%20LEGALS/SCOPE_AND_AUDIENCE_USE_TERMS/ENTERPRISE_AND_TEAM_USE_TERMS.md)
- [Government And Agency Use Terms](MORE/OMNI%20LEGALS/SCOPE_AND_AUDIENCE_USE_TERMS/GOVERNMENT_AND_AGENCY_USE_TERMS.md)
- [Internal Use Policy](MORE/OMNI%20LEGALS/SCOPE_AND_AUDIENCE_USE_TERMS/INTERNAL_USE_POLICY.md)
- [Offline Use Terms](MORE/OMNI%20LEGALS/SCOPE_AND_AUDIENCE_USE_TERMS/OFFLINE_USE_TERMS.md)
- [Personal Use Only Notice](MORE/OMNI%20LEGALS/SCOPE_AND_AUDIENCE_USE_TERMS/PERSONAL_USE_ONLY_NOTICE.md)
- [Review And Commentary Guidelines](MORE/OMNI%20LEGALS/SCOPE_AND_AUDIENCE_USE_TERMS/REVIEW_AND_COMMENTARY_GUIDELINES.md)
- [Sandbox And Testing Restrictions](MORE/OMNI%20LEGALS/SCOPE_AND_AUDIENCE_USE_TERMS/SANDBOX_AND_TESTING_RESTRICTIONS.md)
- [Single User Access Terms](MORE/OMNI%20LEGALS/SCOPE_AND_AUDIENCE_USE_TERMS/SINGLE_USER_ACCESS_TERMS.md)
- [Team And Organization Restrictions](MORE/OMNI%20LEGALS/SCOPE_AND_AUDIENCE_USE_TERMS/TEAM_AND_ORGANIZATION_RESTRICTIONS.md)
- [Training And Workshop Use Terms](MORE/OMNI%20LEGALS/SCOPE_AND_AUDIENCE_USE_TERMS/TRAINING_AND_WORKSHOP_USE_TERMS.md)
- [User Obligations](MORE/OMNI%20LEGALS/SCOPE_AND_AUDIENCE_USE_TERMS/USER_OBLIGATIONS.md)

</details>

<details>
<summary><b>Security Integrity And Vulnerabilities</b> (9 documents)</summary>

- [Bug Reporting And Disclosure Policy](MORE/OMNI%20LEGALS/SECURITY_INTEGRITY_AND_VULNERABILITIES/BUG_REPORTING_AND_DISCLOSURE_POLICY.md)
- [Checksum And Integrity Notice](MORE/OMNI%20LEGALS/SECURITY_INTEGRITY_AND_VULNERABILITIES/CHECKSUM_AND_INTEGRITY_NOTICE.md)
- [File Signature And Verification](MORE/OMNI%20LEGALS/SECURITY_INTEGRITY_AND_VULNERABILITIES/FILE_SIGNATURE_AND_VERIFICATION.md)
- [Responsible Disclosure Policy](MORE/OMNI%20LEGALS/SECURITY_INTEGRITY_AND_VULNERABILITIES/RESPONSIBLE_DISCLOSURE_POLICY.md)
- [Safe Harbor Exclusion Notice](MORE/OMNI%20LEGALS/SECURITY_INTEGRITY_AND_VULNERABILITIES/SAFE_HARBOR_EXCLUSION_NOTICE.md)
- [Security And Tampering Policy](MORE/OMNI%20LEGALS/SECURITY_INTEGRITY_AND_VULNERABILITIES/SECURITY_AND_TAMPERING_POLICY.md)
- [Security Research Limitations](MORE/OMNI%20LEGALS/SECURITY_INTEGRITY_AND_VULNERABILITIES/SECURITY_RESEARCH_LIMITATIONS.md)
- [Tamper Evident And Integrity Policy](MORE/OMNI%20LEGALS/SECURITY_INTEGRITY_AND_VULNERABILITIES/TAMPER_EVIDENT_AND_INTEGRITY_POLICY.md)
- [Vulnerability Reporting Terms](MORE/OMNI%20LEGALS/SECURITY_INTEGRITY_AND_VULNERABILITIES/VULNERABILITY_REPORTING_TERMS.md)

</details>

<details>
<summary><b>Updates Requests And Feedback</b> (17 documents)</summary>

- [Beta And Experimental Features Terms](MORE/OMNI%20LEGALS/UPDATES_REQUESTS_AND_FEEDBACK/BETA_AND_EXPERIMENTAL_FEATURES_TERMS.md)
- [Change Request Guidelines](MORE/OMNI%20LEGALS/UPDATES_REQUESTS_AND_FEEDBACK/CHANGE_REQUEST_GUIDELINES.md)
- [Customization Request Policy](MORE/OMNI%20LEGALS/UPDATES_REQUESTS_AND_FEEDBACK/CUSTOMIZATION_REQUEST_POLICY.md)
- [End Of Life And Deprecation Policy](MORE/OMNI%20LEGALS/UPDATES_REQUESTS_AND_FEEDBACK/END_OF_LIFE_AND_DEPRECATION_POLICY.md)
- [Enhancement Proposal Terms](MORE/OMNI%20LEGALS/UPDATES_REQUESTS_AND_FEEDBACK/ENHANCEMENT_PROPOSAL_TERMS.md)
- [Feature Freeze And Archive Policy](MORE/OMNI%20LEGALS/UPDATES_REQUESTS_AND_FEEDBACK/FEATURE_FREEZE_AND_ARCHIVE_POLICY.md)
- [Feature Request Ownership Terms](MORE/OMNI%20LEGALS/UPDATES_REQUESTS_AND_FEEDBACK/FEATURE_REQUEST_OWNERSHIP_TERMS.md)
- [Feedback License Waiver](MORE/OMNI%20LEGALS/UPDATES_REQUESTS_AND_FEEDBACK/FEEDBACK_LICENSE_WAIVER.md)
- [Idea Submission Policy](MORE/OMNI%20LEGALS/UPDATES_REQUESTS_AND_FEEDBACK/IDEA_SUBMISSION_POLICY.md)
- [Legacy Version Support Disclaimer](MORE/OMNI%20LEGALS/UPDATES_REQUESTS_AND_FEEDBACK/LEGACY_VERSION_SUPPORT_DISCLAIMER.md)
- [Migration And Breaking Changes Notice](MORE/OMNI%20LEGALS/UPDATES_REQUESTS_AND_FEEDBACK/MIGRATION_AND_BREAKING_CHANGES_NOTICE.md)
- [No Guarantee Of Future Updates](MORE/OMNI%20LEGALS/UPDATES_REQUESTS_AND_FEEDBACK/NO_GUARANTEE_OF_FUTURE_UPDATES.md)
- [Release And Versioning Policy](MORE/OMNI%20LEGALS/UPDATES_REQUESTS_AND_FEEDBACK/RELEASE_AND_VERSIONING_POLICY.md)
- [Submission And Feedback Terms](MORE/OMNI%20LEGALS/UPDATES_REQUESTS_AND_FEEDBACK/SUBMISSION_AND_FEEDBACK_TERMS.md)
- [Support And Maintenance Policy](MORE/OMNI%20LEGALS/UPDATES_REQUESTS_AND_FEEDBACK/SUPPORT_AND_MAINTENANCE_POLICY.md)
- [Unsolicited Submissions Policy](MORE/OMNI%20LEGALS/UPDATES_REQUESTS_AND_FEEDBACK/UNSOLICITED_SUBMISSIONS_POLICY.md)
- [Update Request Policy](MORE/OMNI%20LEGALS/UPDATES_REQUESTS_AND_FEEDBACK/UPDATE_REQUEST_POLICY.md)

</details>

## Glossary

| Term | Meaning |
| --- | --- |
| Suite | A family of packs for one field, such as ULTRA or MAX. |
| Model / tier | One pack within a suite, sized for a kind of job. |
| Skill pack | A ZIP of instructions an assistant reads. |
| Project instructions | Text the assistant sees in every chat of a project. |
| Context | What the assistant can hold in view at one time. |
| Token | A small piece of text; usage is measured in tokens. |
| Handoff brief | A summary that carries work into a new chat. |
| Release | A published, versioned download on GitHub. |

---

<div align="center">

**OMNI** · Maintained by Jessrell Molon Custodio · [Website](https://jssrll01.github.io/OMNI/) · [Releases](https://github.com/jssrll01/OMNI/releases)

[Back to top](#omni)

</div>