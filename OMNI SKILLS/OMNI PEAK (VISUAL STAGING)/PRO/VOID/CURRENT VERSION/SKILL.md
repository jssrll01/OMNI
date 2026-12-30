---
name: omni-peak-visual-staging
description: Turn app, web or game screenshots into polished showcase images (store screenshots, portfolio shots, landing page heroes, social posts, device mockups, isometric walls). Use whenever the user wants screenshots made premium, staged, mocked up, framed, tilted, given depth, shadows or lighting, or asks why a showcase image looks flat, cluttered or amateur, even if they never say "staging". Includes a ready Python renderer.
---

# OMNI PEAK: Visual Staging

Direct the eye. Keep the product real and readable. Deliver an image file, not a description.

## Fast path (1 to 3 screenshots)

1. Look at every screenshot. Find private data (names, emails, balances, keys) and note its boxes in source pixels.
2. Render, hero first:
   ```bash
   python scripts/stage.py hero.png left.png right.png -o out.png --preset midnight --headline "Short benefit"
   ```
   Options: `--preset midnight|studio|aurora|mono`, `--size 1080x1350`, `--yaw 0` (flat, use for docs), `--redact boxes.json` as `{"hero.png": [[x,y,w,h]]}`.
3. Read the JSON warnings and fix each one.
4. Open the output and check: hero wins in one second, side cards cover nothing important, headline reads at phone width, no private data visible.
5. Report what you changed and what you did not check.

Requires Pillow and NumPy. Smoke test: `python scripts/selftest.py` prints `OK: ...`.

The script covers solid dimming, one camera, soft shadows, rounded masks, headline contrast and upscale warnings. It does not do device frames, isometric walls, blur, grain or reflections. For those, write code from the matching module below.

## Rules that never bend
- No invented ratings, reviews, numbers, screens or features.
- Redact with solid fills, never blur.
- Never stretch a screenshot.
- When asked to change one element, change only that element.

## Which module to read
| Need | Read |
|---|---|
| Looks flat or muddy | 36, then 16 and 17 |
| Cluttered, hero unclear | 15, 18, 22 |
| Frames or browser window | 21 |
| 4+ screens or isometric | 22, 27 |
| HTML/CSS 3D route | 26 |
| Figma or Photoshop route | 29 |
| Store set or export sizes | 31, 39 (verify current store specs) |
| Final grading | 37 (pass: 42/50 and every critical gate 3+) |

## When numbers disagree
- Near support cards (readable context): brightness 0.70 to 0.94. Module 18's 0.45 to 0.70 range applies to background (ambient) cards only.
- Critical gates are the four marked in Module 37: hero, UI sharpness, copy readability, truthfulness.

## All modules
1. **`references/15-SPACING-OVERLAP-AND-OCCLUSION.md`** (445 lines) — Overlap (`12%–40%`), gaps (`3%–8%`), `translateZ` (`60–160 px`), sacred zones.
2. **`references/16-LIGHTING-MODEL.md`** (389 lines) — Key/fill/ambient/rim rig, `1 px` rim (`8%–18%` dark), diagonal glare (`0%–8%`).
3. **`references/17-DROP-SHADOW-SEPARATION.md`** (390 lines) — 2- and 3-layer shadows, `E1–E5` elevation scale, hue tinting, floor shadows.
4. **`references/18-DIMMED-BACKGROUND-SCREENS.md`** (245 lines) — Brightness (`0.45–0.70`), scrim (`30%–65%`), saturation (`0.50–0.80`), contrast (`0.80–0.90`).
5. **`references/19-SOFT-FOCUS-AND-EDGE-FRAMING.md`** (201 lines) — Blur per plane (`1080 px`: `2–4 px` near, `6–12 px` far, `8–20 px` bokeh), vignettes (`10%–35%`).
6. **`references/20-SURFACES-EDGES-AND-FINISH.md`** (163 lines) — Nested radius (`inner = outer − padding`), `2–10` edge thickness, reflections (`8%–20%`), grain (`1%–3%`).
7. **`references/21-DEVICE-FRAMES-AND-MOCKUPS.md`** (154 lines) — 6 frame styles, exact aspect-ratio integrity, 1 style per scene, licensing ethics.
8. **`references/22-LAYOUT-ARCHETYPES.md`** (70 lines) — All 15 layout archetypes (`A01`–`A15`) + screen-count selection guide.
9. **`references/23-STYLE-PRESETS.md`** (120 lines) — 8 complete style presets with locked 8-token contracts.
10. **`references/24-STAGE-TOKEN-SYSTEM.md`** (182 lines) — Centralized CSS/JSON stage tokens so changing one token restyles the entire scene.
11. **`references/25-SCREENSHOT-PREPARATION.md`** (63 lines) — `2×/3×` capture, lossless PNG, clean status bar, solid-fill redaction, exact crops, distinct silhouettes.
12. **`references/26-RENDER-METHOD-HTML-CSS-3D.md`** (124 lines) — HTML/CSS 3D canonical classes, `preserve-3d` flattening gotchas, Playwright headless PNG export.
13. **`references/27-RENDER-METHOD-SVG-2D-MATRIX.md`** (107 lines) — Parallel projection, SSR isometric faces, SVG filter primitives, expanded filter regions.
14. **`references/28-RENDER-METHOD-PYTHON-RASTER.md`** (103 lines) — Default Pillow/NumPy/OpenCV 9-step raster pipeline, shared camera model, premultiplied alpha.
15. **`references/29-RENDER-METHOD-DESIGN-TOOLS.md`** (61 lines) — Non-destructive Figma/Photoshop workflow: smart objects, variables, `COPY/FX/HERO/SUPPORT/AMBIENT`.
16. **`references/30-IMAGE-EDITING-OPERATIONS.md`** (70 lines) — Geometry, masking, tone/color matching, effects, cleanup, hero purity, surgical revisions.
17. **`references/31-CANVAS-SIZES-AND-EXPORT.md`** (51 lines) — Canonical working sizes, store spec checks, PNG/JPEG(85–92)/WebP formats.
18. **`references/32-RENDER-PERFORMANCE.md`** (46 lines) — Pre-resize sources, downscaled large blurs, layer caching, `2×` supersampling.
19. **`references/33-ACCESSIBILITY.md`** (60 lines) — Contrast `4.5:1` / `3:1`, composition alt text, no tilt-only essentials, non-color ranking.
20. **`references/34-TRUTHFULNESS-PRIVACY-AND-RIGHTS.md`** (44 lines) — Real product honesty, concept labels, zero invented stats/receipts, PII/key scrubbing.
21. **`references/35-STANDARD-OPERATING-WORKFLOW.md`** (49 lines) — Complete 15-step end-to-end operating workflow from brief to final delivery.
22. **`references/36-FAILURE-MODES-AND-FIXES.md`** (57 lines) — 14 canonical staging failure modes mapped to root causes & surgical fixes.
23. **`references/37-QUALITY-CHECKLIST-AND-SCORING.md`** (47 lines) — 10-criteria, 50-point scoring rubric (`≥ 42/50` pass gate, zero `0–2` on critical gates).
24. **`references/38-TEST-CASES.md`** (36 lines) — 10 canonical acceptance test cases (`T01`–`T10`) validating behavior under edge cases.
25. **`references/39-DELIVERABLES.md`** (76 lines) — 5 canonical deliverable types, naming convention, and handoff note standards.
26. **`references/40-RECOMMENDED-MODULE-ARCHITECTURE.md`** (79 lines) — 6-tier, 26-skill modular architecture (`FOUNDATION` → `QUALITY`).
27. **`references/41-STANDARD-MODULE-TEMPLATE.md`** (97 lines) — 16-field standard authoring template for every OMNI PEAK skill module.
28. **`references/42-FINAL-DESIGN-PRINCIPLE.md`** (61 lines) — Closing design philosophy: direct the eye honestly, never decorate at the expense of clarity.

