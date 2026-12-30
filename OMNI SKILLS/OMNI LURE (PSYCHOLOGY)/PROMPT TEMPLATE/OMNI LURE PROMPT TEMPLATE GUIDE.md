# OMNI LURE (PSYCHOLOGY) — Prompt Template Guide

Guide for using **`OMNI LURE FULL PSYCHOLOGY PROMPT TEMPLATE.txt`** inside Claude workflows powered by **OMNI LURE (PSYCHOLOGY)**.

> **Scope note:** This suite is **psychology**, not general academic research (which lives in `OMNI MAX`). The template is structured around human behavior, subtext reading, persuasion, rhetoric, negotiation, defense, and calibrated communication.

---

## 1. Choosing Your Model: `PRO` vs `FLASH`

| Model | Package & Footprint | Best Used For | Recommended Template Mode |
| :--- | :--- | :--- | :--- |
| **PRO** | Master pack (`SKILL.md`, `README.md`, `INDEX.md` + 87 reference modules across 32 domains) | Deep behavioral analysis, multi-angle message breakdowns, manipulation forensics, negotiation playbooks, rhetoric/speeches, long-form persuasion | Fill sections 1–7; set Length to `STANDARD` or `FULL DEEP DIVE` |
| **FLASH** | Lightweight 3-file pack (`SKILL.md`, `README.md`, `INDEX.md`) | Fast, accurate replies, quick message reads, instant tone calibration, low token overhead | Fill sections 1, 3, 4, 5 only; leave section 6 blank; set Length to `ULTRA-SHORT` or `CONCISE` |

---

## 2. Field-by-Field Breakdown

1. **Model Selection (`//1`):** Check `PRO` or `FLASH` so Claude matches your installed skill pack's depth and speed rules.
2. **Primary Mode (`//2`):** Pick one main mode (or combine two, such as *Message & Subtext Reading* + *Reply & Framing Draft*). Avoid checking every box at once unless you want a long audit.
3. **Situation & Context (`//3`):** Give just enough context so the reading is grounded—who holds authority, your history, and where the exchange happened (DM vs. live meeting changes tone completely).
4. **Input Material (`//4`):** Paste the **exact wording** verbatim inside the quotes. Summarizing removes the micro-cues (hedging, guilt framing, urgency, passive shifts) that psychology analysis depends on.
5. **Objective & Constraints (`//5`):** Define the concrete end state (e.g., *decline without friction*, *hold the price*, *spot whether this claim is credible*). Specify tone and hard limits.
6. **Reference Domains (`//6`):** Leave as `AUTO` for normal use, or list 1–3 exact `references/<domain>/` folders to focus `PRO` tightly. Skip this section for `FLASH`.
7. **Output Format (`//7`):** Check only the sections you actually want back. Checking `Reply Options` gives you calibrated choices side-by-side instead of one rigid script.
8. **Execution Rules (`//8`):** Keep these intact—they enforce observation-vs-interpretation separation, prevent armchair diagnosis, and lock `FLASH` into fast-reply mode.

---

## 3. Mode-to-Domain Routing (`PRO` Reference Map)

Use this table when manually targeting domains in section `//6` of the template:

| Task / Mode | Primary `references/` Domains | Useful Secondary Domains |
| :--- | :--- | :--- |
| Message & Subtext Reading | `nonverbal`, `communication`, `emotion` | `cognitive`, `personality`, `mind` |
| Reply & Framing Draft | `communication`, `influence`, `negotiation` | `emotion`, `trust`, `culture` |
| Persuasion & Rhetoric | `persuasion`, `rhetoric`, `influence` | `diffusion`, `marketing`, `deliverables` |
| Negotiation & De-escalation | `negotiation`, `emotion`, `trust` | `communication`, `leadership`, `organizational` |
| Manipulation Defense & Forensics | `defense`, `protection`, `information` | `psywar`, `rhetoric`, `trust` |
| Social, Crowd & Influence Ops | `social`, `crowd`, `diffusion` | `political`, `digital`, `leadership`, `culture` |
| Behavioral & Decision Analysis | `behavioral`, `mind`, `cognitive` | `development`, `personality`, `foundations` |
| Mental Health & Support Contexts | `health`, `emotion`, `professional` | `development`, `protection` |
| Study Quality & Fact Check | `research`, `information`, `quality` | `rhetoric`, `foundations` |

> *Note:* The `research` domain inside `OMNI LURE PRO` specifically covers psychological research literacy, classic studies, and evidence evaluation—it does not turn the suite into `OMNI MAX`.

---

## 4. Quick Examples

### Example A — `PRO` (Deep Breakdown & Negotiation)

```text
//1. MODEL SELECTION
[x] PRO

//2. PRIMARY MODE
[x] Message & Subtext Reading
[x] Negotiation & De-escalation
[x] Manipulation Defense/Forensics

//3. SITUATION & CONTEXT
- Background: Client approved scope last week; now asking for two extra features for free before paying the balance.
- Relationship & power balance: Repeat freelance client; balance is overdue by 4 days.
- Medium / channel: WhatsApp DM

//4. INPUT MATERIAL
"""
Hey! We're almost ready to release payment, just thought you could quickly throw in the admin export and mobile tweaks too since we're planning to send you more projects next month. You've always been super flexible about this stuff.
"""

//5. OBJECTIVE & CONSTRAINTS
- Primary goal: Get the original invoice paid first and price the extra work separately without burning the relationship.
- Target tone & voice: Calm, professional, firm, zero defensiveness.
- Hard constraints: Under 80 words for the final reply.
- Urgency / risk level: MEDIUM (revenue + ongoing client relationship)

//6. REFERENCE DOMAINS
Selection: negotiation, defense, trust, influence

//7. OUTPUT FORMAT
[x] Direct Answer / Core Read
[x] Tactics / Fallacies / Patterns Check
[x] Reply Options
[x] Blind Spots & Risks
Length: STANDARD
```

### Example B — `FLASH` (Fast Reply Mode)

```text
//1. MODEL SELECTION
[x] FLASH

//2. PRIMARY MODE
[x] Reply & Framing Draft

//3. SITUATION & CONTEXT
- Background: Friend canceled plans twice last minute, now asking to reschedule tonight.
- Medium / channel: SMS

//4. INPUT MATERIAL
"""
so sorry again!! free tonight? i promise ill make it up to u
"""

//5. OBJECTIVE & CONSTRAINTS
- Primary goal: Keep things warm without committing to a third last-minute cancellation.
- Target tone & voice: Light, casual, unbothered, brief.

//7. OUTPUT FORMAT
[x] Reply Options
Length: ULTRA-SHORT
```

---

## 5. File Paths & Naming Standards

```text
OMNI SKILLS/OMNI LURE (PSYCHOLOGY)/
├── PRO/
├── FLASH/
├── MODELS LIST.txt
└── PROMPT TEMPLATE/
    ├── OMNI LURE FULL PSYCHOLOGY PROMPT TEMPLATE.txt
    └── OMNI LURE PROMPT TEMPLATE GUIDE.md
```

- Keep all filenames free of underscores to match the suite's standardized naming convention.
- Keep `MODEL = FLASH` prompts lean (drop section `//6` and uncheck heavy breakdowns) so Claude returns fast, high-signal answers.
- Update the domain table whenever modules are added or reorganized in a new `OMNI LURE PRO` semantic release (`V1.x.x`).
