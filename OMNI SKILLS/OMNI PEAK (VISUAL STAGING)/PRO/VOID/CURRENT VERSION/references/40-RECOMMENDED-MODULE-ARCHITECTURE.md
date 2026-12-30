---
name: recommended-module-architecture
description: Recommended 26-skill modular architecture for scaling OMNI PEAK (Visual Staging) across 6 domain tiers—FOUNDATION, DIMENSION, LIGHT AND FOCUS, LAYOUT, PRODUCTION, and QUALITY.
module: 40
series: OMNI PEAK — Visual Staging
---

# 40. RECOMMENDED MODULE ARCHITECTURE

> **Core Doctrine:** When splitting or packaging OMNI PEAK (Visual Staging) into standalone, composable Claude skills, organize them into **6 clear architectural tiers (26 modules total)** so Claude loads only the exact expertise required for a task—keeping context sharp, fast, and conflict-free.

---

## 1. Visual Attention Psychology of Modular Skill Routing

Modularizing staging skills mirrors how a senior art director works:
- **Separate Decisions Before Pixels:** Locking `FOUNDATION` and `DIMENSION` before touching `LIGHT AND FOCUS` prevents premature polishing of a weak composition.
- **Focused Context = Sharper Taste:** Loading `omni-peak-stage-shadow` and `omni-peak-stage-lighting` together gives hyper-specific optical precision without burying the instructions in unrelated export rules.

---

## 2. The 6-Tier, 26-Module Architecture

### Tier 1: FOUNDATION (5 Modules)
Governs visual perception, hierarchy, balance, color polarity, and readable typography.
- **`omni-peak-stage-foundations`** — Core staging doctrine, eye-tracking psychology, and honest visual hierarchy.
- **`omni-peak-stage-depth-perception`** — Occlusion, relative size, aerial perspective, elevation, and figure-ground cues.
- **`omni-peak-stage-composition`** — Rule of thirds, optical balance, sacred zones, breathing room, and flow lines.
- **`omni-peak-stage-color-and-background`** — Canvas polarity, hue harmony, brand accent restraint, and subtle backdrops.
- **`omni-peak-stage-typography`** — Flat anchor headlines, readable hierarchy, pairing discipline, and thumbnail clarity.

### Tier 2: DIMENSION (4 Modules)
Governs spatial projection, camera rigs, rotation angles, isometric math, and plane separation.
- **`omni-peak-stage-camera`** — Perspective focal length, vanishing-point unity, horizon line, and shared camera models.
- **`omni-peak-stage-rotation`** — Pitch/yaw/roll limits (`rotateX/Y/Z`) that preserve UI legibility.
- **`omni-peak-stage-isometric`** — Parallel projection, SSR face transforms (`86.6%`, `±30°`), and grid gutters.
- **`omni-peak-stage-layering`** — Plane taxonomy (`COPY`, `FX`, `HERO`, `SUPPORT`, `AMBIENT`), overlap (`12%–40%`), Z-depth.

### Tier 3: LIGHT AND FOCUS (4 Modules)
Governs illumination rigs, drop-shadow physics, ambient suppression, and soft-focus framing.
- **`omni-peak-stage-lighting`** — Key/fill/ambient/rim rig, `1 px` rim highlights, diagonal glare (`0%–8%`).
- **`omni-peak-stage-shadow`** — Multi-layer hue-tinted shadows, `E1–E5` elevation scale, and contact shadows.
- **`omni-peak-stage-dimming`** — Brightness (`0.45–0.70`), scrims (`30%–65%`), saturation/contrast suppression.
- **`omni-peak-stage-soft-focus`** — Blur-by-plane calibration, edge dissolution, bokeh, and subtle vignettes (`10%–35%`).

### Tier 4: LAYOUT (5 Modules)
Governs staging patterns, screen collections, device frames, store sequences, and reusable presets.
- **`omni-peak-stage-hero`** — Single-focus flagship compositions (`A01`, `A02`, `A12`) and sacred-zone copy framing.
- **`omni-peak-stage-collage`** — Multi-screen fans, stacks, walls, and isometric grids (`A07`, `A08`, `A09`).
- **`omni-peak-stage-mockups`** — Device frame selection (6 styles), aspect-ratio integrity, and frame licensing.
- **`omni-peak-stage-store-sets`** — Cohesive multi-slide App Store / Play Store panoramas and token continuity.
- **`omni-peak-stage-presets`** — Locked 8-token style presets and centralized stage token contracts.

### Tier 5: PRODUCTION (5 Modules)
Governs execution pipelines, non-destructive image editing, and optimized asset export.
- **`omni-peak-stage-css3d`** — HTML/CSS 3D rendering, `preserve-3d` hygiene, and Playwright capture.
- **`omni-peak-stage-svg`** — Vector parallel projection, SVG filters, `clipPath`, and expanded filter regions.
- **`omni-peak-stage-raster`** — Default Pillow/NumPy/OpenCV 9-step pipeline with premultiplied alpha.
- **`omni-peak-stage-image-editing`** — Geometry, masking, tone matching, cleanup, hero purity, surgical revisions.
- **`omni-peak-stage-export`** — Working sizes, PNG/JPEG(`85–92`)/WebP formats, performance, and deliverables.

### Tier 6: QUALITY (3 Modules)
Governs defect diagnosis, quantitative scoring, inclusive legibility, and ethical honesty.
- **`omni-peak-stage-critique`** — 14 failure modes, triage order, 50-point rubric (`≥ 42/50`), and test suite (`T01–T10`).
- **`omni-peak-stage-accessibility`** — WCAG `4.5:1` / `3:1` contrast, composition alt text, non-color ranking, flat copy.
- **`omni-peak-stage-integrity`** — Truthful product representation, concept labels, zero fake stats, PII scrubbing, rights.

---

## 3. Mapping Current Reference Files (`15–41`) to the 6 Tiers

| Tier | Current Reference Modules Covering It |
| :--- | :--- |
| **FOUNDATION** | `15` (Spacing/Occlusion), `20` (Surfaces/Finish), `24` (Tokens) |
| **DIMENSION** | `15` (Z-Depth), `26` (CSS 3D), `27` (SVG/Isometric) |
| **LIGHT AND FOCUS** | `16` (Lighting), `17` (Shadow), `18` (Dimming), `19` (Soft Focus) |
| **LAYOUT** | `21` (Mockups), `22` (Archetypes), `23` (Presets), `24` (Tokens) |
| **PRODUCTION** | `25` (Prep), `26` (CSS3D), `27` (SVG), `28` (Raster), `29` (Design Tools), `30` (Editing), `31` (Export), `32` (Perf), `39` (Deliverables) |
| **QUALITY** | `33` (Accessibility), `34` (Truth/Privacy/Rights), `35` (Workflow), `36` (Failures), `37` (Scoring), `38` (Tests) |
