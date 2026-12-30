# OMNI PEAK — Visual Staging Index (v11.0)

Complete catalog of all 28 structured reference modules included in this release.

| Module | File Path | Lines | Core Focus | Key Quantitative Anchors |
| :--- | :--- | :---: | :--- | :--- |
| **Core** | `SKILL.md` | — | Master Claude skill entry & routing | Routes Modules 15 → 42 |
| **15** | `references/15-SPACING-OVERLAP-AND-OCCLUSION.md` | **445** | Spacing, overlap, Z-depth, sacred zones | Overlap `12%–40%` · Gap `3%–8%` · `translateZ 60–160 px` |
| **16** | `references/16-LIGHTING-MODEL.md` | **389** | Key, fill, ambient, rim light, glare, falloff | Key top-left/top-center · Rim `1 px` `8%–18%` · Glare `0%–8%` |
| **17** | `references/17-DROP-SHADOW-SEPARATION.md` | **390** | Multi-layer shadows, E1–E5 scale, floor planes | `E1`–`E5` (2–3 layers, hue-tinted, 1 direction) |
| **18** | `references/18-DIMMED-BACKGROUND-SCREENS.md` | **245** | Dimmed background & ambient UI screens | Bright `0.45–0.70` · Scrim `30%–65%` · Sat `0.50–0.80` · Con `0.80–0.90` |
| **19** | `references/19-SOFT-FOCUS-AND-EDGE-FRAMING.md` | **201** | Soft focus, blur planes, vignettes, bokeh | `1080 px`: Near `2–4 px` · Far `6–12 px` · Bokeh `8–20 px` · Vig `10%–35%` |
| **20** | `references/20-SURFACES-EDGES-AND-FINISH.md` | **163** | Radii, thickness, glass, reflection, grain | `inner = outer − pad` · `2–10` edges · Refl `8%–20%` · Grain `1%–3%` |
| **21** | `references/21-DEVICE-FRAMES-AND-MOCKUPS.md` | **154** | Device frames, mockups, licensing ethics | 6 frame styles · 1 style/scene · exact ratio |
| **22** | `references/22-LAYOUT-ARCHETYPES.md` | **70** | 15 canonical layout archetypes & selector | `A01`–`A15` mapped by screen count & goal |
| **23** | `references/23-STYLE-PRESETS.md` | **120** | 8 complete visual staging style presets | Full 8-token optical contract per preset |
| **24** | `references/24-STAGE-TOKEN-SYSTEM.md` | **182** | Centralized CSS/JSON stage token contract | 11 token groups · 1-token restyle |
| **25** | `references/25-SCREENSHOT-PREPARATION.md` | **63** | Pre-staging screenshot capture & hygiene | `2×/3×` PNG · solid redaction · silhouettes |
| **26** | `references/26-RENDER-METHOD-HTML-CSS-3D.md` | **124** | HTML/CSS 3D pipeline & headless export | `preserve-3d` rules · Playwright `2×/3×` PNG |
| **27** | `references/27-RENDER-METHOD-SVG-2D-MATRIX.md` | **107** | SVG parallel projection & SSR iso faces | `86.6%` / `±30°` · expanded filter region |
| **28** | `references/28-RENDER-METHOD-PYTHON-RASTER.md` | **103** | Default Pillow/NumPy/OpenCV raster pipeline | 9-step · shared camera · premultiplied alpha |
| **29** | `references/29-RENDER-METHOD-DESIGN-TOOLS.md` | **61** | Non-destructive Figma/Photoshop workflows | Smart objects · `COPY/FX/HERO/SUPPORT/AMBIENT` |
| **30** | `references/30-IMAGE-EDITING-OPERATIONS.md` | **70** | Geometry, masking, tone, effects, cleanup | Hero geometry-only · non-destructive edits |
| **31** | `references/31-CANVAS-SIZES-AND-EXPORT.md` | **51** | Working sizes & PNG/JPEG/WebP exports | `2400×1350`, `1080×1080`, JPEG `85–92` |
| **32** | `references/32-RENDER-PERFORMANCE.md` | **46** | Speed optimizations & layer reuse | Pre-resize · downscaled blur · `2×` SS |
| **33** | `references/33-ACCESSIBILITY.md` | **60** | Contrast, alt text, non-tilt & mobile legibility | `4.5:1` body · `3:1` large text |
| **34** | `references/34-TRUTHFULNESS-PRIVACY-AND-RIGHTS.md` | **44** | Ethics, honesty, PII scrubbing & licensing | Real product · no fake stats/PII |
| **35** | `references/35-STANDARD-OPERATING-WORKFLOW.md` | **49** | End-to-end 15-step operating workflow | Steps 1 → 15 · dual-size QA |
| **36** | `references/36-FAILURE-MODES-AND-FIXES.md` | **57** | 14 staging defects & surgical fixes | Structural → Optical → Finish |
| **37** | `references/37-QUALITY-CHECKLIST-AND-SCORING.md` | **47** | 10-criteria 50-point QA rubric | Pass **`≥ 42 / 50`** · zero `0–2` gates |
| **38** | `references/38-TEST-CASES.md` | **36** | 10 acceptance tests (`T01`–`T10`) | Single, store, iso, PII, dark-on-dark |
| **39** | `references/39-DELIVERABLES.md` | **76** | 5 deliverable types & handoff standards | Sizes, sets, variants, cutouts, revisions |
| **40** | `references/40-RECOMMENDED-MODULE-ARCHITECTURE.md` | **79** | 6-tier, 26-skill modular architecture | `FOUNDATION` → `QUALITY` |
| **41** | `references/41-STANDARD-MODULE-TEMPLATE.md` | **97** | 16-field standard module contract | Uniform authoring spec |
| **42** | `references/42-FINAL-DESIGN-PRINCIPLE.md` | **61** | Closing design philosophy & capstone gate | Direct the eye, keep product real |

## Scripts
- `scripts/stage.py`: renders 1 to 3 screenshots into a showcase PNG.
- `scripts/selftest.py`: smoke test for the renderer.
