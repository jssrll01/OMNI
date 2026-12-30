---
name: style-presets
description: The 8 canonical OMNI PEAK visual staging style presets—MIDNIGHT GLASS, CLEAN STUDIO, ISO BLUEPRINT, AURORA, EDITORIAL, CLAY SOFT, NEON ARCADE, and MONO PRO—defining full lighting, elevation, angle, dim, blur, accent, and typography tokens.
module: 23
series: OMNI PEAK — Visual Staging
---

# 23. STYLE PRESETS

> **Core Doctrine:** A style preset is not just a background color—it is a **complete, locked optical contract** governing light direction, elevation, camera angle, background dimming, blur, accent restraint, and typography. Locking all 8 parameters together prevents amateur "mixed-theme" collages.

---

## 1. The Eight Canonical Style Presets

Every preset defines **8 synchronized parameters**: `background`, `light direction`, `elevation`, `angle set`, `dim level`, `blur level`, `accent`, and `type style`.

### 1.1 MIDNIGHT GLASS
- **Background:** Near-black obsidian navy (`#080B12` – `#0F1422`)
- **Light Direction:** Top-left or top-center cool key + crisp **`1 px` white rim (12%–18%)**
- **Elevation:** `E4 HERO` center + `E3 SUPPORT` flanks + restrained blue-violet glow
- **Angle Set:** Subtle tilt (`rotateX 6°–10°`, `rotateY ±6°–12°`)
- **Dim Level:** Brightness `0.48–0.65`, dark scrim `40%–60%`
- **Blur Level:** `3 px` near ambient, `8–12 px` far ambient, frosted glass chips
- **Accent:** Electric blue-violet (`#3B82F6` / `#6366F1`)
- **Type Style:** Crisp geometric grotesque sans, tight display tracking

### 1.2 CLEAN STUDIO
- **Background:** Off-white studio sweep (`#F4F6F9` – `#FFFFFF`)
- **Light Direction:** Broad soft top-center daylight key (minimal harsh glare)
- **Elevation:** Soft wide tinted shadows (light-stage `0.38×` alpha multiplier)
- **Angle Set:** Minimal tilt (`0°–4°`); architectural calm
- **Dim Level:** Dim toward white (`rgba(255,255,255,0.40–0.58)`)
- **Blur Level:** Very restrained (`0 px` hero, `2–4 px` rare ambient)
- **Accent:** Single calm corporate hue (e.g., `#2563EB` or `#0F172A`)
- **Type Style:** Clean neutral neo-grotesque, generous whitespace

### 1.3 ISO BLUEPRINT
- **Background:** Deep blueprint navy (`#0A1628`) with crisp low-alpha grid floor
- **Light Direction:** Overhead directional key with sharp `1 px` edge hairlines
- **Elevation:** Clean `E2/E3` stepped isometric stacks with thin connector lines
- **Angle Set:** Classic `2:1` isometric plane (`rotateX 55°–60°`, `rotateZ ±45°`)
- **Dim Level:** Brightness `0.55–0.70` on background wireframe grid tiles
- **Blur Level:** `0 px` crisp technical drafting (rare `2 px` far edge fade)
- **Accent:** Blueprint cyan or electric white-blue (`#38BDF8`)
- **Type Style:** Technical mono + crisp sans labels

### 1.4 AURORA
- **Background:** Soft multi-stop atmospheric mesh gradient
- **Light Direction:** Diffused omnidirectional ambient + subtle top rim (`8%–12%`)
- **Elevation:** Floating `E3–E5` airy shadows tinted to mesh hue
- **Angle Set:** Gentle floating drift (`rotateX 4°–8°`, subtle Y-offset cascade)
- **Dim Level:** Soft translucent scrim (`30%–45%`) blending into mesh
- **Blur Level:** Gentle silky blur (`4 px` near, `10–14 px` far, frosted pills)
- **Accent:** Harmonized gradient peak (1 dominant + 1 soft neighbor)
- **Type Style:** Modern rounded or humanistic sans

### 1.5 EDITORIAL
- **Background:** High-contrast gallery white, warm cream, or deep matte ink
- **Light Direction:** Flat studio lighting; ultra-clean crisp edges
- **Elevation:** Flat or single subtle `E1 RESTING` shadow (minimal drama)
- **Angle Set:** Strictly `0°` flat front-facing with **strong intentional crop** (`A12`)
- **Dim Level:** None or subtle `25%–35%` quiet tint on rear magazine layer
- **Blur Level:** `0 px` razor-sharp throughout
- **Accent:** Bold monochrome contrast + 1 sharp ink accent
- **Type Style:** Oversized editorial display serif or heavy grotesque + abundant empty space

### 1.6 CLAY SOFT
- **Background:** Soft muted pastel stage (sage, powder blue, warm sand, lilac tint)
- **Light Direction:** Broad rounded top-left softbox; zero sharp glare
- **Elevation:** Soft pillowy `E2–E3` matte shadows tinted to pastel hue
- **Angle Set:** Playful subtle tilts (`±5°–12°`) paired strictly with **Clay mockups** (Module 21)
- **Dim Level:** Light pastel veil (`30%–45%` toward stage pastel)
- **Blur Level:** Soft `2–4 px` ambient background shapes
- **Accent:** Muted deeper shade of the pastel stage family
- **Type Style:** Friendly rounded sans-serif

### 1.7 NEON ARCADE
- **Background:** Deep charcoal-black (`#06070B`)
- **Light Direction:** Dramatic rim-dominant lighting with colored glow edges
- **Elevation:** `E4/E5` deep shadows paired with restrained colored under-glow
- **Angle Set:** Steep dynamic angles (`rotateX 14°–22°`, `rotateY ±12°–20°`)
- **Dim Level:** Heavy deep dim (`brightness 0.45`, dark scrim `55%–65%`)
- **Blur Level:** `4 px` near, `10–16 px` foreground bokeh / glowing far planes
- **Accent:** High-energy electric duo (capped so text stays high-contrast)
- **Type Style:** Bold geometric or condensed display sans

### 1.8 MONO PRO
- **Background:** Precision grayscale stage (`#0A0A0A` dark or `#F5F5F5` light)
- **Light Direction:** Crisp architectural top-left key; neutral `1 px` rim
- **Elevation:** Exact `E1–E4` neutral grayscale steps along a strict grid
- **Angle Set:** `0°` strict alignment or subtle `2°–4°` disciplined tilt
- **Dim Level:** Desaturated pure grayscale (`saturate(0)`), brightness `0.50–0.68`
- **Blur Level:** Minimal (`0 px` hero, optional `2–4 px` far ambient)
- **Accent:** Strictly **one** precision accent color (all else pure grayscale)
- **Type Style:** Swiss grotesque + tabular numeric mono

---

## 2. Preset Matrix Quick-Lookup

| Preset | Stage Polarity | Angle Set | Blur Profile | Frame Pairing (Mod 21) | Top Archetypes (Mod 22) |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **MIDNIGHT GLASS** | Dark | Subtle tilt | Medium (glass) | Frameless / Minimal | `A01`, `A03`, `A10` |
| **CLEAN STUDIO** | Light | Minimal (`0–4°`) | Low | Frameless / Browser | `A01`, `A02`, `A11`, `A14` |
| **ISO BLUEPRINT** | Dark Navy | `2:1` Isometric | Ultra-low | Frameless tiles | `A07`, `A08`, `A09` |
| **AURORA** | Mid/Soft Mesh | Gentle float | Medium-High | Frameless / Glass | `A04`, `A06`, `A11` |
| **EDITORIAL** | Light/Ink | Flat `0°` | None (`0 px`) | Frameless strong crop | `A01`, `A12` |
| **CLAY SOFT** | Pastel Light | Playful soft tilt | Low-Medium | **Clay Mockup** | `A02`, `A03`, `A05`, `A14` |
| **NEON ARCADE** | Dark | Steep dynamic | Medium-High | Realistic / Frameless | `A04`, `A15` |
| **MONO PRO** | Grayscale | Strict `0–4°` | Minimal | Frameless / Desktop | `A01`, `A09`, `A11` |

---

## 3. Pre-Flight Quality Checklist

- [ ] **Single Preset Committed:** All 8 tokens (`background`, `light`, `elevation`, `angles`, `dim`, `blur`, `accent`, `type`) match one chosen preset.
- [ ] **Zero Preset Mixing:** No Clay pastel shadows mixed with Neon Arcade steep angles.
- [ ] **Consistent Accent Restraint:** Only the chosen preset's accent color drives focus.
- [ ] **Final Finish Pass:** Apply **`1%–3%` subtle grain** last (Module 20) on dark/mesh presets (`MIDNIGHT GLASS`, `AURORA`, `NEON ARCADE`) to prevent gradient banding.
