---
name: stage-token-system
description: Canonical design-token architecture for OMNI PEAK visual staging—defining canvas, camera, pose, scale, depth, radius, elevation shadows, dimming, blur, color, typography, and export tokens before building so changing one token restyles the entire scene.
module: 24
series: OMNI PEAK — Visual Staging
---

# 24. STAGE TOKEN SYSTEM

> **Core Doctrine:** Professional visual staging never hard-codes magic numbers inside individual cards. Define every geometric, optical, atmospheric, and export decision as a **single centralized Stage Token System** before writing a single line of layout code. Changing one token must restyle the entire scene predictably, cleanly, and honestly.

---

## 1. Visual Attention Psychology of Tokenized Staging

When every card, shadow, blur, and tint pulls from one unified token graph:

1. **Instant Perceptual Coherence:** The human visual cortex detects micro-inconsistencies (a card with `24 px` radius beside a `20 px` card, or one mismatched shadow hue) within milliseconds—even when viewers cannot articulate *why* a scene feels amateur.
2. **Reversible Art Direction:** You can flip a dark `MIDNIGHT GLASS` showcase into a bright `CLEAN STUDIO` showcase in 3 seconds simply by swapping the token sheet—without disturbing geometry or sacred-zone clearances.
3. **Predictable Hierarchy Calibration:** Locking `scale.hero > scale.support > scale.ambient` and `dim.support < dim.ambient` as explicit ratios guarantees honest eye guidance every time.

---

## 2. The Complete Canonical Token Contract

Define **all 11 token groups** before building any stage:

### 2.1 Canvas Tokens
- **`canvas.width`** — Base stage width in px (canonical: `1080`, `1200`, `1440`, or `1920`).
- **`canvas.height`** — Base stage height in px (`1080`, `1350`, `1600`, or `1080` widescreen).
- **`canvas.margin`** — Outer safe breathing margin (typically `5%–10%` of width; protects against crop).

### 2.2 Camera Tokens
- **`camera.perspective`** — CSS `perspective` distance (`1200px`–`2400px`; canonical sweet spot: `1800px`).
- **`camera.origin`** — `perspective-origin` (`50% 50%` center, or shifted slightly above horizon e.g. `50% 42%`).

### 2.3 Pose Tokens (3D Orientation)
- **`pose.hero`** — Rotation + translation anchor for the focal hero (e.g., `rotateX(8deg) rotateY(-16deg)`).
- **`pose.support`** — Paired pose for secondary cards (usually shares scene axis or subtle `±4°` fan).
- **`pose.ambient`** — Calmer or deeper offset pose for rear contextual screens.

### 2.4 Scale Tokens
- **`scale.hero`** — Always `1.00` (focal anchor).
- **`scale.support`** — Typical `0.80` – `0.88` (canonical: `0.84`).
- **`scale.ambient`** — Typical `0.65` – `0.76` (canonical: `0.70`).

### 2.5 Depth Token
- **`depth.step`** — Spacing unit along the Z-axis between planes (`60px` – `160px` on a `1200px` stage; e.g. `120px` or `140px`).

### 2.6 Radius Token
- **`radius.card`** — Outer frame/card corner radius matching the real device or app (e.g., `28px` mobile card, `16px` web card). All nested inner radii compute automatically via **`inner = radius.card − padding`** (Module 20).

### 2.7 Elevation Shadow Tokens (`E1` – `E5`)
- **`shadow.e1`** — Grounded resting hairline shadow.
- **`shadow.e2`** — Subtle interactive lift.
- **`shadow.e3`** — Support card separation.
- **`shadow.e4`** — Hero spotlight elevation (e.g., `0 40px 80px rgb(0 0 0 / 0.35)`).
- **`shadow.e5`** — Floating dramatic foreground element.

### 2.8 Dimming Tokens (Module 18)
- **`dim.support`** — Brightness / scrim level for near-ambient support screens (canonical: `0.84` brightness or light `20%–35%` scrim).
- **`dim.ambient`** — Brightness / scrim level for far-ambient background screens (canonical: `0.55` brightness or `45%–65%` scrim).

### 2.9 Blur Tokens (Module 19 — `1080 px` Baseline)
- **`blur.near`** — Near ambient blur (`2px` – `4px`).
- **`blur.far`** — Far ambient blur (`6px` – `12px`).
- **`blur.foreground`** — Foreground bokeh framing card (`8px` – `20px`).

### 2.10 Color Tokens
- **`color.bg`** — Stage backdrop base color.
- **`color.glow`** — Soft radial key/atmosphere glow pool behind hero.
- **`color.accent`** — Single dominant brand accent hue (used with restraint).
- **`color.text`** — Primary high-contrast headline text color.

### 2.11 Typography Tokens
- **`type.headline`** — Display headline font family, weight, size, line-height, and tight tracking.
- **`type.subhead`** — Supporting subhead style with comfortable legibility and reduced visual weight.

### 2.12 Export Tokens
- **`export.format`** — `png` for crisp UI staging (avoid repeated JPEG saves); `webp` only for final web delivery.
- **`export.scale`** — Device pixel ratio (`2` or `3` for Retina/print-grade sharpness).
- **`export.quality`** — `100` for lossless PNG; `90–95` for final compressed delivery.

---

## 3. Production CSS Custom Property Sheet

```css
:root {
  /* Canvas */
  --canvas-width: 1200px;
  --canvas-height: 900px;
  --canvas-margin: 72px;

  /* Camera */
  --camera-perspective: 1800px;
  --camera-origin: 50% 46%;

  /* Pose */
  --pose-hero: rotateX(8deg) rotateY(-16deg);
  --pose-support: translateZ(0px) scale(var(--scale-support));
  --pose-ambient: translateZ(-160px) scale(var(--scale-ambient));

  /* Scale */
  --scale-hero: 1;
  --scale-support: 0.84;
  --scale-ambient: 0.70;

  /* Depth & Radius */
  --depth-step: 120px;
  --radius-card: 28px;

  /* Elevation Shadows (E1 - E5) */
  --shadow-e1: 0 2px 6px rgb(0 0 0 / 0.14);
  --shadow-e2: 0 8px 18px rgb(0 0 0 / 0.20);
  --shadow-e3: 0 18px 36px rgb(0 0 0 / 0.28);
  --shadow-e4: 0 40px 80px rgb(0 0 0 / 0.35);
  --shadow-e5: 0 56px 110px rgb(0 0 0 / 0.44);

  /* Dim & Blur */
  --dim-support: 0.84;
  --dim-ambient: 0.55;
  --blur-near: 3px;
  --blur-far: 6px;
  --blur-foreground: 14px;

  /* Color */
  --color-bg: #080b12;
  --color-glow: rgb(37 99 235 / 0.24);
  --color-accent: #2563eb;
  --color-text: #f8fafc;

  /* Typography */
  --type-headline: 700 56px/1.06 "Inter", system-ui, sans-serif;
  --type-subhead: 400 20px/1.45 "Inter", system-ui, sans-serif;

  /* Export */
  --export-format: png;
  --export-scale: 2;
  --export-quality: 100;
}
```

---

## 4. JSON / Design-Token Interchange Format

```json
{
  "canvas": { "width": 1200, "height": 900, "margin": 72 },
  "camera": { "perspective": "1800px", "origin": "50% 46%" },
  "pose": {
    "hero": { "rotateX": 8, "rotateY": -16, "translateZ": 120 },
    "support": { "rotateX": 8, "rotateY": -16, "translateZ": 0 },
    "ambient": { "rotateX": 8, "rotateY": -16, "translateZ": -160 }
  },
  "scale": { "hero": 1.0, "support": 0.84, "ambient": 0.70 },
  "depth": { "step": 120 },
  "radius": { "card": 28 },
  "shadow": {
    "e1": "0 2px 6px rgb(0 0 0 / 0.14)",
    "e2": "0 8px 18px rgb(0 0 0 / 0.20)",
    "e3": "0 18px 36px rgb(0 0 0 / 0.28)",
    "e4": "0 40px 80px rgb(0 0 0 / 0.35)",
    "e5": "0 56px 110px rgb(0 0 0 / 0.44)"
  },
  "dim": { "support": 0.84, "ambient": 0.55 },
  "blur": { "near": 3, "far": 6, "foreground": 14 },
  "color": { "bg": "#080B12", "glow": "rgb(37 99 235 / 0.24)", "accent": "#2563EB", "text": "#F8FAFC" },
  "type": { "headline": "700 56px/1.06 Inter", "subhead": "400 20px/1.45 Inter" },
  "export": { "format": "png", "scale": 2, "quality": 100 }
}
```

---

## 5. Pre-Flight Quality Checklist

- [ ] **All 11 Token Groups Defined:** Canvas, camera, pose, scale, depth, radius, shadows (`E1–E5`), dim, blur, color, type, and export declared before coding.
- [ ] **Zero Hard-Coded Magic Numbers:** Individual leaf cards reference `var(--...)` tokens exclusively.
- [ ] **Single-Token Restyle Test:** Swapping `color.bg`, `color.accent`, and `dim.*` restyles the entire scene cleanly without layout breakage.
- [ ] **Proportional Hierarchy:** `scale.hero > scale.support > scale.ambient` and `dim.support > dim.ambient`.
