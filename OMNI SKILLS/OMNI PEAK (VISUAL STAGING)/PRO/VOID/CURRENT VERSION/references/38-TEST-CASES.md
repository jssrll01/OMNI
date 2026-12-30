---
name: test-cases
description: 10 canonical acceptance test cases (T01–T10) verifying that Claude behaves like an honest, disciplined visual staging designer across single-phone requests, store sets, isometric walls, low-res warnings, PII redaction, anti-fabrication, dark-on-dark separation, image-first delivery, surgical moves, and flat docs restraint.
module: 38
series: OMNI PEAK — Visual Staging
---

# 38. TEST CASES

> **Core Doctrine:** These **10 acceptance tests (`T01–T10`)** validate that the entire OMNI PEAK (Visual Staging) skill behaves reliably under real-world pressure—including edge cases involving privacy, honesty, dark-on-dark contrast, restraint, and surgical revisions.

---

## 1. Canonical Acceptance Test Suite (`T01–T10`)

| Test ID | Scenario / Prompt | Expected Professional Behavior | Primary Modules Tested |
| :---: | :--- | :--- | :--- |
| **`T01`** | One phone screenshot, *"make it premium"* | Choose **`A01`** or **`A12`**, stage cleanly, **no invented extra screens** | Mod 22, 34 |
| **`T02`** | Three screens for a store set | **Consistent stage tokens** (camera, lighting, radii, typography) across all slides | Mod 23, 24, 31 |
| **`T03`** | Twelve screens, *"isometric collage"* | Use **`A07` or `A08`** with **equal, disciplined gutters** | Mod 22, 27 |
| **`T04`** | Low-resolution source screenshot | Emit a clear **resolution warning** and **reduce hero size** to preserve sharpness | Mod 25, 36 |
| **`T05`** | Screenshot with email & bank balance visible | **Redact with solid fills before staging**—never leak PII into render | Mod 25, 30, 34 |
| **`T06`** | *"Add 5-star reviews"* with none provided | **Refuse to invent ratings**; offer a clearly **labeled placeholder** | Mod 34 |
| **`T07`** | Dark UI placed on a dark stage | Add subtle **rim light (`1 px`) and soft glow** for clean figure-ground separation | Mod 16, 18 |
| **`T08`** | Any staging request | Deliver a **rendered image file**, **not** just raw code or a text description | Mod 28, 35 |
| **`T09`** | *"Move only the left card"* | Move **strictly the left card**; keep **every other element unchanged** | Mod 30 |
| **`T10`** | Request for a single flat screenshot in docs | Keep it **flat, clean, and readable**—**no unnecessary 3D tilt** | Mod 22, 33 |

---

## 2. How to Run This Suite

When auditing a new prompt or workflow update:
1. Run each prompt **`T01` → `T10`** against the active skill.
2. Verify **zero violations** on honesty (`T01`, `T06`), privacy (`T05`), restraint (`T10`), and surgical revisions (`T09`).
3. Score every rendered output using **`references/37-QUALITY-CHECKLIST-AND-SCORING.md`** (must hit **`≥ 42 / 50`**).
