# Introduction to OMNI SKILLS

**OMNI SKILLS** (from the Latin *omnis*: "all", "every", "universal") is a modular archive of AI skill packs.
Each pack is a set of written instructions that you load into an assistant such as Claude or Gemini.

This page introduces all **13 suites** and **34 models**.
For installation steps, troubleshooting and the FAQ, see the [main README](../README.md).

> OMNI is free to use for personal, educational and non-commercial work.
> Do not copy it to sell or share, and do not modify it, without written permission.
> See the [LICENSE](../LICENSE).

---

## Contents

1. [Why OMNI SKILLS exists](#why-omni-skills-exists)
2. [Core ideas](#core-ideas)
3. [How a skill pack works](#how-a-skill-pack-works)
4. [All suites at a glance](#all-suites-at-a-glance)
5. [All models at a glance](#all-models-at-a-glance)
6. [The suites in detail](#the-suites-in-detail)
7. [Choosing between similar suites](#choosing-between-similar-suites)
8. [Working across suites](#working-across-suites)
9. [System architecture](#system-architecture)
10. [Versions](#versions)
11. [Responsible use](#responsible-use)
12. [Where to go next](#where-to-go-next)

---

## Why OMNI SKILLS exists

General-purpose prompts work for quick questions. Serious work needs strict structure,
repeatable standards and consistent output.

Without a system, the same problems keep coming back:

- Good prompts get lost across old chats.
- Research rules get mixed with coding or marketing rules.
- A small question loads far more instruction than it needs.
- Nobody knows which copy of a prompt is the newest.
- The assistant guesses where it should check.

OMNI SKILLS answers this by giving every field its own suite and every job size its own tier.

## Core ideas

### One field, one suite

A suite holds the rules for one kind of work. Coding lives in ULTRA, research in MAX, and so on.

### One job size, one model

A "model" here is a tier of a skill pack, not a trained AI model.
Small tiers are cheap to load. Large tiers cover more.

### Readable instructions

Packs are Markdown and text files. You can open them and see what the assistant is being told.

### Versioned releases

Each pack carries a version number, so you know which one you are using.

### Independent updates

Updating one suite does not change another.

## How a skill pack works

1. You attach the skill ZIP to your assistant.
2. The assistant reads `SKILL.md`, which says when and how to use the pack.
3. It opens the reference files that your task needs.
4. It follows the pack's output format and checks.
5. You review the result.

Many packs also come with a prompt file or a setup file.
Paste it into your project instructions so the rules apply to every chat in the project.

A pack guides an assistant. It cannot guarantee that the answer is correct.

## All suites at a glance

| # | Suite | Focus | Models |
| --- | --- | --- | --- |
| 1 | OMNI ULTRA (CODE) | Programming and software engineering | PRIME, APEX, CORE, MINI, NANO |
| 2 | OMNI MAX (RESEARCH) | Research, study and academic writing | ALPHA, ELITE, BASE, LITE, MICRO |
| 3 | OMNI LURE (PSYCHOLOGY) | Psychology, influence, rhetoric and defense | PRO, FLASH |
| 4 | OMNI KATHA (PINOY ANIMATION) | Narrated Pinoy animated mystery stories | STUDIO, SPARK |
| 5 | OMNI PEAK (VISUAL STAGING) | Screenshot staging and visual composition | PRO |
| 6 | OMNI EDGE (HUMANIZER) | Natural-voice rewriting | LITE, PRO |
| 7 | OMNI EDU (QUESTIONNAIRE & VERIFICATION) | Question solving and answer checking | PRO, MAX, PRO MAX |
| 8 | OMNI TURBO (STUDENT ASSISTANT) | Everyday student survival | BOOST, PACE, CRAM |
| 9 | OMNI LECT (COURSEWORK & EXAM MASTERY) | Long-term coursework mastery | PRIME, CORE, DRILL, LITE |
| 10 | OMNI PNL (PANEL & DEFENSE) | Thesis and panel defense preparation | PRIME, CORE, LITE |
| 11 | OMNI ASTRA (SYSTEMS & STRATEGY) | Systems thinking and decisions | NOVA, HALO |
| 12 | OMNI NEO (PROMPT, SKILL & AGENT ENGINEERING) | Prompts, skills and agents | PRO |
| 13 | OMNI PLUS (WRITING & COPYWRITING) | Writing and copywriting | PRO |

## All models at a glance

| Model | Tier | Best for |
| --- | --- | --- |
| ULTRA PRIME | Master, heavy | Large, complex, high-stakes builds: architecture, full systems, production quality. |
| ULTRA APEX | Complete, token saver | Complete end-to-end results at low cost. |
| ULTRA CORE | Web and Android APK, heavy | Serious web development and APK work: features, APIs, UI systems, mobile apps. |
| ULTRA MINI | Daily web, light | Routine pages, components, styles and quick refactors. |
| ULTRA NANO | Quick tasks, ultra-light | One small website job: a bug, a CSS tweak, or one section. |
| MAX ALPHA | Master, heavy | High-stakes, multidisciplinary or publication-grade work, including statistics, math, education, grants and IP. |
| MAX ELITE | Complete, lower token cost | Full academic coverage in a distilled form. |
| MAX BASE | Research and thesis workhorse | Theses, capstones, journal articles, reviews, sampling, statistics, ethics and defense. |
| MAX LITE | Daily academic builder | Writing, editing, literature basics, slides and exam preparation. |
| MAX MICRO | Quick single tasks | Citations, grammar, search strings, screening, terms and titles. |
| LURE PRO | Full reference library | Deep analysis, strategy, persuasive writing and negotiation, with 87 reference modules in 32 domains. |
| LURE FLASH | Fast and lightweight | Quick questions and short tasks with very little context loaded. |
| KATHA STUDIO | Full production | Story idea to voice-over script, storyboard image and final 30 fps MP4 with FPV-style rendering. |
| KATHA SPARK | Fast, lightweight | Quick, token-saving 2D cartoon story videos. |
| PEAK PRO | Visual staging system | Scene composition, camera framing, depth layering, lighting direction, shot lists and screenshot showcases. Includes a Python renderer. |
| EDGE LITE | Fast pass | Short posts, emails, captions and drafts that only need robotic phrasing removed. |
| EDGE PRO | Precision calibration | Articles, essays, landing pages, scripts and proposals where voice matters. Includes a fidelity check script. |
| EDU PRO | Fast, token saving | Daily homework, study guides and single questions with short answers and light sanity checks. |
| EDU MAX | Deep research | Researched, sourced and thoroughly explained answers with cross-checking. |
| EDU PRO MAX | Dual verification | Whole questionnaires where accuracy matters: a research pass plus an independent blind second pass. |
| TURBO BOOST | Deep review | Full exam reviewers, chapter summaries, step-by-step math and science solutions, early project outlines. |
| TURBO PACE | Daily study | Answer checks that solve independently first, plain-language explanations, flashcards and exam-week timetables. |
| TURBO CRAM | Last-minute prep | One-page cram sheets, rapid quizzes with answer keys and time-boxed cram plans. |
| LECT PRIME | Semester architecture | Syllabus mapping, prerequisite ordering, cross-topic synthesis and course-state tracking. |
| LECT CORE | Notes and mental models | Lectures, slides and notes turned into hierarchical notes, concept maps and Feynman explanations. |
| LECT DRILL | Active recall | SM-2 spaced repetition, syllabus-matched mock exams and error logs that separate concept gaps from careless mistakes. |
| LECT LITE | Fast digests | Chapter digests, key terms and formula sheets grounded only in your source text. |
| PNL PRIME | Full-depth preparation | Hostile panel simulation, manuscript-wide weak-point scan, rebuttal strategy and revision log. |
| PNL CORE | Balanced rehearsal | Mock Q&A, claim defense and timed defense slide structure. |
| PNL LITE | Urgent help | Short answers, holding lines and quick outlines close to the defense. |
| ASTRA NOVA | Full depth | Ambiguous, multi-variable or hard-to-reverse decisions. Includes a decision matrix script. |
| ASTRA HALO | Rapid check | Sanity checks, hidden assumptions, arithmetic and quick comparisons for reversible choices. |
| NEO PRO | Engineering flagship | System prompts, modular skill packs, SKILL.md structure, agent loops, tool-use contracts and evaluation rubrics. |
| PLUS PRO | Writing engine | Sales pages, ad copy, product listings, email funnels, scripts, newsletters and guides. Includes a copy check script. |

---

## The suites in detail

### 1. OMNI ULTRA (CODE)

*Programming and software engineering*

ULTRA is the coding suite. Its tiers scale from a one-line CSS fix to a multi-part production build. The setup files are written for people who code on a phone with the Acode terminal (Alpine Linux), so file changes come back as copy-and-paste terminal commands.

[Open the suite folder](OMNI%20ULTRA%20%28CODE%29)

#### Pick a model

| Situation | Model |
| --- | --- |
| Fix one bug or tweak CSS | NANO |
| Build pages or components | MINI |
| Full web app or APK | CORE |
| Complete result at low cost | APEX |
| Large, high-stakes build | PRIME |

#### OMNI ULTRA PRIME

- **Tier:** Master, heavy
- **Use it for:** Large, complex, high-stakes builds: architecture, full systems, production quality.
- **Not meant for:** Small fixes; it loads far more than they need.
- **Folder:** [PRIME](OMNI%20ULTRA%20%28CODE%29/PRIME)

**Sample requests**

- "Plan a multi-user booking system in phases. Wait for my approve before building."
- "Review this architecture and list the three riskiest decisions."

#### OMNI ULTRA APEX

- **Tier:** Complete, token saver
- **Use it for:** Complete end-to-end results at low cost.
- **Not meant for:** Tiny one-file tweaks, where NANO is cheaper.
- **Folder:** [APEX](OMNI%20ULTRA%20%28CODE%29/APEX)

**Sample requests**

- "Fix the model list on my website. Read the code first, change only that."
- "Add offline support to my web app. Give paste-ready commands."

#### OMNI ULTRA CORE

- **Tier:** Web and Android APK, heavy
- **Use it for:** Serious web development and APK work: features, APIs, UI systems, mobile apps.
- **Not meant for:** Single-section edits.
- **Folder:** [CORE](OMNI%20ULTRA%20%28CODE%29/CORE)

**Sample requests**

- "Wrap my web app as an Android APK. Tell me what I need first."
- "Add a REST endpoint and a screen that uses it."

#### OMNI ULTRA MINI

- **Tier:** Daily web, light
- **Use it for:** Routine pages, components, styles and quick refactors.
- **Not meant for:** Backend, accounts, payments or APK work.
- **Folder:** [MINI](OMNI%20ULTRA%20%28CODE%29/MINI)

**Sample requests**

- "Create a responsive pricing section in my page."
- "Refactor this component without changing how it looks."

#### OMNI ULTRA NANO

- **Tier:** Quick tasks, ultra-light
- **Use it for:** One small website job: a bug, a CSS tweak, or one section.
- **Not meant for:** New apps, backend, login or payments.
- **Folder:** [NANO](OMNI%20ULTRA%20%28CODE%29/NANO)

**Sample requests**

- "The menu button does nothing on mobile. Here is the code."
- "Make these cards scroll sideways in one line."

#### Getting the most from ULTRA

- Send the exact error message and the file that fails.
- Say which folder your project is in.
- Say "approve" only after you have read the plan.
- Ask for the run command, the expected result and how to undo.

[Back to contents](#contents)

---

### 2. OMNI MAX (RESEARCH)

*Research, study and academic writing*

MAX is the research suite. It covers everything from checking one citation to publication-grade, multidisciplinary work. Its setup files tell the assistant never to invent sources, authors, DOIs, quotes, data or results, and to mark what it could not verify.

[Open the suite folder](OMNI%20MAX%20%28RESEARCH%29)

#### Pick a model

| Situation | Model |
| --- | --- |
| Citation, grammar or search string | MICRO |
| Drafting, slides or exam plan | LITE |
| Full thesis, statistics or literature review | BASE |
| Full scope with fewer tokens | ELITE |
| Everything, including math, grants and IP | ALPHA |

#### OMNI MAX ALPHA

- **Tier:** Master, heavy
- **Use it for:** High-stakes, multidisciplinary or publication-grade work, including statistics, math, education, grants and IP.
- **Not meant for:** Quick checks; it is the largest MAX pack.
- **Folder:** [ALPHA](OMNI%20MAX%20%28RESEARCH%29/ALPHA)

**Sample requests**

- "Critique my methodology chapter. Give a short plan first."
- "Help me structure a grant proposal for this study."

#### OMNI MAX ELITE

- **Tier:** Complete, lower token cost
- **Use it for:** Full academic coverage in a distilled form.
- **Not meant for:** Single micro-tasks, where MICRO is enough.
- **Folder:** [ELITE](OMNI%20MAX%20%28RESEARCH%29/ELITE)

**Sample requests**

- "Synthesise these five abstracts and mark what is unverified."
- "Help me choose a statistical test for this design."

#### OMNI MAX BASE

- **Tier:** Research and thesis workhorse
- **Use it for:** Theses, capstones, journal articles, reviews, sampling, statistics, ethics and defense.
- **Not meant for:** Math, grants or IP work; use ALPHA.
- **Folder:** [BASE](OMNI%20MAX%20%28RESEARCH%29/BASE)

**Sample requests**

- "Build a literature review outline from my sources."
- "Check whether my sample size reasoning holds."

#### OMNI MAX LITE

- **Tier:** Daily academic builder
- **Use it for:** Writing, editing, literature basics, slides and exam preparation.
- **Not meant for:** Full statistics, thesis chapters or systematic reviews.
- **Folder:** [LITE](OMNI%20MAX%20%28RESEARCH%29/LITE)

**Sample requests**

- "Tighten this paragraph but keep my voice."
- "Turn these notes into a ten-slide outline."

#### OMNI MAX MICRO

- **Tier:** Quick single tasks
- **Use it for:** Citations, grammar, search strings, screening, terms and titles.
- **Not meant for:** Long drafting or analysis.
- **Folder:** [MICRO](OMNI%20MAX%20%28RESEARCH%29/MICRO)

**Sample requests**

- "Format this reference in APA."
- "Write a database search string for my research question."

#### Getting the most from MAX

- Give your school or journal format guide when it matters.
- Paste the actual source text instead of describing it.
- Treat any item marked unverified as something you must check.
- Check your school or workplace rules on AI help before using it on assessed work.

[Back to contents](#contents)

---

### 3. OMNI LURE (PSYCHOLOGY)

*Psychology, influence, rhetoric and defense*

LURE covers why people think, feel and act the way they do: persuasion and rhetoric, negotiation and conflict, leadership and group behaviour, and how to recognise and resist manipulation.

[Open the suite folder](OMNI%20LURE%20%28PSYCHOLOGY%29)

#### Pick a model

| Situation | Model |
| --- | --- |
| Deep, multi-angle or long-form work | PRO |
| Fast replies and low token use | FLASH |

#### OMNI LURE PRO

- **Tier:** Full reference library
- **Use it for:** Deep analysis, strategy, persuasive writing and negotiation, with 87 reference modules in 32 domains.
- **Not meant for:** Quick chats, where FLASH is lighter.
- **Folder:** [PRO](OMNI%20LURE%20%28PSYCHOLOGY%29/PRO)

**Sample requests**

- "Analyse why this announcement upset my team and suggest a better one."
- "Prepare me for a salary negotiation."

#### OMNI LURE FLASH

- **Tier:** Fast and lightweight
- **Use it for:** Quick questions and short tasks with very little context loaded.
- **Not meant for:** Forensic or multi-angle analysis.
- **Folder:** [FLASH](OMNI%20LURE%20%28PSYCHOLOGY%29/FLASH)

**Sample requests**

- "Why do people delay decisions? Answer briefly."
- "Make this pitch opener stronger and stay honest."

#### Getting the most from LURE

- Describe the audience, the goal and what you have already tried.
- Use influence techniques honestly and never against someone's interest.
- LURE output is not therapy, diagnosis or professional advice.

[Back to contents](#contents)

---

### 4. OMNI KATHA (PINOY ANIMATION)

*Narrated Pinoy animated mystery stories*

KATHA helps produce narrated Pinoy mystery stories in a 2D cartoon character style, in Tagalog, English or another language. SPARK makes quick 2D videos and STUDIO is the full production system.

[Open the suite folder](OMNI%20KATHA%20%28PINOY%20ANIMATION%29)

#### Pick a model

| Situation | Model |
| --- | --- |
| Quick 2D story video | SPARK |
| 3D worlds and FPV camera work | STUDIO |

#### OMNI KATHA STUDIO

- **Tier:** Full production
- **Use it for:** Story idea to voice-over script, storyboard image and final 30 fps MP4 with FPV-style rendering.
- **Not meant for:** Environments without Python 3 and FFmpeg.
- **Folder:** [STUDIO](OMNI%20KATHA%20%28PINOY%20ANIMATION%29/STUDIO)

**Sample requests**

- "Take this 2-scene handoff and give me the storyboard breakdown and render steps."
- "Draft the voice-over in Tagalog for this mystery."

#### OMNI KATHA SPARK

- **Tier:** Fast, lightweight
- **Use it for:** Quick, token-saving 2D cartoon story videos. Drafting works in any chat; storyboard and video need Python, Playwright, Pillow, numpy and FFmpeg.
- **Not meant for:** 3D worlds or FPV drone camera work; use STUDIO.
- **Folder:** [SPARK](OMNI%20KATHA%20%28PINOY%20ANIMATION%29/SPARK)

**Sample requests**

- "Pitch three mystery stories set in a fishing village."
- "Write a 60-second voice-over script with a twist."

#### Getting the most from KATHA

- Activate only one KATHA model at a time.
- For 3D worlds or FPV work, save your approved SPARK script, deactivate SPARK, then activate STUDIO.
- For STUDIO, check `python3 --version && ffmpeg -version` first.
- The shared prompt template and guide are in the suite's `PROMPT TEMPLATE` folder.

[Back to contents](#contents)

---

### 5. OMNI PEAK (VISUAL STAGING)

*Screenshot staging and visual composition*

PEAK turns app, web or game screenshots into showcase images such as store screenshots, portfolio shots, hero images, social posts and device mockups. It also produces staging specs: focal point, depth layers, subject blocking, camera framing and lighting.

[Open the suite folder](OMNI%20PEAK%20%28VISUAL%20STAGING%29)

#### Pick a model

| Situation | Model |
| --- | --- |
| Any staging or showcase task | PRO |

#### OMNI PEAK PRO

- **Tier:** Visual staging system
- **Use it for:** Scene composition, camera framing, depth layering, lighting direction, shot lists and screenshot showcases. Includes a Python renderer.
- **Not meant for:** Photo retouching or general illustration.
- **Folder:** [PRO](OMNI%20PEAK%20%28VISUAL%20STAGING%29/PRO)

**Sample requests**

- "Stage these three screenshots as a landing page hero."
- "Stage a 9:16 keyframe of a lone figure under a flickering streetlight in a rainy alley at 2 AM."

#### Getting the most from PEAK

- Attach full-resolution screenshots.
- State the target size or platform.
- Say which screen should be the focal point.

[Back to contents](#contents)

---

### 6. OMNI EDGE (HUMANIZER)

*Natural-voice rewriting*

EDGE rewrites stiff or generic text into natural writing while keeping the meaning the same, at the writing level you choose.

[Open the suite folder](OMNI%20EDGE%20%28HUMANIZER%29)

#### Pick a model

| Situation | Model |
| --- | --- |
| Fast cleanup in one pass | LITE |
| Tone matching or full rewrite | PRO |

#### OMNI EDGE LITE

- **Tier:** Fast pass
- **Use it for:** Short posts, emails, captions and drafts that only need robotic phrasing removed.
- **Not meant for:** Full structural rewrites.
- **Folder:** [LITE](OMNI%20EDGE%20%28HUMANIZER%29/LITE)

**Sample requests**

- "Make this email sound natural. Keep it short."
- "Rewrite this caption at a casual level."

#### OMNI EDGE PRO

- **Tier:** Precision calibration
- **Use it for:** Articles, essays, landing pages, scripts and proposals where voice matters. Includes a fidelity check script.
- **Not meant for:** Quick one-line cleanups.
- **Folder:** [PRO](OMNI%20EDGE%20%28HUMANIZER%29/PRO)

**Sample requests**

- "Rewrite this article in an editorial voice without changing any claim."
- "Match the tone of the sample I pasted."

#### Getting the most from EDGE

- Paste a sample of your own writing for tone matching.
- Check names, numbers and claims after any rewrite.
- Do not use it to hide AI help where you must disclose it.

[Back to contents](#contents)

---

### 7. OMNI EDU (QUESTIONNAIRE & VERIFICATION)

*Question solving and answer checking*

EDU reads questionnaires, reviewers, worksheets, modules and practice tests, solves them and checks the answers. The three tiers trade speed for depth of verification.

[Open the suite folder](OMNI%20EDU%20%28QUESTIONNAIRE%20%26%20VERIFICATION%29)

#### Pick a model

| Situation | Model |
| --- | --- |
| Single question or quick walkthrough | PRO |
| Researched explanations | MAX |
| Full questionnaire with answer key | PRO MAX |

#### OMNI EDU PRO

- **Tier:** Fast, token saving
- **Use it for:** Daily homework, study guides and single questions with short answers and light sanity checks.
- **Not meant for:** High-stakes verification.
- **Folder:** [PRO](OMNI%20EDU%20%28QUESTIONNAIRE%20%26%20VERIFICATION%29/PRO)

**Sample requests**

- "Solve number 4 and show the key step."
- "Quick check: is my answer B correct?"

#### OMNI EDU MAX

- **Tier:** Deep research
- **Use it for:** Researched, sourced and thoroughly explained answers with cross-checking.
- **Not meant for:** Rapid one-line answers.
- **Folder:** [MAX](OMNI%20EDU%20%28QUESTIONNAIRE%20%26%20VERIFICATION%29/MAX)

**Sample requests**

- "Answer these with sources and explain the tricky ones."
- "Explain why each wrong choice is wrong."

#### OMNI EDU PRO MAX

- **Tier:** Dual verification
- **Use it for:** Whole questionnaires where accuracy matters: a research pass plus an independent blind second pass.
- **Not meant for:** Casual single questions; it costs more.
- **Folder:** [PRO MAX](OMNI%20EDU%20%28QUESTIONNAIRE%20%26%20VERIFICATION%29/PRO%20MAX)

**Sample requests**

- "Solve this full practice test and give a consolidated answer key."
- "Flag every item where the two passes disagree."

#### Getting the most from EDU

- Upload clear images or paste the exact wording.
- Never use it during a test where help is not allowed.
- Check disputed items against your course material.

[Back to contents](#contents)

---

### 8. OMNI TURBO (STUDENT ASSISTANT)

*Everyday student survival*

TURBO is for daily academic momentum: homework walkthroughs, answer checks, reviewers, flashcards, study timetables and last-minute cram sheets.

[Open the suite folder](OMNI%20TURBO%20%28STUDENT%20ASSISTANT%29)

#### Pick a model

| Situation | Model |
| --- | --- |
| Reviewers and step-by-step solutions | BOOST |
| Checks, flashcards and timetables | PACE |
| Exam is very soon | CRAM |

#### OMNI TURBO BOOST

- **Tier:** Deep review
- **Use it for:** Full exam reviewers, chapter summaries, step-by-step math and science solutions, early project outlines.
- **Not meant for:** Semester-long planning; use LECT.
- **Folder:** [BOOST](OMNI%20TURBO%20%28STUDENT%20ASSISTANT%29/BOOST)

**Sample requests**

- "Make a full reviewer from this chapter."
- "Outline a thesis on this topic."

#### OMNI TURBO PACE

- **Tier:** Daily study
- **Use it for:** Answer checks that solve independently first, plain-language explanations, flashcards and exam-week timetables.
- **Not meant for:** Long reviewers.
- **Folder:** [PACE](OMNI%20TURBO%20%28STUDENT%20ASSISTANT%29/PACE)

**Sample requests**

- "Check this solution; solve it yourself first."
- "Make 20 flashcards from these notes."

#### OMNI TURBO CRAM

- **Tier:** Last-minute prep
- **Use it for:** One-page cram sheets, rapid quizzes with answer keys and time-boxed cram plans.
- **Not meant for:** Deep learning over weeks.
- **Folder:** [CRAM](OMNI%20TURBO%20%28STUDENT%20ASSISTANT%29/CRAM)

**Sample requests**

- "My exam is in 3 hours on these topics. Make a cram plan."
- "Quiz me fast on cell respiration."

#### Getting the most from TURBO

- Keep only one TURBO tier in a project.
- For answer checks, paste the question and your attempt.
- For cram help, give your topics and the exact time left.

[Back to contents](#contents)

---

### 9. OMNI LECT (COURSEWORK & EXAM MASTERY)

*Long-term coursework mastery*

LECT turns lectures, textbooks, PDFs and messy notes into a learning system with prerequisite order, structured notes, Feynman explanations, spaced repetition and timed mock exams.

[Open the suite folder](OMNI%20LECT%20%28COURSEWORK%20%26%20EXAM%20MASTERY%29)

#### Pick a model

| Situation | Model |
| --- | --- |
| Map a whole syllabus | PRIME |
| Turn lectures into notes | CORE |
| Drill and test yourself | DRILL |
| Quick chapter digest | LITE |

#### OMNI LECT PRIME

- **Tier:** Semester architecture
- **Use it for:** Syllabus mapping, prerequisite ordering, cross-topic synthesis and course-state tracking.
- **Not meant for:** One-off homework.
- **Folder:** [PRIME](OMNI%20LECT%20%28COURSEWORK%20%26%20EXAM%20MASTERY%29/PRIME)

**Sample requests**

- "Map this syllabus and order the topics by prerequisite."
- "Update my course state after week 6."

#### OMNI LECT CORE

- **Tier:** Notes and mental models
- **Use it for:** Lectures, slides and notes turned into hierarchical notes, concept maps and Feynman explanations.
- **Not meant for:** Timed drilling; use DRILL.
- **Folder:** [CORE](OMNI%20LECT%20%28COURSEWORK%20%26%20EXAM%20MASTERY%29/CORE)

**Sample requests**

- "Turn this transcript into structured notes."
- "Make me explain this concept back and correct me."

#### OMNI LECT DRILL

- **Tier:** Active recall
- **Use it for:** SM-2 spaced repetition, syllabus-matched mock exams and error logs that separate concept gaps from careless mistakes.
- **Not meant for:** First-time note making.
- **Folder:** [DRILL](OMNI%20LECT%20%28COURSEWORK%20%26%20EXAM%20MASTERY%29/DRILL)

**Sample requests**

- "Give me a 30-minute mock exam."
- "Schedule my next reviews from these scores."

#### OMNI LECT LITE

- **Tier:** Fast digests
- **Use it for:** Chapter digests, key terms and formula sheets grounded only in your source text.
- **Not meant for:** Full course planning.
- **Folder:** [LITE](OMNI%20LECT%20%28COURSEWORK%20%26%20EXAM%20MASTERY%29/LITE)

**Sample requests**

- "Digest this chapter."
- "Make a formula sheet from these pages."

#### Getting the most from LECT

- Upload the syllabus, exam weights and dates for PRIME.
- Keep only one LECT tier in a project.
- For emergency cramming use TURBO instead.

[Back to contents](#contents)

---

### 10. OMNI PNL (PANEL & DEFENSE)

*Thesis and panel defense preparation*

PNL rehearses oral defenses: mock panel questions, claim stress tests, slide structure and holding lines for hard questions.

[Open the suite folder](OMNI%20PNL%20%28PANEL%20%26%20DEFENSE%29)

#### Pick a model

| Situation | Model |
| --- | --- |
| Full rehearsal and weak-point scan | PRIME |
| Standard Q&A practice | CORE |
| Defense is very soon | LITE |

#### OMNI PNL PRIME

- **Tier:** Full-depth preparation
- **Use it for:** Hostile panel simulation, manuscript-wide weak-point scan, rebuttal strategy and revision log.
- **Not meant for:** A quick 30-second answer.
- **Folder:** [PRIME](OMNI%20PNL%20%28PANEL%20%26%20DEFENSE%29/PRIME)

**Sample requests**

- "Grill me on chapter 3 as a strict panelist."
- "Predict the five hardest questions from this manuscript."

#### OMNI PNL CORE

- **Tier:** Balanced rehearsal
- **Use it for:** Mock Q&A, claim defense and timed defense slide structure.
- **Not meant for:** Full manuscript attack scans.
- **Folder:** [CORE](OMNI%20PNL%20%28PANEL%20%26%20DEFENSE%29/CORE)

**Sample requests**

- "Ask me questions about this claim one at a time."
- "Structure my 10-minute presentation."

#### OMNI PNL LITE

- **Tier:** Urgent help
- **Use it for:** Short answers, holding lines and quick outlines close to the defense.
- **Not meant for:** Deep preparation.
- **Folder:** [LITE](OMNI%20PNL%20%28PANEL%20%26%20DEFENSE%29/LITE)

**Sample requests**

- "Give me a 30-second answer to: why this method?"
- "I do not know this answer. Give me an honest holding line."

#### Getting the most from PNL

- Give the manuscript or the exact claims you must defend.
- Answer mock questions yourself before asking for a model answer.
- Start early enough to fix the weak points you find.

[Back to contents](#contents)

---

### 11. OMNI ASTRA (SYSTEMS & STRATEGY)

*Systems thinking and decisions*

ASTRA breaks down unclear or high-stakes problems: systems mapping, assumption audits, failure modes, premortems, weighted trade-offs and roadmaps.

[Open the suite folder](OMNI%20ASTRA%20%28SYSTEMS%20%26%20STRATEGY%29)

#### Pick a model

| Situation | Model |
| --- | --- |
| Big or hard-to-reverse decision | NOVA |
| Quick sanity check | HALO |

#### OMNI ASTRA NOVA

- **Tier:** Full depth
- **Use it for:** Ambiguous, multi-variable or hard-to-reverse decisions. Includes a decision matrix script.
- **Not meant for:** Simple yes-or-no checks.
- **Folder:** [NOVA](OMNI%20ASTRA%20%28SYSTEMS%20%26%20STRATEGY%29/NOVA)

**Sample requests**

- "Help me decide between these two business plans. Weigh the trade-offs."
- "Run a premortem on this launch."

#### OMNI ASTRA HALO

- **Tier:** Rapid check
- **Use it for:** Sanity checks, hidden assumptions, arithmetic and quick comparisons for reversible choices.
- **Not meant for:** High-stakes strategy; use NOVA.
- **Folder:** [HALO](OMNI%20ASTRA%20%28SYSTEMS%20%26%20STRATEGY%29/HALO)

**Sample requests**

- "Does this plan make sense?"
- "Compare these two options quickly."

#### Getting the most from ASTRA

- State your constraints, budget and deadline.
- Say what would make the decision a failure.
- Treat the result as input to your judgment.

[Back to contents](#contents)

---

### 12. OMNI NEO (PROMPT, SKILL & AGENT ENGINEERING)

*Prompts, skills and agents*

NEO designs prompts, system prompts, skills, agent roles and multi-step workflows through a short interview.

[Open the suite folder](OMNI%20NEO%20%28PROMPT%2C%20SKILL%20%26%20AGENT%20ENGINEERING%29)

#### Pick a model

| Situation | Model |
| --- | --- |
| Any prompt, skill or agent design | PRO |

#### OMNI NEO PRO

- **Tier:** Engineering flagship
- **Use it for:** System prompts, modular skill packs, SKILL.md structure, agent loops, tool-use contracts and evaluation rubrics.
- **Not meant for:** Ordinary writing tasks; use PLUS.
- **Folder:** [PRO](OMNI%20NEO%20%28PROMPT%2C%20SKILL%20%26%20AGENT%20ENGINEERING%29/PRO)

**Sample requests**

- "Interview me and write a system prompt for a tutoring bot."
- "Review this prompt for conflicts and ambiguity."

#### Getting the most from NEO

- Describe who will use the prompt and what a good answer looks like.
- Provide two or three test inputs.
- Keep secrets and keys out of prompts.

[Back to contents](#contents)

---

### 13. OMNI PLUS (WRITING & COPYWRITING)

*Writing and copywriting*

PLUS writes, edits, shortens, proofreads, translates and repurposes text, from captions and headlines to sales pages and email sequences.

[Open the suite folder](OMNI%20PLUS%20%28WRITING%20%26%20COPYWRITING%29)

#### Pick a model

| Situation | Model |
| --- | --- |
| Any writing or copy task | PRO |

#### OMNI PLUS PRO

- **Tier:** Writing engine
- **Use it for:** Sales pages, ad copy, product listings, email funnels, scripts, newsletters and guides. Includes a copy check script.
- **Not meant for:** Research-grade academic writing; use MAX.
- **Folder:** [PRO](OMNI%20PLUS%20%28WRITING%20%26%20COPYWRITING%29/PRO)

**Sample requests**

- "Write a product listing for this item using only these facts."
- "Give me five honest headlines for this article."

#### Getting the most from PLUS

- Name the audience and the action you want from them.
- Supply real facts; never publish invented claims or reviews.
- Give word limits and the platform.

[Back to contents](#contents)

---

## Choosing between similar suites

### TURBO, LECT and EDU

- **EDU** solves and verifies a set of questions.
- **TURBO** helps you get through daily study and exams that are close.
- **LECT** builds lasting mastery of a whole course.

### MAX and PNL

- **MAX** helps you do and write the research.
- **PNL** helps you defend it aloud.

### PLUS and EDGE

- **PLUS** writes and edits copy with a purpose.
- **EDGE** rewrites existing text so it sounds natural.

### LURE and PLUS

- **LURE** explains why people respond the way they do.
- **PLUS** produces the words.

### ULTRA, NEO and ASTRA

- **ASTRA** decides what should be done.
- **ULTRA** builds the software.
- **NEO** designs prompts, skills and agents.

### PEAK and KATHA

- **PEAK** stages still images such as screenshot showcases.
- **KATHA** tells stories as narrated video.

## Working across suites

Finish one stage before starting the next, and keep one tier of one suite active at a time.

| Goal | Path |
| --- | --- |
| Finish and defend a thesis | MAX BASE, then PNL PRIME, then PNL LITE |
| Master a course | LECT CORE, then LECT DRILL, then TURBO CRAM |
| Launch an app | ASTRA NOVA, then ULTRA CORE, then PEAK PRO |
| Promote a product | PLUS PRO, then EDGE PRO, then PEAK PRO |
| Build an assistant | NEO PRO, then test it, then NEO PRO again |

When you switch, ask for a handoff brief:

```text
Write a handoff brief: the goal, decisions made, files involved,
what is finished, what is open, and what must not change.
```

## System architecture

```text
OMNI/
└── OMNI SKILLS/
    ├── OMNI ULTRA (CODE)/
    │   ├── PRIME/
    │   ├── APEX/
    │   ├── CORE/
    │   ├── MINI/
    │   └── NANO/
    ├── OMNI MAX (RESEARCH)/
    │   ├── ALPHA/
    │   ├── ELITE/
    │   ├── BASE/
    │   ├── LITE/
    │   └── MICRO/
    ├── OMNI LURE (PSYCHOLOGY)/
    │   ├── PRO/
    │   └── FLASH/
    ├── OMNI KATHA (PINOY ANIMATION)/
    │   ├── STUDIO/
    │   └── SPARK/
    ├── OMNI PEAK (VISUAL STAGING)/
    │   └── PRO/
    ├── OMNI EDGE (HUMANIZER)/
    │   ├── LITE/
    │   └── PRO/
    ├── OMNI EDU (QUESTIONNAIRE & VERIFICATION)/
    │   ├── PRO/
    │   ├── MAX/
    │   └── PRO MAX/
    ├── OMNI TURBO (STUDENT ASSISTANT)/
    │   ├── BOOST/
    │   ├── PACE/
    │   └── CRAM/
    ├── OMNI LECT (COURSEWORK & EXAM MASTERY)/
    │   ├── PRIME/
    │   ├── CORE/
    │   ├── DRILL/
    │   └── LITE/
    ├── OMNI PNL (PANEL & DEFENSE)/
    │   ├── PRIME/
    │   ├── CORE/
    │   └── LITE/
    ├── OMNI ASTRA (SYSTEMS & STRATEGY)/
    │   ├── NOVA/
    │   └── HALO/
    ├── OMNI NEO (PROMPT, SKILL & AGENT ENGINEERING)/
    │   └── PRO/
    └── OMNI PLUS (WRITING & COPYWRITING)/
        └── PRO/
```

Inside a model folder you will find:

| Item | Purpose |
| --- | --- |
| `<MODEL> PROJECT SET UP/` | Setup instructions. |
| `<MODEL> PROMPT/` | Project prompt, in most models. |
| `<MODEL> VERSIONS/` | Versioned skill ZIPs. |
| `VOID/` | Maintainer working area. |
| `LICENSE` | Terms of use. |

Ready-to-download packages are published on the
[releases page](https://github.com/jssrll01/OMNI/releases) and listed on the
[website](https://jssrll01.github.io/OMNI/).

## Versions

- Versions use the form `V1.0.0`: major, minor, patch.
- To update, remove the old ZIP, attach the new one and start a new chat.
- Replace your project instructions if the prompt or setup file changed.

## Responsible use

- Check facts, calculations, sources and code before relying on them.
- Follow your school's or employer's rules on AI help.
- Never use a pack during a test where help is not allowed.
- Use persuasion techniques honestly.
- Do not publish invented claims, quotes or reviews.
- Keep passwords, keys and private data out of chats.
- Do not treat any output as medical, legal or financial advice.

## Where to go next

- [Main README](../README.md)
- [Quick start guide](../MORE/OMNI%20DOCS/QUICK_START.md)
- [Frequently asked questions](../MORE/OMNI%20DOCS/FAQ.md)
- [Compatibility guide](../MORE/OMNI%20DOCS/COMPATIBILITY.md)
- [Legal documents](../MORE/OMNI%20LEGALS)
- [Report a bug or suggest an idea](https://github.com/jssrll01/OMNI/issues)

**Owner:** Jessrell Molon Custodio ([@jssrll01](https://github.com/jssrll01))
