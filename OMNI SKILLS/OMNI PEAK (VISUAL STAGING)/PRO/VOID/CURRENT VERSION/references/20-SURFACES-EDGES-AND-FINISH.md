---
name: surfaces-edges-and-finish
description: Tactile material craft for visual staging—device-matched corner radii, nested radius formula, 3D edge thickness, low-alpha 1 px borders, glass panels, floor reflections, and final 1–3% analog grain.
module: 20
series: OMNI PEAK — Visual Staging
---

# 20. SURFACES, EDGES, AND FINISH

> **Core Doctrine:** Amateurs stop when the layout is positioned. Professionals finish the last 5%—the **nested corner radii**, the **micro-bevel thickness**, the **1 px hairline edge**, the **quiet fading reflection**, and the **1–3% tactile grain** that turns cold digital vectors into believable physical objects.

---

## 1. Visual Attention Psychology of Surface Craft

Even before a viewer consciously inspects your UI components, their peripheral vision judges **trustworthiness and quality** from micro-details:

1. **Nested Radius Harmony:** When an inner button or image shares the exact same `border-radius` as its padded outer card, the corners bulge optically and feel cheap. Correct nested radii (`inner = outer − padding`) create effortless mathematical calm.
2. **Physical Thickness:** Flat 0-pixel cards read as temporary placeholders. Adding `2 to 10` offset edge layers or one crisp side face gives hardware mockups and hero slabs unmistakable physical weight.
3. **Subtle Grain Breaks Digital Sterility:** Large smooth dark gradients inevitably suffer from ugly 8-bit color banding. Applying **`1%` to `3%` fine grain** *last* dithers gradients smoothly and imparts subtle editorial warmth.

---

## 2. The Seven Surface & Finish Standards

| Element | Canonical Specification | Visual Role |
| :--- | :--- | :--- |
| **Corner Radius** | Match real device or app system | Preserves authenticity and brand recognition |
| **Nested Radius** | **`inner = outer − padding`** | Eliminates bulging misaligned corner curves |
| **3D Edge Thickness** | **2 to 10 offset layers**, or 1 side face | Gives flat mockups realistic physical slab depth |
| **Borders** | **`1 px` at low alpha** (`6%–14%`) | Defines razor-crisp edges without heavy outlines |
| **Glass Panels** | Translucent fill + bg blur + thin light border | Communicates sleek frosted optical layering |
| **Reflections** | Flipped copy, **`8%–20%` opacity**, fast fade | Grounds objects delicately onto studio floors |
| **Grain / Noise** | **`1%` to `3%` strength**, applied **last** | Eliminates gradient banding; adds tactile finish |

---

## 3. Nested Corner Radius Math

Always calculate nested radii accurately whenever an inner card, thumbnail, or button sits inside a padded container:

```
Inner Radius = Outer Radius − Padding
```

| Outer Card Radius | Internal Padding | Correct Inner Radius | Common Mistake (Avoid) |
| :---: | :---: | :---: | :--- |
| **`24 px`** | `8 px` | **`16 px`** | `24 px` (corners bulge unevenly) |
| **`20 px`** | `8 px` | **`12 px`** | `20 px` (looks thick at diagonal) |
| **`16 px`** | `6 px` | **`10 px`** | `16 px` (pinched gap at corner) |
| **`12 px`** | `4 px` | **`8 px`** | `12 px` (clashes visually) |
| **`16 px`** | `16 px+` | **`4 px` or `0 px`** (floor at `0`) | Negative radius |

*Note:* If `outer - padding <= 0`, use a crisp `2 px–4 px` subtle radius or `0 px` sharp edge.

---

## 4. 3D Edge Thickness (`2 to 10` Offset Layers)

When staging an angled card, slab, or device frame without a full 3D engine, simulate believable edge thickness cleanly:

### 4.1 Stacked Offset Edge Method (`box-shadow` Extrusion)
```css
.omni-thick-slab {
  position: relative;
  border-radius: 16px;
  background: #141926;
  border: 1px solid rgba(255, 255, 255, 0.10);
  /* 6 tight stacked offset edge layers creating clean machined thickness */
  box-shadow:
    1px 1px 0 #0d111a,
    2px 2px 0 #0b0f17,
    3px 3px 0 #090d14,
    4px 4px 0 #070a10,
    5px 5px 0 #06080d,
    6px 6px 0 #04060a,
    /* Followed by ambient elevation shadow (Module 17) */
    0 24px 48px rgba(4, 7, 15, 0.35);
}
```

### 4.2 Single Side-Face Method (Tilted Cards)
For high-angle isometric or perspective stages, attach one clean `::before` side bevel matching the card's darkened edge hue (`6–10 px` thick) rather than 10 separate shadows for ultra-crisp GPU rendering.

---

## 5. Production CSS Surface Recipes

### 5.1 Low-Alpha `1 px` Borders
- **Dark Stage:** `border: 1px solid rgba(255, 255, 255, 0.08)` (range: `0.06` to `0.14`).
- **Light Stage:** `border: 1px solid rgba(15, 23, 42, 0.08)` (range: `0.05` to `0.12`).

### 5.2 Optical Glass Panel (Restrained Frost)
```css
.omni-glass-panel {
  background: rgba(255, 255, 255, 0.06);
  backdrop-filter: blur(12px);
  -webkit-backdrop-filter: blur(12px);
  border: 1px solid rgba(255, 255, 255, 0.12);
  border-radius: 16px;
}
```

### 5.3 Fast-Fading Studio Floor Reflection (`8%` – `20%`)
```css
.omni-reflection-wrap {
  position: relative;
}

.omni-floor-reflection {
  transform: scaleY(-1);
  opacity: 0.14; /* Strict range: 0.08 to 0.20 */
  mask-image: linear-gradient(
    to bottom,
    rgba(0, 0, 0, 1) 0%,
    rgba(0, 0, 0, 0) 32% /* Fades fast — never dominates */
  );
  -webkit-mask-image: linear-gradient(
    to bottom,
    rgba(0, 0, 0, 1) 0%,
    rgba(0, 0, 0, 0) 32%
  );
  pointer-events: none;
}
```

### 5.4 Final Tactile Grain Overlay (`1%` – `3%`, Applied Last)
```css
.omni-stage-grain::after {
  content: "";
  position: fixed;
  inset: 0;
  z-index: 9999;
  pointer-events: none;
  opacity: 0.02; /* Strict range: 0.01 to 0.03 */
  background-image: url("data:image/svg+xml,%3Csvg viewBox='0 0 200 200' xmlns='http://www.w3.org/2000/svg'%3E%3Cfilter id='n'%3E%3CfeTurbulence type='fractalNoise' baseFrequency='0.85' numOctaves='3' stitchTiles='stitch'/%3E%3C/filter%3E%3Crect width='100%25' height='100%25' filter='url(%23n)'/%3E%3C/svg%3E");
}
```

---

## 6. Surface Finish Diagnostics & Failure Modes

| Symptom | Root Cause | Professional Fix |
| :--- | :--- | :--- |
| **Bulging inner corners** | Inner element shares outer card radius | Recalculate strictly: `inner = outer − padding`. |
| **Sticker-thin tilted hardware** | Zero extrusion thickness on angled slab | Add `2–10` offset edge layers or one crisp side bevel. |
| **Heavy wireframe look** | Border alpha pushed past `20%–30%` | Drop to `1 px` at low alpha (`6%–14%`). |
| **Distracting mirror under product** | Reflection opacity > `25%` or fades too slowly | Lower reflection to `8%–20%` and fade to `0%` within ~30% height. |
| **Visible gradient banding stripes** | Zero grain on large smooth dark canvas | Add **`1%–3%` fine grain** strictly as the very last top layer. |
| **Noisy "dirty screen" texture** | Grain pushed to `8%–12%` or applied beneath blur | Lower grain opacity into `1%–3%` and move to top of stack. |

---

## 7. Pre-Flight Quality Checklist

- [ ] **Device Radius Match:** Outer corner radius matches the real device or app design system.
- [ ] **Nested Radius Math:** Every nested corner obeys **`inner = outer − padding`**.
- [ ] **Tactile Thickness:** Tilted or slab-style hero assets show **`2 to 10` offset edge layers** (or one side face).
- [ ] **Crisp Low-Alpha Borders:** Borders remain strictly **`1 px` at low alpha**.
- [ ] **Restrained Glass Panels:** Translucent fill + backdrop blur + thin light border.
- [ ] **Fast-Fade Reflections:** Flipped reflection sits at **`8%–20%` opacity** and dissolves swiftly.
- [ ] **Final Grain Pass:** Subtle **`1%–3%` grain** applied strictly as the **final layer** over the entire stage.
