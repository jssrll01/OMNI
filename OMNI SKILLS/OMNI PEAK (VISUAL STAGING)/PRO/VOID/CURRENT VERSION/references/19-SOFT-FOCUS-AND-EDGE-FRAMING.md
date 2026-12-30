---
name: soft-focus-and-edge-framing
description: Optical depth-of-field simulation for visual staging—Gaussian blur per depth plane, tilt-shift bands, radial focus, progressive backdrop-filter blur, vignettes, and foreground bokeh framing cards.
module: 19
series: OMNI PEAK — Visual Staging
---

# 19. SOFT FOCUS AND EDGE FRAMING

> **Core Doctrine:** A camera lens never renders the entire world razor-sharp at once—and neither does the human eye. Soft focus is how you tell the viewer *exactly* where to look by gently releasing everything else into silky optical calm.

---

## 1. Visual Attention Psychology of Focus & Vignetting

The human retina achieves high-resolution acuity only in the central **2° foveal cone**. Everything outside that spotlight is naturally softer and lower in spatial frequency. By replicating optical depth of field on a flat digital stage:

1. **Instant Foveal Lock:** A sharp hero surrounded by `2–12 px` softened context requires zero cognitive search—the eye drops directly onto the crisp focal plane in under 80 milliseconds.
2. **Edge Framing & Containment:** Subtle vignettes (`10%–35%`) and cropped **foreground bokeh cards** create a natural cinema proscenium that keeps the viewer's gaze from leaking off the edges of the canvas.
3. **Editorial Luxury:** Restraint with blur signals optical photography and high-craft cinema rather than harsh flat vector dumps.

---

## 2. The Seven Soft-Focus & Framing Techniques

| Technique | Optical Effect | Best Visual Staging Use Case |
| :--- | :--- | :--- |
| **1. Gaussian Blur per Depth Plane** | Uniform blur matched strictly to Z-axis distance | Multi-card UI stages, layered SaaS dashboards |
| **2. Tilt-Shift Band** | Sharp horizontal middle band; soft top & bottom | Tall scrolling feeds, editorial landing strips, timelines |
| **3. Radial Focus** | Razor-sharp center; smoothly softened outer ring | Center-hero product launches, circular focal badges |
| **4. Progressive Blur (`backdrop-filter`)** | Gradual masked ramp from `0 px` to `12 px` | Sticky nav bars, bottom fade-outs, glass horizon edges |
| **5. Edge Fade (Gradient Mask)** | Soft alpha fade dissolving outer edges into canvas | Cropped oversized dashboards extending past stage bounds |
| **6. Vignette (`10%–35%`)** | Subtle edge darkening framing the central stage | Dark/cinematic hero compositions, spotlight product shots |
| **7. Foreground Bokeh Card** | Oversized, cropped, blurred card closer than hero | High-drama parallax depth, cinematic framing foreground |

---

## 3. Canonical Blur Scale (1080 px Wide Canvas)

All baseline blur radii below are calibrated for a **`1080 px` wide canonical canvas**:

| Depth Plane | Blur Radius (`1080 px` Canvas) | Visual Purpose |
| :--- | :--- | :--- |
| **Hero Focal Plane** | **`0 px` (NEVER BLUR)** | Absolute sharpness anchor; sacred clarity |
| **Near Ambient (Behind Hero)** | **`2 px` – `4 px`** | Gentle softening; UI structure stays crisp and legible |
| **Far Ambient (Deep Background)** | **`6 px` – `12 px`** | Atmospheric wash; removes distracting micro-text |
| **Foreground Framing / Bokeh Card** | **`8 px` – `20 px`** | Cinematic out-of-focus foreground framing edge |

### 3.1 Scaling Blur With Export Size
Blur radius in pixels is **not** scale-invariant. Always scale proportionally to your export canvas width:

```
Scaled Blur (px) = Base Blur × (Export Width / 1080)
```

| Export Width | Scale Factor | Near Ambient | Far Ambient | Foreground Bokeh |
| :--- | :---: | :---: | :---: | :---: |
| **`540 px` (Small preview)** | `0.50×` | `1 – 2 px` | `3 – 6 px` | `4 – 10 px` |
| **`1080 px` (Canonical base)** | `1.00×` | **`2 – 4 px`** | **`6 – 12 px`** | **`8 – 20 px`** |
| **`1620 px` (High-res web)** | `1.50×` | `3 – 6 px` | `9 – 18 px` | `12 – 30 px` |
| **`2160 px` (2× Retina)** | `2.00×` | `4 – 8 px` | `12 – 24 px` | `16 – 40 px` |

---

## 4. The Four Non-Negotiable Soft-Focus Rules

1. **Never Blur the Hero:** Even `0.5 px` of blur on the hero headline, price, primary button, or product photograph destroys perceived craftsmanship immediately.
2. **Maximum 2 to 3 Distinct Blur Levels:** Do not create 6 subtly different blur tiers (`1px, 2px, 3px, 5px, 7px, 11px`). Lock your entire stage to **at most 2 or 3 clean steps** (e.g., `0 px` Hero, `3 px` Near Ambient, `9 px` Far Ambient).
3. **Eliminate Pale Blur Edge Halos:** Applying Gaussian blur to an element clipped tightly at its box edge samples transparent pixels outside the border, creating a washed-out **pale halo** around the perimeter.
   - **Fix:** Oversize the blurred layer by `2 × blur_radius` on every side and crop cleanly inside an `overflow: hidden` parent frame (or extend edge pixels before blurring).
4. **Honest Edge Framing Only:** Vignettes (`10%–35%`) and foreground bokeh cards must frame the corner negative space—never obstruct reading lines, pricing terms, or interactive CTAs.

---

## 5. Production CSS Recipes

### 5.1 Halo-Free Blurred Ambient Layer
```css
.omni-blur-frame {
  position: relative;
  border-radius: 16px;
  overflow: hidden; /* Crops the pale outer edge halo cleanly */
}

.omni-blur-inner-near {
  /* Oversized by 12px (> 2x 4px blur) so edges never fade pale */
  margin: -12px;
  padding: 12px;
  filter: blur(3px);
}
```

### 5.2 Progressive Blur (Masked `backdrop-filter` Layer)
```css
.omni-progressive-blur {
  position: absolute;
  inset: auto 0 0 0;
  height: 160px;
  backdrop-filter: blur(10px);
  -webkit-backdrop-filter: blur(10px);
  mask-image: linear-gradient(to bottom, transparent 0%, black 75%, black 100%);
  -webkit-mask-image: linear-gradient(to bottom, transparent 0%, black 75%, black 100%);
  pointer-events: none;
}
```

### 5.3 Tilt-Shift Focus Band (Sharp Middle, Soft Top & Bottom)
```css
.omni-tilt-shift-overlay {
  position: absolute;
  inset: 0;
  backdrop-filter: blur(6px);
  -webkit-backdrop-filter: blur(6px);
  mask-image: linear-gradient(
    to bottom,
    black 0%,
    transparent 24%,
    transparent 76%,
    black 100%
  );
  -webkit-mask-image: linear-gradient(
    to bottom,
    black 0%,
    transparent 24%,
    transparent 76%,
    black 100%
  );
  pointer-events: none;
}
```

### 5.4 Edge Fade Gradient Mask
```css
.omni-edge-fade {
  mask-image: radial-gradient(
    ellipse 78% 76% at 50% 50%,
    black 55%,
    transparent 100%
  );
  -webkit-mask-image: radial-gradient(
    ellipse 78% 76% at 50% 50%,
    black 55%,
    transparent 100%
  );
}
```

### 5.5 Cinema Vignette (`10%` – `35%` Strength)
```css
.omni-vignette::after {
  content: "";
  position: absolute;
  inset: 0;
  pointer-events: none;
  /* 24% strength dark edge framing */
  background: radial-gradient(
    ellipse 72% 72% at 50% 50%,
    rgba(0, 0, 0, 0) 48%,
    rgba(6, 9, 16, 0.24) 100%
  );
}
```

### 5.6 Foreground Bokeh Card (`8 px` – `20 px` Blur)
```css
.omni-foreground-bokeh {
  position: absolute;
  bottom: -48px;
  right: -64px;
  width: 260px;
  z-index: 10;
  border-radius: 16px;
  /* Heavy foreground lens blur — cropped gracefully at corner */
  filter: blur(14px) brightness(0.75);
  pointer-events: none;
}
```

---

## 6. Diagnostics & Failure Modes

| Symptom | Root Cause | Professional Fix |
| :--- | :--- | :--- |
| **Washed-out pale border around blurred card** | Blur sampled transparent pixels outside edge | Oversize inner layer by `2 × blur_radius` and crop inside `overflow: hidden`. |
| **Blurry, mushy hero text** | Accidentally applied blur or scale filter to hero parent | Keep hero at `0 px` blur outside any filtered container. |
| **Heavy, muddy tunnel vision** | Vignette strength pushed past `35%` | Pull vignette alpha down into **`10% – 35%`** (sweet spot: `18% – 28%`). |
| **Chaotic depth hierarchy** | Used 5+ different blur values on one canvas | Simplify to max **2–3 distinct blur levels**. |
| **2× export looks strangely sharper than preview** | Forgot to scale blur radius for export size | Multiply base `1080 px` blur by `(exportWidth / 1080)`. |

---

## 7. Pre-Flight Quality Checklist

- [ ] **Hero Clarity:** Hero element is strictly **`0 px` blur** (razor sharp).
- [ ] **Blur Tier Cap:** Stage uses **maximum 2 to 3 distinct blur levels**.
- [ ] **1080 px Calibration:** Near ambient `2–4 px`, Far ambient `6–12 px`, Foreground bokeh `8–20 px`.
- [ ] **Export Scaling:** Blur values scaled proportionally if export width ≠ `1080 px`.
- [ ] **Zero Pale Halos:** Blurred layers are oversized and cleanly cropped inside masks/containers.
- [ ] **Vignette Restraint:** Edge vignette sits strictly between **`10%` and `35%`** strength.
- [ ] **Foreground Bokeh Safety:** Cropped foreground bokeh cards sit strictly in low-value corners—never over headlines, prices, CTAs, or faces.
