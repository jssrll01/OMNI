# OMNI KATHA — Prompt Template Guide

Quick guide for using `OMNI KATHA FULL PSYCHOLOGY PROMPT TEMPLATE.txt` with **OMNI KATHA SPARK** and **OMNI KATHA STUDIO**.

## 1. Which model to activate?

Activate **only one** model at a time to avoid workflow conflicts.

| Step | Model | What to do |
| :--- | :--- | :--- |
| **1. Draft** | **OMNI KATHA SPARK** | Fill the template, set `[MODE]` to `SPARK`, and lock in your pitch, VO script, and rough FPV camera outline. |
| **2. Produce** | **OMNI KATHA STUDIO** | Deactivate **SPARK**, activate **STUDIO**, and paste SPARK's handoff block (or run the template with `[MODE]` set to `STUDIO`). |

## 2. How to fill the template fast

* **Start with the ordinary detail:** Pinoy psychological horror hits harder when the setting feels familiar (late-night jeepney, sari-sari store, boarding house, brownout hallway).
* **Pick one psychological trigger:** Keep the story anchored to a single concept (e.g., *false memory*, *hypervigilance*, *guilt projection*) instead of stacking too many twists.
* **Keep one recurring prop:** Give a simple object (key, fare receipt, electric fan, phone screenshot) a second meaning during the reveal.
* **Leave scenes blank if brainstorming:** You only need `PSYCHOLOGICAL CORE` and `CHARACTERS & SETTING` for **SPARK** to draft a strong 5-scene outline.

## 3. Handoff checklist (SPARK -> STUDIO)

Before switching to **STUDIO**, make sure your **SPARK** output includes:
- `## TITLE`
- `## LOGLINE & HOOK`
- `## CHARACTERS & SETTING`
- `## VOICE-OVER SCRIPT`
- `## FPV CAMERA OUTLINE`

## 4. Environment reminder

* **SPARK:** Drafting works in any chat. Storyboard and 2D video need Python, Playwright, Pillow, numpy and FFmpeg.
* **STUDIO:** Requires **Python 3** and **FFmpeg** on PATH for storyboard automation and 30 fps FPV rendering.
