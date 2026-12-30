---
name: drop-shadow-separation
description: Multi-layer drop-shadow separation physics, canonical E1–E5 elevation scale (1200 px stage), hue-tinted shadows, box-shadow vs. filter drop-shadow, and 3D floor shadow planes.
module: 17
series: OMNI PEAK — Visual Staging
---

# 17. DROP-SHADOW SEPARATION

> **Core Doctrine:** A single CSS shadow looks like mud pressed under cardboard. A believable shadow is a **2- or 3-layer optical stack**: a tight contact seam that anchors reality, a mid shadow that declares elevation, and a soft ambient halo that breathes atmosphere into the stage.

---

## 1. Visual Attention Psychology of Elevation

Elevation is how the visual system measures **urgency, interactivity, and spatial priority**. Shadows do three critical psychological tasks:

1. **Grounds Floating Objects:** Without a crisp contact shadow, cards and devices feel disconnected—floating aimlessly in an undefined void.
2. **Communicates Interactive Hierarchy:** A subtle `E1 RESTING` card invites passive scanning. An elevated `E4 HERO` or `E5 FLOATING` modal immediately tells the brain: *Focus here right now; this sits closer to you.*
3. **Prevents Edge-Collision Fatigue:** When two cards overlap (Module 15), a well-crafted multi-layer shadow cleanly separates the foreground surface from the rear surface—even when both cards share the exact same background color.

---

## 2. The Three-Layer Shadow Anatomy

In real-world physics, every elevated object casts **three distinct shadow components** simultaneously:

| Shadow Layer | Physical Cause | Visual Characteristics | Staging Role |
| :--- | :--- | :--- | :--- |
| **1. Contact Shadow** | Tight occlusion right where the object nears or touches the surface | Small offset, tight blur, higher alpha (`0.20–0.24`) | Prevents floating sticker look; pins geometry |
| **2. Mid Shadow** | Direct key light blocked by the object's core body | Moderate Y-offset, medium blur (`8–80 px`) | Declares exact height off the canvas |
| **3. Ambient Shadow** | Broad, scattered room light diffusing softly far behind | Large offset, huge blur (`48–160 px`), softer alpha | Wraps the hero in believable atmospheric depth |

*Rule of thumb:* Resting and subtle support elements (`E1`–`E3`) need **2 layers** (contact + mid/ambient). Hero and floating focal objects (`E4`) earn **3 full layers** to command dramatic stage presence.

---

## 3. Canonical Elevation Scale (1200 px Stage)

All shadow metrics below use the format **`x y blur, color alpha`**, calibrated for a **1200 px reference stage**:

### E1 RESTING — Quiet Base Layer
- **Layer 1 (Contact):** `0 1px 2px` · `alpha: 0.20`
- **Layer 2 (Ambient):** `0 2px 8px` · `alpha: 0.10`
- *Use for:* Standard grid tiles, resting input bars, subtle bento modules sitting directly on the canvas floor.

### E2 LIFTED — Gentle Interactive Elevation
- **Layer 1 (Contact):** `0 4px 8px` · `alpha: 0.20`
- **Layer 2 (Mid/Ambient):** `0 12px 24px` · `alpha: 0.16`
- *Use for:* Hovered cards, active dropdowns, raised badges, subtle secondary callouts.

### E3 SUPPORT — Secondary Staged Screens
- **Layer 1 (Contact):** `0 8px 16px` · `alpha: 0.22`
- **Layer 2 (Mid/Ambient):** `0 24px 48px` · `alpha: 0.20`
- *Use for:* Flanking support cards behind a hero, secondary dashboards, overlapping testimonial cards.

### E4 HERO — Flagship Focal Subject (3-Layer Stack)
- **Layer 1 (Contact):** `0 12px 24px` · `alpha: 0.24`
- **Layer 2 (Mid):** `0 40px 80px` · `alpha: 0.30`
- **Layer 3 (Ambient):** `0 80px 160px` · `alpha: 0.20`
- *Use for:* Primary product hero, flagship app screen, center showcase in an Inward Convergence stage.

### E5 FLOATING — Dramatic High-Altitude Overlay
- **Layer 1 (Contact/Mid):** `0 24px 40px` · `alpha: 0.20`
- **Layer 2 (Deep Ambient):** `0 90px 140px` · `alpha: 0.34`
- *Use for:* Floating tooltips, dramatic tilted device mockups hovering well above the stage floor, high-impact modals.

### Quick Reference Table

| Tier | Name | Contact / L1 | Mid / L2 | Ambient / L3 | Typical `translateZ` Pair |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **E1** | RESTING | `0 1 2 a.20` | `0 2 8 a.10` | — | `0 px` |
| **E2** | LIFTED | `0 4 8 a.20` | `0 12 24 a.16` | — | `60 px` |
| **E3** | SUPPORT | `0 8 16 a.22` | `0 24 48 a.20` | — | `100 – 160 px` |
| **E4** | HERO | `0 12 24 a.24` | `0 40 80 a.30` | `0 80 160 a.20` | `200 – 280 px` |
| **E5** | FLOATING | `0 24 40 a.20` | `0 90 140 a.34` | — | `320 – 420 px` |

---

## 4. The Seven Golden Rules of Shadow Separation

1. **Elevation Scales Softness:** Higher elevation always means **larger offset**, **larger blur radius**, and a **softer, more diffused edge**. Never pair a high `translateZ` card with a tight 2 px blur.
2. **Hue-Tint Every Shadow:** **Never** use flat dead gray (`rgba(0, 0, 0, alpha)` or `#000000`). Always tint shadows with the **background hue** darkened significantly:
   - On a navy/slate stage (`#0b0e17`): use `rgba(4, 7, 15, alpha)`.
   - On a cool silver-white stage (`#f1f5f9`): use `rgba(15, 23, 42, alpha)` (scaled down in alpha for light surfaces).
   - On a warm cream stage (`#faf8f5`): use `rgba(48, 36, 24, alpha)`.
3. **Dark Stages Need Rim Light + Glow:** Pure black shadows vanish on obsidian backdrops. Always pair dark-stage drop shadows with a **1 px inner rim highlight (white 8–18%)** and subtle ambient glow (Module 16).
4. **One Shadow Direction:** All shadows across the entire composition must fall in the **exact same direction**—down and away from the single key light. Never let one card cast a shadow left while its neighbor casts right.
5. **`box-shadow` Follows Box & Radius:** Standard CSS `box-shadow` hugs the rectangular element border and its `border-radius`. Ideal for UI cards, modals, buttons, and panels.
6. **`filter: drop-shadow()` Follows Alpha Shape:** For **transparent PNG device mockups, cut-out hardware, floating icons, or custom SVG silhouettes**, use `filter: drop-shadow(...)` so the shadow contours tightly around the actual visible alpha pixels instead of an invisible rectangular bounding box.
7. **3D Floor Shadow Planes:** When an element stands tilted on a **3D floor plane** (`rotateX`), CSS `box-shadow` tilts rigidly with the card and looks pasted onto the glass. Use a **separate blurred shadow plane** (`div` with radial gradient + `filter: blur(...)`) lying flat on the floor beneath the object.

---

## 5. Production CSS Elevation Tokens

Copy and drop these reusable CSS custom properties directly into any OMNI PEAK design system:

```css
:root {
  /* Base shadow tint — swap RGB to match your stage background hue */
  --shadow-rgb: 4, 7, 15;

  /* E1 RESTING */
  --omni-e1:
    0 1px 2px rgba(var(--shadow-rgb), 0.20),
    0 2px 8px rgba(var(--shadow-rgb), 0.10);

  /* E2 LIFTED */
  --omni-e2:
    0 4px 8px rgba(var(--shadow-rgb), 0.20),
    0 12px 24px rgba(var(--shadow-rgb), 0.16);

  /* E3 SUPPORT */
  --omni-e3:
    0 8px 16px rgba(var(--shadow-rgb), 0.22),
    0 24px 48px rgba(var(--shadow-rgb), 0.20);

  /* E4 HERO (3-layer stack) */
  --omni-e4:
    0 12px 24px rgba(var(--shadow-rgb), 0.24),
    0 40px 80px rgba(var(--shadow-rgb), 0.30),
    0 80px 160px rgba(var(--shadow-rgb), 0.20);

  /* E5 FLOATING */
  --omni-e5:
    0 24px 40px rgba(var(--shadow-rgb), 0.20),
    0 90px 140px rgba(var(--shadow-rgb), 0.34);
}
```

### Light Stage Calibration Tip
On bright white or silver stages (`#F8FAFC` / `#FFFFFF`), the human eye perceives dark shadows roughly **2.5× more intensely** than on dark stages. Keep the exact same **x / y / blur ratios**, and multiply alphas by `0.35–0.45` (or use cool slate tint `--shadow-rgb: 15, 23, 42`):

```css
:root[data-theme="light"] {
  --shadow-rgb: 15, 23, 42;
  --omni-e4:
    0 12px 24px rgba(var(--shadow-rgb), 0.08),
    0 40px 80px rgba(var(--shadow-rgb), 0.11),
    0 80px 160px rgba(var(--shadow-rgb), 0.07);
}
```

---

## 6. `box-shadow` vs. `filter: drop-shadow()` vs. 3D Floor Plane

Choosing the right rendering mechanism makes the difference between crisp engineering and visual artifacts:

### 6.1 Transparent PNG Device Mockups (`filter: drop-shadow`)
```css
.omni-device-png {
  width: 340px;
  /* Follows the curved alpha silhouette of the phone frame */
  filter:
    drop-shadow(0 12px 24px rgba(4, 7, 15, 0.24))
    drop-shadow(0 40px 80px rgba(4, 7, 15, 0.30));
}
```
*Performance note:* Avoid animating `filter: drop-shadow()` blur values every frame at 60 fps—animate `transform` and `opacity` instead.

### 6.2 Dedicated 3D Floor Shadow Plane
When staging a standing tablet, card, or product box on a perspective floor:

```html
<div class="omni-3d-wrap">
  <div class="omni-floor-shadow"></div>
  <div class="omni-standing-card">...</div>
</div>
```

```css
.omni-3d-wrap {
  position: relative;
  perspective: 1200px;
}

.omni-standing-card {
  position: relative;
  z-index: 2;
  transform: rotateX(12deg) translateY(-12px);
}

.omni-floor-shadow {
  position: absolute;
  left: 8%;
  right: 8%;
  bottom: -28px;
  height: 54px;
  z-index: 1;
  border-radius: 50%;
  background: radial-gradient(
    ellipse at center,
    rgba(4, 7, 15, 0.48) 0%,
    rgba(4, 7, 15, 0.18) 45%,
    transparent 75%
  );
  filter: blur(18px);
  transform: rotateX(78deg);
  pointer-events: none;
}
```

---

## 7. Image Editing & Compositing Shadow Workflow

When placing shadows manually in Figma, Photoshop, or After Effects:

1. **Duplicate the Silhouette:** Place a filled shape matching the subject's background hue (darkened 80%) on the layer directly beneath the subject.
2. **Build Contact First:** Small vertical offset (`1–12 px`), crisp blur (`2–24 px`). This anchors the object immediately.
3. **Build Mid/Ambient Second:** Larger vertical offset (`12–90 px`), generous blur (`24–160 px`), softer edge.
4. **Never Clip Shadows Inside `overflow: hidden`:** Always leave generous outer padding around any staged container so the `160 px` ambient halo of an `E4 HERO` never gets sliced into a hard rectangular edge!
5. **Apply Gentle Spread (Optional):** Negative spread (`-6px` to `-16px`) on the mid/ambient layer keeps the shadow narrower than the card width, creating a realistic **overhead key light** wrap.

---

## 8. Shadow Separation Diagnostics & Failure Modes

| Symptom | Root Cause | Professional Fix |
| :--- | :--- | :--- |
| **Hard rectangular clip around shadow** | Parent wrapper has `overflow: hidden` too close | Expand container padding ≥ `160 px` or move overflow clip to inner media only. |
| **"Muddy" dirty halo on light stage** | Using dark-stage alpha (`0.30`) with flat `#000` | Tint with cool slate/background hue and reduce alphas by ~60%. |
| **Floating card vanishes on dark stage** | Relying solely on black shadow on dark bg | Add **1 px white rim light (8–18%)** + subtle ambient glow (Module 16). |
| **Stiff tilted card looks fake** | `box-shadow` used on a `rotateX` 3D element | Replace with a dedicated blurred radial **floor shadow plane**. |
| **Shadow box around transparent PNG** | `box-shadow` applied to an alpha-channel image | Switch to `filter: drop-shadow(...)`. |
| **Confusing floating altitude** | Two overlapping cards share the exact same E-tier | Separate overlapping cards by at least 1 elevation tier (e.g., `E3` behind `E4`). |

---

## 9. Pre-Flight Quality Checklist

Before finalizing any drop-shadow implementation:

- [ ] **Layered Depth:** Every shadow uses **2 layers** (`E1–E3, E5`) or **3 layers** (`E4 HERO`).
- [ ] **Scale Compliance:** Offsets, blurs, and alphas match the **E1–E5 canonical table** for the 1200 px stage.
- [ ] **Hue-Tinted Color:** Zero pure flat gray `#000` shadows; shadows carry the background hue.
- [ ] **Dark Stage Support:** Dark-stage shadows are paired with **1 px rim highlights** and ambient glow.
- [ ] **Unified Direction:** All shadows share **one exact light-away vector**.
- [ ] **Correct Shadow Method:** `box-shadow` for boxes, `filter: drop-shadow` for transparent PNGs, blurred **floor plane** for 3D floors.
- [ ] **Zero Clipping:** No ambient blur halo is sliced by an `overflow: hidden` ancestor.
- [ ] **Tier Separation:** Overlapping cards always occupy different elevation tiers (e.g., `E3` + `E4`).

---

## 10. Worked Case Study: Full Stage E1–E5 Assignment

**Brief:** Assign elevation tiers to a complete SaaS hero stage on a 1200 px dark canvas (`#0B0E17`, shadow tint `rgba(4, 7, 15, alpha)`):

1. **Background Grid Tiles:** `E1 RESTING` (`0 1 2 a.20, 0 2 8 a.10`) — quiet structural texture, stays firmly planted on the stage floor.
2. **Primary CTA Button (Idle → Hover):** Transitions smoothly from `E2 LIFTED` (`0 4 8 a.20, 0 12 24 a.16`) on hover to confirm immediate click affordance.
3. **Flanking Support Cards (Left Sparkline & Right Testimonial):** `E3 SUPPORT` (`0 8 16 a.22, 0 24 48 a.20`) paired with a `9%` white 1 px inner rim highlight.
4. **Main Analytics Dashboard (Center Hero):** `E4 HERO` (`0 12 24 a.24, 0 40 80 a.30, 0 80 160 a.20`) paired with a `16%` white 1 px inner rim highlight.
5. **Floating Notification Pill (Top-Right Badge):** `E5 FLOATING` (`0 24 40 a.20, 0 90 140 a.34`) hovering above the corner to signal real-time live activity.

---

## 11. Complete OMNI PEAK Synergy (Modules 15 → 16 → 17)

True visual staging magic happens only when all three modules lock together mathematically:
1. **Module 15 (Spacing, Overlap & Occlusion)** establishes the **geometry**: 12–40% overlaps, 3–8% gaps, 60–160 px `translateZ` steps, zero sacred zone cuts.
2. **Module 16 (Lighting Model)** establishes the **illumination**: single top-left/top-center key, soft ambient fill, 1 px white rim (8–18% on dark), max 8% diagonal glare avoiding text.
3. **Module 17 (Drop-Shadow Separation)** establishes the **grounding**: 2–3 layered hue-tinted shadows scaled strictly along `E1–E5`, matching the exact key light direction.
---

## 12. Advanced Responsive Shadow Scaling

A massive `0 80px 160px` ambient halo designed for a `1200 px` desktop hero looks overwhelming and muddy on a `390 px` mobile screen. Scale offsets and blurs gracefully while keeping the exact contact-to-ambient proportions:

| Elevation | Desktop (`1200 px+`) | Tablet (`768–1199 px`) | Mobile (`< 768 px`) |
| :--- | :--- | :--- | :--- |
| **E1 RESTING** | `0 1 2 a.20`, `0 2 8 a.10` | `0 1 2 a.18`, `0 2 6 a.10` | `0 1 2 a.16`, `0 2 5 a.08` |
| **E2 LIFTED** | `0 4 8 a.20`, `0 12 24 a.16` | `0 3 6 a.20`, `0 10 20 a.15` | `0 2 5 a.18`, `0 8 16 a.14` |
| **E3 SUPPORT** | `0 8 16 a.22`, `0 24 48 a.20` | `0 6 12 a.20`, `0 18 36 a.18` | `0 4 10 a.18`, `0 14 28 a.16` |
| **E4 HERO** | `0 12 24 a.24`, `0 40 80 a.30`, `0 80 160 a.20` | `0 8 18 a.22`, `0 28 56 a.26`, `0 56 112 a.18` | `0 6 12 a.20`, `0 20 40 a.22`, `0 36 72 a.14` |
| **E5 FLOATING** | `0 24 40 a.20`, `0 90 140 a.34` | `0 16 28 a.18`, `0 60 96 a.30` | `0 12 20 a.18`, `0 40 68 a.24` |

### Scaling Rule of Thumb
- **Tablet:** Multiply Y-offset and blur by **`0.72`**.
- **Mobile:** Multiply Y-offset and blur by **`0.50`**; trim ambient alpha slightly so stacked cards stay clean and airy.

---

## 13. Elevation State Transitions (Honest Interaction Physics)

Shadows should communicate real physical movement—never snap abruptly:

```css
.omni-elevation-card {
  box-shadow: var(--omni-e2);
  transform: translateY(0px);
  transition:
    box-shadow 260ms cubic-bezier(0.22, 1, 0.36, 1),
    transform 260ms cubic-bezier(0.22, 1, 0.36, 1);
}

.omni-elevation-card:hover {
  box-shadow: var(--omni-e3);
  transform: translateY(-4px);
}

.omni-elevation-card:active {
  box-shadow: var(--omni-e1);
  transform: translateY(1px);
  transition-duration: 90ms;
}
```

### Physical Meaning
- **Hover (`E2 → E3` + `-4 px` lift):** The card rises gently toward the viewer and the key light, widening and softening its shadow halo.
- **Press (`E3 → E1` + `+1 px` depress):** The card presses firmly onto the stage floor, collapsing its shadow into a tight contact seam.

---

## 14. Colored Ambient Glows (Accent-Tinted Separation)

On ultra-dark obsidian stages (`#06090F` – `#0D111A`), a pure dark shadow alone can feel invisible around a glowing product hero. Pair your standard E4 shadow stack with one restrained **accent ambient under-glow**:

```css
.omni-hero-accent-glow {
  box-shadow:
    /* Standard E4 tinted shadow stack */
    0 12px 24px rgba(4, 7, 15, 0.24),
    0 40px 80px rgba(4, 7, 15, 0.30),
    0 80px 160px rgba(4, 7, 15, 0.20),
    /* Restrained brand-accent under-glow (electric blue) */
    0 20px 60px -12px rgba(37, 99, 235, 0.22),
    /* 1 px dark-stage rim highlight */
    inset 0 1px 0 rgba(255, 255, 255, 0.16);
}
```

*Restraint Rule:* Never exceed `0.25` alpha on an ambient accent glow, and reserve it strictly for **one** flagship hero element per viewport.

---

## 15. Cross-Platform Implementation Notes

### 15.1 Figma Multi-Layer Drop Shadows
- Add multiple stacked `Drop Shadow` effects on a single frame directly matching the E1–E5 values (`E4 HERO` = 3 separate Drop Shadow rows in the right panel).
- Store them as shared **Effect Styles** named `OMNI / E1-Resting`, `OMNI / E2-Lifted`, `OMNI / E3-Support`, `OMNI / E4-Hero`, and `OMNI / E5-Floating`.
- Never leave Figma's default `0 4 4 #000000 25%` shadow anywhere in a production file.

### 15.2 Blender / 3D Floor Shadow Catchers
- When exporting 3D renders for web staging, enable **Shadow Catcher** on the ground plane and export the shadow pass with alpha transparency.
- Place that rendered soft plane cleanly beneath the hero PNG so the floor perspective and soft falloff match the camera lens mathematically.

### 15.3 Performance Guardrails for Web GPU
- Prefer `box-shadow` on static and hover elements.
- Avoid animating `filter: drop-shadow()` or massive `160 px` blurs during continuous scroll events (`onScroll`), as they trigger costly software repaints on mobile GPUs.
- If a hero parallax section uses an `E4`/`E5` ambient shadow, place the static blur halo on a pseudo-element (`::before`) and animate **only `opacity` and `transform`**.

---

## 16. Shadow Hue-Tinting Cheat Sheet

| Stage Background | Suggested Shadow RGB | Light Stage Alpha Multiplier | Dark Stage Alpha Multiplier |
| :--- | :--- | :--- | :--- |
| **Obsidian Navy (`#0B0E17`)** | `4, 7, 15` | — | `1.00×` (baseline E1–E5) |
| **Charcoal Slate (`#111318`)** | `6, 8, 12` | — | `1.00×` (baseline E1–E5) |
| **Pure White (`#FFFFFF`)** | `15, 23, 42` | `0.38×` | — |
| **Cool Silver (`#F1F5F9`)** | `30, 41, 59` | `0.42×` | — |
| **Warm Cream (`#FAF8F5`)** | `48, 36, 24` | `0.36×` | — |
| **Electric Blue Tint (`#EFF6FF`)** | `23, 37, 84` | `0.35×` | — |

---

## 17. Final Verification Prompt for Claude

When reviewing or building drop-shadow separation, verify every item honestly:
- Does every shadow stack **2 or 3 layers** (contact, mid, ambient)?
- Do offsets, blurs, and alphas follow the **E1–E5 canonical elevation scale**?
- Is every shadow **hue-tinted** to match the background rather than dead gray?
- On dark stages, is the shadow paired with a **1 px rim light** and subtle ambient glow?
- Do all shadows share **one consistent light direction**?
- Is `filter: drop-shadow` used for transparent PNGs, and a **blurred shadow plane** used on 3D floors?
- Are all ambient halos free from `overflow: hidden` clipping?

---

## 18. Quick Reference Card (Pocket Summary)

- **E1 RESTING:** `0 1 2 a.20, 0 2 8 a.10`
- **E2 LIFTED:** `0 4 8 a.20, 0 12 24 a.16`
- **E3 SUPPORT:** `0 8 16 a.22, 0 24 48 a.20`
- **E4 HERO:** `0 12 24 a.24, 0 40 80 a.30, 0 80 160 a.20`
- **E5 FLOATING:** `0 24 40 a.20, 0 90 140 a.34`
- **Shape rule:** `box-shadow` = box/radius | `filter: drop-shadow` = alpha PNG | Floor plane = 3D floors
- **Color rule:** Hue-tint every shadow with the stage background
