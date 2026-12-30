---
name: render-method-svg-2d-matrix
description: Exact SVG and 2D affine matrix visual staging pipeline—parallel projection limits, SSR isometric face transforms (TOP, LEFT, RIGHT), SVG filter primitives (feGaussianBlur, feDropShadow, clipPath, gradients), and expanded filter-region rules to prevent shadow clipping.
module: 27
series: OMNI PEAK — Visual Staging
---

# 27. RENDER METHOD: SVG AND 2D MATRIX (RASTERIZE TO IMAGE)

> **Core Doctrine:** SVG gives you infinite vector sharpness, deterministic math, and tiny self-contained files—but **2D affine matrices only perform parallel projection, never true perspective**. Use SVG for crisp isometric diagrams (`ISO BLUEPRINT`), exploded stacks (`A09`), and geometric card walls (`A07`/`A08`) where parallel edges are an intentional aesthetic strength.

---

## 1. Visual Attention Psychology of Parallel (Isometric) Projection

Human perception treats parallel lines differently from converging perspective lines:

1. **Architectural Objectivity:** Because isometric edges never shrink into a vanishing point, every tile in an `A07 ISO WALL` holds equal visual weight until you deliberately lift one card (`A08 ISO LIFT`) with glow and elevation.
2. **Blueprint Honesty:** Technical buyers immediately read clean `2:1` / `30°` isometric geometry as engineered precision rather than marketing hype.
3. **Zero Distortion:** Micro-charts, icons, and grid lines stay mathematically consistent across every corner of the frame.

---

## 2. The SSR Method (Scale, Shear, Rotate) for Isometric Faces

Build accurate isometric cubes, slabs, and tiled floors in any vector tool (Illustrator, Figma, Inkscape, or raw SVG) using the canonical **SSR sequence**:

| Isometric Face | Vertical Scale (`scaleY`) | Shear (`skewX` / `skewY`) | Rotate | Visual Orientation |
| :--- | :---: | :---: | :---: | :--- |
| **TOP** | **`86.6%`** (`0.866`) | **`+30°`** | **`-30°`** | Horizontal ground / roof plane |
| **LEFT** | **`86.6%`** (`0.866`) | **`-30°`** | **`-30°`** | Left vertical wall face |
| **RIGHT** | **`86.6%`** (`0.866`) | **`+30°`** | **`+30°`** | Right vertical wall face |

### Crucial Tool Convention Warning
- **Always verify the shear sign (`+30` vs `-30`) in your specific vector tool.** Different apps (SVG `skewX` vs Illustrator Shear vs Inkscape transform matrix) invert Y-axis direction and clockwise/counter-clockwise rotation signs.
- Always apply transforms in exact **S → S → R** order (`scale` first, then `shear`, then `rotate`).

---

## 3. Canonical SVG Filter & Effect Primitives

| SVG Primitive | Staging Role | Key Rule |
| :--- | :--- | :--- |
| **`<feGaussianBlur>`** | Soft focus for ambient planes & blurred shadow alpha | Match `stdDeviation` to Module 19 scale |
| **`<feDropShadow>`** | Crisp single-step elevation separation | Use hue-tinted `flood-color` (Module 17) |
| **`<clipPath>`** | Clean rounded-corner screen masking | Keep `rx`/`ry` matched to device radius |
| **`<linearGradient>`** | Directional key light, rim stroke, diagonal glare | Lock to one light vector (Module 16) |
| **`<radialGradient>`** | Soft hero spotlight pool & subtle floor glow | Keep stops smooth to avoid banding |

### Critical Rule: Expand Filter Regions So Shadows Never Clip
By default, SVG clips every `<filter>` bounding box at `x="-10%" y="-10%" width="120%" height="120%"`—which ruthlessly slices off wide `E4 HERO` drop shadows and `12 px` ambient blurs.

**Always expand your filter region explicitly:**
```xml
<filter id="omni-hero-shadow" x="-50%" y="-50%" width="200%" height="200%">
  <feDropShadow dx="12" dy="28" stdDeviation="24" flood-color="#050814" flood-opacity="0.38" />
</filter>
```

---

## 4. Complete Self-Contained SVG Isometric Card Example

```xml
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1200 800" width="1200" height="800">
  <defs>
    <!-- Expanded filter region prevents clipped shadows -->
    <filter id="shadow-e4" x="-50%" y="-50%" width="200%" height="200%">
      <feDropShadow dx="0" dy="32" stdDeviation="28" flood-color="#040712" flood-opacity="0.45" />
    </filter>
    <filter id="blur-far" x="-40%" y="-40%" width="180%" height="180%">
      <feGaussianBlur stdDeviation="6" />
    </filter>
    <clipPath id="screen-round">
      <rect x="0" y="0" width="320" height="220" rx="20" ry="20" />
    </clipPath>
    <radialGradient id="hero-glow" cx="50%" cy="45%" r="48%">
      <stop offset="0%" stop-color="#2563EB" stop-opacity="0.28" />
      <stop offset="100%" stop-color="#080B12" stop-opacity="0" />
    </radialGradient>
  </defs>

  <!-- Background & glow -->
  <rect width="1200" height="800" fill="#080B12" />
  <rect width="1200" height="800" fill="url(#hero-glow)" />

  <!-- Top Isometric Face via SSR (Scale 86.6%, Shear 30, Rotate -30) -->
  <g transform="translate(600, 320) rotate(-30) skewX(30) scale(1, 0.866)" filter="url(#shadow-e4)">
    <g clip-path="url(#screen-round)">
      <rect width="320" height="220" fill="#121826" />
      <rect x="20" y="20" width="280" height="44" rx="10" fill="#1E293B" />
      <rect x="20" y="80" width="132" height="120" rx="10" fill="#2563EB" fill-opacity="0.85" />
      <rect x="168" y="80" width="132" height="120" rx="10" fill="#1E293B" />
    </g>
    <rect width="320" height="220" rx="20" ry="20" fill="none" stroke="rgba(255,255,255,0.16)" stroke-width="1.5" />
  </g>
</svg>
```

---

## 5. Pre-Flight Quality Checklist

- [ ] **Projection Fit:** Using SVG 2D matrices only for parallel/isometric staging (never faking deep converging perspective).
- [ ] **SSR Order Verified:** `scaleY(0.866)` → `skew(±30°)` → `rotate(±30°)` with shear sign verified in target tool.
- [ ] **Expanded Filter Regions:** Every `<filter>` defines generous bounds (e.g., `x="-50%" y="-50%" width="200%" height="200%"`) so shadows never clip.
- [ ] **Clean Rounding:** Every screen uses `<clipPath>` with device-matched `rx`/`ry`.
