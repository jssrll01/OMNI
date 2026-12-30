---
name: image-editing-operations
description: Professional non-destructive image editing taxonomy for visual staging—geometry, masking, tone and color matching, optical effects, privacy cleanup, hero pixel preservation, and surgical revision discipline.
module: 30
series: OMNI PEAK — Visual Staging
---

# 30. IMAGE EDITING OPERATIONS

> **Core Doctrine:** Every pixel edit on a stage is either **structural**, **tonal**, **optical**, or **hygienic**. Professionals never smash edits destructively into the original screenshot—they keep sources untouched, preserve **hero pixels** with geometry-only transforms, and make **surgical revisions** that change only the named element.

---

## 1. Visual Attention Psychology of Clean Image Editing

1. **Unifying Tone Creates Believability:** When three screenshots captured on different days carry mismatched white balances (one slightly warm cream, one cool blue, one greenish), the brain instantly rejects them as a pasted collage. Matching temperature, tint, and exposure welds them into one shared room.
2. **Hero Pixel Integrity Builds Product Trust:** Heavy color-grading filters placed directly over a flagship UI distort brand colors and crush legibility. Giving the hero **geometry-only changes** (crop, resize, warp, rounded mask) keeps the real product 100% honest.
3. **Surgical Revisions Preserve Flow:** Clients lose trust when asking to *"nudge the headline 12 px higher"* accidentally shifts shadow alphas, blurs the hero, or alters card spacing.

---

## 2. The Five Canonical Operation Categories

| Category | Core Operations | Staging Purpose |
| :--- | :--- | :--- |
| **1. Geometry** | Crop, resize, straighten, extend canvas, perspective warp, rotate, skew, flip (for reflections) | Places assets into exact perspective and floor alignment |
| **2. Masking** | Rounded corners, alpha cutout, feathered masks, gradient masks | Shapes silhouettes and blends edges cleanly into canvas |
| **3. Tone & Color** | Exposure, brightness, contrast, saturation, temperature, tint | Matches tone across screens so all belong to one scene |
| **4. Effects** | Shadow, glow, rim light, scrim, blur, vignette, grain, reflection | Builds depth, atmosphere, lighting, and tactile finish |
| **5. Cleanup** | Redact private data, tidy status bar, remove stray edges | Eliminates distracting noise and protects user privacy |

---

## 3. Deep Dive: Operation Standards

### 3.1 Geometry
- **Crop & Straighten:** Lock exact screen boundaries (Module 25) before warping. Zero stray 1–2 px white desktop edges.
- **Extend Canvas:** Outpaint or extend solid/gradient backdrop cleanly rather than stretching edge pixels.
- **Flip for Reflections:** Flip vertically (`scaleY(-1)`), dim to **`8%–20%`** opacity, and fade fast (Module 20).

### 3.2 Masking
- **Rounded Corners:** Match real device radius; rasterize masks at `2×–4×` supersampling (Module 28) to avoid jagged stairs.
- **Feathered & Gradient Masks:** Use smooth alpha ramps for bottom fades, tilt-shift bands, and soft edge dissolution (Module 19).

### 3.3 Tone & Color Matching
- **Match Across Screens:** Align ambient and support screen temperature/tint subtly toward the **stage key light** and brand hue so every screen looks photographed inside the same room.
- **Hero Exemption:** Never tint or heavily grade the hero unless an explicit color correction is requested.

### 3.4 Cleanup
- **Redact Private Data:** Use **solid rounded fills** (Module 25)—never reversible Gaussian blur.
- **Tidy Status Bar:** Standardize time (`9:41`), Wi-Fi, signal, and full battery across every screen in the set.
- **Remove Stray Edges:** Trim scrollbars, floating debug tags, OS window shadows, and cursor arrows cleanly.

---

## 4. The Three Non-Negotiable Editing Rules

1. **Edit Non-Destructively — Keep Originals Untouched:** Always operate on copies, Smart Objects (Photoshop), Components (Figma), or read-only source assets in Python/HTML pipelines.
2. **Hero Pixels Get Geometry Changes Only (Unless Color Fix Requested):** Apply crop, resize, perspective warp, and rounded corner mask to the hero—keep its internal UI colors, contrast, and typography untouched at `1.00` brightness and `0 px` blur.
3. **Surgical Revisions:** When revising a stage, change **only the named element** and keep every other token, coordinate, shadow, and screen **bit-identical**.

---

## 5. Pre-Flight Quality Checklist

- [ ] **Originals Untouched:** Source PNGs remain completely unmodified on disk or inside Smart Objects.
- [ ] **Hero Purity:** Hero received geometry/masking only (zero unrequested tone/blur shifts).
- [ ] **Tonal Unity:** Supporting and ambient screens share consistent temperature, tint, and stage hue.
- [ ] **Clean Hygiene:** Private data redacted with solid fills; status bars consistent; zero stray 1 px edges.
- [ ] **Revision Discipline:** Latest revision altered strictly the requested element(s).
