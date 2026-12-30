---
name: quality-checklist-and-scoring
description: Objective 50-point visual staging rubric (10 criteria scored 0–5), mandatory pass threshold (42/50+), and automatic critical-fail gate rules on hero clarity, readability, and truthfulness.
module: 37
series: OMNI PEAK — Visual Staging
---

# 37. QUALITY CHECKLIST AND SCORING

> **Core Doctrine:** Never ship on vibes alone. Every rendered composition must pass this **10-point, 50-point maximum quantitative rubric**. A stage passes **only** at **`42 / 50` or higher**—and **zero scores of `0–2` are allowed** on **Hero**, **UI Sharpness**, **Readability**, or **Truthfulness**.

---

## 1. The 10-Criterion Scoring Rubric (`0` to `5` Each)

| # | Criterion | Score (`0–5`) | Critical Gate? | What a `5 / 5` Looks Like |
| :-: | :--- | :---: | :---: | :--- |
| **1** | **Hero is obvious in one second** | `[ ] / 5` | **YES** (≥ `3`) | Eye locks onto the flagship screen instantly at thumbnail scale |
| **2** | **Depth reads with consistent cues** | `[ ] / 5` | — | Size, overlap, blur, and elevation all tell the same spatial story |
| **3** | **One camera and one light** | `[ ] / 5` | — | Unified vanishing point, single key light vector across all planes |
| **4** | **UI is sharp and undistorted where it matters** | `[ ] / 5` | **YES** (≥ `3`) | Crisp `2×/3×` hero pixels, exact aspect ratio, mild readable angle |
| **5** | **Shadows match elevation** | `[ ] / 5` | — | Tight contact shadow on low cards; soft wide `E4/E5` on hero |
| **6** | **Background supports, never competes** | `[ ] / 5` | — | Dimmed, low-contrast ambient layers stay quiet and cohesive |
| **7** | **Copy is readable at thumbnail size** | `[ ] / 5` | **YES** (≥ `3`) | Short, high-contrast (`4.5:1` / `3:1`) headline reads effortlessly |
| **8** | **Edges are clean, no accidental tangents or slivers** | `[ ] / 5` | — | Zero jaggies, dark fringes, clipped shadows, or awkward edge kisses |
| **9** | **Content is truthful and private data is removed** | `[ ] / 5` | **YES** (≥ `3`) | Real UI or labeled concept; zero fake metrics; PII/keys scrubbed |
| **10** | **Export matches size and format** | `[ ] / 5` | — | Exact requested `W × H`, lossless PNG / JPEG(85–92) / WebP |

---

## 2. Pass / Fail Thresholds

- **PASS:** Total score **`42 / 50` or higher** **AND** every critical-gate item (**#1 Hero**, **#4 UI Sharpness**, **#7 Copy Readability**, **#9 Truthfulness**) scores **`3`, `4`, or `5`**.
- **AUTO-FAIL:** Any total score `< 42`, **OR** any score of **`0`, `1`, or `2`** on Hero, UI Sharpness, Readability, or Truthfulness—even if the other criteria score `5 / 5`.

---

## 3. Scoring Scale Calibration

| Score | Meaning | Action Required |
| :-: | :--- | :--- |
| **`5`** | Studio-grade, zero defects | Ship immediately |
| **`4`** | Strong, tiny polish possible | Ship or minor tweak |
| **`3`** | Acceptable baseline | Fix if time allows |
| **`2`** | Visible flaw distracting viewer | **Must fix before delivery** |
| **`1`** | Severe defect breaking hierarchy/trust | **Must rebuild layer** |
| **`0`** | Missing or actively misleading | **Hard fail / block export** |
