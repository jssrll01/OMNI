---
name: deliverables
description: Canonical visual staging deliverable formats and handoff standards—staged images at required sizes, multi-image screenshot sets, size and format variants of one scene, transparent background cutouts, and revised images after critique.
module: 39
series: OMNI PEAK — Visual Staging
---

# 39. DELIVERABLES

> **Core Doctrine:** A visual staging project is never finished until the **exact deliverable files** are exported cleanly, organized predictably, visually verified at both full size and thumbnail size, and accompanied by a concise handoff note. Never ship raw code, unrendered mockups, or ambiguous unnamed exports when the brief calls for finished staged images.

---

## 1. Visual Attention Psychology of Clean Deliverable Handoff

How you package and present final deliverables directly shapes perceived craftsmanship:

1. **Cohesive Set Continuity Builds Brand Authority:** In multi-image screenshot sets (e.g., App Store panoramas or pitch-deck sequences), locked camera angles, unified rim lights, and consistent elevation tokens make the entire product feel engineered by one cohesive team.
2. **Variant Fidelity Protects Recognition:** When one flagship scene is adapted across `2400×1350`, `1080×1080`, `1080×1350`, `1080×1920`, and `1200×630`, the hero focal relationship must remain immediately recognizable across every crop.
3. **Surgical Revision Clarity Builds Client Trust:** Delivering revised images with *only* the requested element changed proves technical discipline and prevents regressions.

---

## 2. The Five Canonical Deliverable Types

| # | Deliverable Type | Core Specification | Primary Modules Used | Verification Gate |
| :-: | :--- | :--- | :--- | :--- |
| **1** | **Staged images at required sizes** | Finished lossless PNG (or requested WebP / JPEG `85–92`) matching exact target `W × H` dimensions | Mod 28, 31, 35 | Exact pixel dimensions, `≥ 42/50` rubric score (Mod 37) |
| **2** | **Multi-image screenshot sets** | Cohesive sequence (3–10+ slides) sharing locked tokens, typography, lighting, and archetype rhythm | Mod 22, 23, 24, 31 | Token parity across every slide; consistent hero weight |
| **3** | **Size and format variants of one scene** | Master scene re-composed cleanly for landscape, square, portrait, story, and OG share ratios in PNG/WebP/JPEG | Mod 31, 32, 33 | No stretched ratios, safe copy margins on every crop |
| **4** | **Transparent background cutouts** | Crisp alpha-channel PNG (or WebP) of staged device/UI clusters with premultiplied-clean edges and intact shadows | Mod 28, 30, 31 | Zero dark fringes, zero clipped shadows, full alpha clean |
| **5** | **Revised images after critique** | Updated render where **only the named defect/element** changes while every other pixel stays consistent | Mod 30, 36, 37 | Side-by-side diff confirms zero unintended regressions |

---

## 3. Packaging & Naming Conventions

Keep exported filenames deterministic, sortable, and self-documenting:

```text
deliverables/
├── 01-hero-landscape-2400x1350.png
├── 02-hero-square-1080x1080.png
├── 03-hero-portrait-1080x1350.png
├── 04-hero-story-1080x1920.png
├── 05-hero-og-1200x630.png
├── cutouts/
│   └── hero-device-cluster-alpha.png
├── store-set/
│   ├── slide-01-overview-1290x2796.png
│   ├── slide-02-workflow-1290x2796.png
│   └── slide-03-insights-1290x2796.png
├── revisions/
│   └── 01-hero-landscape-2400x1350-v2.png
└── HANDOFF-NOTES.md
```

---

## 4. Handoff Note Requirements (Included With Every Delivery)

Every deliverable package should include a brief, plain-text handoff note covering:
- **Canvas & Format Summary:** Exact pixel sizes and file formats exported.
- **Preset & Archetype Used:** Which style preset (Mod 23) and layout archetype (Mod 22) governed the render.
- **Assumptions & Labeling:** Any concept labels, sample data disclosures, or source aspect-ratio crops applied (Mod 34).
- **Composition Alt Text:** Ready-to-use descriptive alt text for web accessibility (Mod 33).

---

## 5. Pre-Flight Quality Checklist

- [ ] **Exact Deliverable Match:** All requested formats, sizes, and variants are present and rendered.
- [ ] **Multi-Image Cohesion:** Store/slide sets share locked camera, light, radius, and copy tokens.
- [ ] **Cutout Hygiene:** Transparent cutouts show zero dark alpha fringes and zero clipped drop shadows.
- [ ] **Revision Discipline:** Post-critique revisions modify only the requested element(s).
- [ ] **Handoff Complete:** Naming is clean, alt text is written, and assumptions are transparently noted.
