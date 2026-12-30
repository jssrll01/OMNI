---
name: lighting-model
description: Physically grounded lighting model for digital visual staging—key, fill, ambient, and rim lights, directional consistency, glare limits, reflections, and falloff on dark and light stages.
module: 16
series: OMNI PEAK — Visual Staging
---

# 16. LIGHTING MODEL

> **Core Doctrine:** Light is the narrator of form. Without a single coherent light direction, even a razor-sharp UI layout reads like flat paper cutouts pasted onto a poster. Great visual staging lights the stage like a cinema cinematographer—quietly, consistently, and always in service of the focal subject.

---

## 1. Visual Attention Psychology of Light

The human eye is phototropic: it gravitates instinctively toward **relative luminance contrast** before reading text or analyzing icons. In visual staging, light does three psychological jobs simultaneously:

1. **Directs Attention (Phototropic Pull):** A soft luminance peak behind or on the top-left corner of the hero card silently draws the gaze in under 100 milliseconds.
2. **Communicates Materiality:** Sharp specular highlights read as glass, brushed aluminum, or glossy acrylic. Broad, diffuse falloff reads as matte paper, anodized steel, or soft fabric.
3. **Builds Trust Through Physical Consistency:** Subconsciously, humans notice immediately when two cards are lit from opposite angles—even if they cannot articulate *why* the graphic feels "cheap" or "AI-generated."

---

## 2. The Four-Light Studio Rig

Every professional OMNI PEAK visual stage models a classic **four-light cinema studio rig**:

| Light Role | Function in Visual Staging | Default Placement | Intensity / Behavior |
| :--- | :--- | :--- | :--- |
| **Key Light** | Primary illumination; defines shape, hierarchy, and shadow direction | Top-left (`-35°` to `-45°`) or top-center (`0°`) | Strongest source; soft-to-medium diffusion |
| **Fill Light** | Lifts shadow valleys so no surface collapses into dead black | Opposite the key (soft ambient bounce) | Low intensity; implied by soft ambient shadow |
| **Ambient Light** | Base atmospheric illumination filling the entire stage canvas | Omnidirectional global environment | Subtle cool or neutral tint matching backdrop hue |
| **Rim Light** | Edge separation carving the object out of dark or busy backgrounds | Back-top or edge-grazing | **1 px inner highlight**, white at **8% – 18%** (dark stages) |

### 2.1 Key Light Deep Dive
- **Top-Left (`-35°` to `-45°`):** The universal default for LTR Western and global digital interfaces. Mimics natural window light falling along the natural Z-reading path (top-left to bottom-right).
- **Top-Center (`0°`):** Ideal for symmetrical **Inward Convergence** hero stages where left and right flanks must receive perfectly balanced luminance.
- **Golden Rule:** Never change the key light angle between two elements on the same canvas. If the hero card's highlight sits on its top-left edge, every support card, floating badge, and button must also catch light from top-left.

### 2.2 Fill Light Deep Dive
- Fill light is **never** a second sharp light creating a second competing shadow.
- In digital UI staging, fill is implied by keeping shadow density airy and tinted—**never pitch black (`#000000` at 100%)**.
- Even on obsidian dark stages, fill light maintains subtle visibility inside recessed corners and underside bevels.

### 2.3 Ambient Light Deep Dive
- Ambient light binds every element on the stage into a single atmosphere.
- On a cool slate or navy stage, ambient fill carries a subtle blue-indigo tint (`hsl(220, 30%, 15%)`).
- On a warm cream or studio-white stage, ambient fill shifts slightly warm or neutral grey (`hsl(35, 12%, 94%)`).

### 2.4 Rim Light Deep Dive (The Dark-Stage Secret Weapon)
On light stages, dark edges and shadows separate a card naturally. On **dark stages**, black drop shadows vanish into the dark canvas. Therefore, **rim light becomes mandatory**:
- **Thickness:** Strictly **1 px** crisp inner border or inset top/left highlight.
- **Color & Alpha:** Pure white (`rgba(255, 255, 255, alpha)`) between **8% and 18%** opacity.
  - `8% – 10%`: Subtle, ultra-refined resting edge (E1/E2 support cards).
  - `11% – 14%`: Standard elevated card separation (E3 support screens).
  - `15% – 18%`: High-focus hero edge catching direct overhead key light (E4/E5 hero).
- **Directional Taper:** For extra realism, use a linear gradient border or `inset 0 1px 0` so the top edge glows brighter (`16%–18%`) while the bottom edge drops off (`2%–5%` or `0%`).

---

## 3. Light Direction, Softness & Falloff

### 3.1 The Shadow-Vector Contract
Light direction dictates the exact vector of every highlight and shadow:

```
   [ KEY LIGHT ] (Top-Left, ~40°)
         \
          \   Bright specular rim on Top & Left edges
     +-----------------+
     |  HERO SURFACE   |
     |                 |
     +-----------------+
              \
               \   Soft shadow falls DOWN and RIGHT (away from key)
                \_____ [ AMBIENT + MID + CONTACT SHADOW ]
```

- **Top-Left Key:** Highlights sit top/left; shadows fall **down and right** (`+x, +y`).
- **Top-Center Key:** Highlights sit symmetrically across top; shadows fall **straight down** (`0, +y`).

### 3.2 Light Softness (Hard vs. Soft Sources)
- **Soft Key (Large Diffused Source):** Broad gradients, feathered edges, wide gentle falloff. Communicates **premium, calm, modern, approachable** design (Apple, Stripe, Linear).
- **Hard Key (Small Direct Source):** Tight specular gleams, crisp shadow edges. Use sparingly for dramatic hardware renders, luxury metallic emblems, or stark editorial brutalism.

### 3.3 Inverse-Square Falloff (Approximation for UI)
Real light decays rapidly with distance ($I \propto 1/d^2$). In CSS gradients, linear fadeouts look artificial and flat because real light drops off swiftly near the source and then lingers gently:

**Artificial Linear Fade (Avoid):**
```css
background: radial-gradient(circle at 30% 0%, rgba(255,255,255,0.12) 0%, transparent 100%);
```

**Physically Inspired Multi-Stop Falloff (Preferred):**
```css
background: radial-gradient(
  ellipse 80% 60% at 30% 0%,
  rgba(255, 255, 255, 0.14) 0%,
  rgba(255, 255, 255, 0.06) 35%,
  rgba(255, 255, 255, 0.015) 70%,
  transparent 100%
);
```

---

## 4. Glare & Specular Reflection Discipline

Glare is the most abused effect in amateur UI mockups. Used with restraint, a single diagonal sheen signals glass precision. Overused, it destroys legibility and screams cheap template.

### 4.1 The Canonical Glare Rule
- **Count:** Strictly **ONE** diagonal gradient sheen per glass/screen surface.
- **Color & Alpha:** Pure white transitioning from **0% to 8%** opacity maximum (`rgba(255,255,255,0)` to `rgba(255,255,255,0.08)`).
- **Angle:** Match the key light direction (typically `125deg` to `145deg` for a top-left key).
- **Sacred Text Protection:** Glare must **never** cut directly across important headlines, pricing numbers, body paragraphs, or primary CTA labels. Position the peak opacity band over empty bezel corners, chrome headers, or negative canvas space.

### 4.2 Production CSS Glare Overlay
```css
.omni-glass-surface {
  position: relative;
  overflow: hidden;
}

.omni-glass-surface::after {
  content: "";
  position: absolute;
  inset: 0;
  pointer-events: none;
  background: linear-gradient(
    135deg,
    rgba(255, 255, 255, 0.07) 0%,
    rgba(255, 255, 255, 0.03) 24%,
    rgba(255, 255, 255, 0.00) 48%
  );
  border-radius: inherit;
}
```

### 4.3 Reflections on Floors & Glossy Bases
When staging devices or cards over a reflective dark floor:
- Keep floor reflections subtle (`opacity: 0.06 – 0.14`).
- Apply vertical mask fade so the reflection dissolves cleanly within **20% – 35%** of the object's height.
- Never allow a crisp, mirrored text reflection to compete with the real headline above it.

---

## 5. Production CSS Lighting Recipes

### 5.1 Dark Stage Hero Card (Top-Left Key + 1px Rim)
```css
.omni-dark-hero {
  background: linear-gradient(
    155deg,
    #1a1f2e 0%,
    #121622 100%
  );
  border-radius: 16px;
  /* 1 px inner rim highlight: white at 14% top, fading to 8% perimeter */
  border: 1px solid rgba(255, 255, 255, 0.09);
  box-shadow:
    inset 0 1px 0 rgba(255, 255, 255, 0.16),
    inset 1px 0 0 rgba(255, 255, 255, 0.08),
    0 12px 24px rgba(4, 7, 15, 0.24),
    0 40px 80px rgba(4, 7, 15, 0.30),
    0 80px 160px rgba(4, 7, 15, 0.20);
}
```

### 5.2 Dark Stage Support Card (Receded Rim at 8–10%)
```css
.omni-dark-support {
  background: #10141f;
  border-radius: 14px;
  border: 1px solid rgba(255, 255, 255, 0.06);
  box-shadow:
    inset 0 1px 0 rgba(255, 255, 255, 0.09),
    0 8px 16px rgba(4, 7, 15, 0.22),
    0 24px 48px rgba(4, 7, 15, 0.20);
}
```

### 5.3 Light Stage Hero Card (Crisp White + Soft Cool Key)
```css
.omni-light-hero {
  background: linear-gradient(
    165deg,
    #ffffff 0%,
    #f8fafc 100%
  );
  border-radius: 16px;
  border: 1px solid rgba(15, 23, 42, 0.06);
  box-shadow:
    inset 0 1px 0 rgba(255, 255, 255, 0.90),
    0 12px 24px rgba(15, 23, 42, 0.08),
    0 40px 80px rgba(15, 23, 42, 0.10);
}
```

### 5.4 Ambient Stage Backdrop Pool (Top-Center Key)
```css
.omni-stage-backdrop {
  position: relative;
  background-color: #0b0e17;
  background-image: radial-gradient(
    ellipse 65% 45% at 50% 0%,
    rgba(37, 99, 235, 0.14) 0%,
    rgba(37, 99, 235, 0.04) 45%,
    transparent 78%
  );
}
```

---

## 6. Color Temperature & Hue Harmony

Light is never purely colorless in high-end visual staging. Subtle temperature contrast separates planes without adding clutter:

- **Key Light Temperature:** Slightly crisp / neutral-cool (`#f8fafc` or pure `#ffffff`) on dark tech stages; slightly warm-neutral (`#fffdf9`) on editorial/lifestyle stages.
- **Shadow / Ambient Temperature:** Always shift shadows slightly cooler or deeper into the **background hue** (e.g., deep indigo-navy on blue-black stages; cool slate on white stages).
- **Rim Accent Matching:** Standard rim highlights stay white (`8%–18%`). Only tint the rim light with the brand accent color (e.g., electric blue `#2563EB` at `18%–25%`) when a card is actively focused, selected, or paired directly with a glowing ambient backdrop orb.

---

## 7. Image Editing & Photo-Compositing Lighting Workflow

When compositing raster images (product photos, transparent PNG hardware mockups, portraits) onto a staged canvas:

1. **Match the Key Angle First:** If a laptop PNG is lit from the *right*, flip it horizontally (if asymmetrical branding allows) OR adjust the stage key light to top-right across the entire composition. Never mix left-lit and right-lit assets.
2. **Match Exposure Curves:** Use a soft Curves/Levels adjustment layer to align black points. A photo with milky grey shadows pasted onto a deep obsidian stage looks pasted-on until its shadows deepen to match the ambient floor.
3. **Paint Edge Wrap (Light Wrap):** On bright or glowing stages, let a tiny **1–3 px** feathered bleed of the background glow wrap softly around the outer edge of the foreground subject (`Screen` or `Soft Light` blend mode at `8%–15%`).
4. **Control Specular Blowouts:** Keep peak specular highlights slightly below `255, 255, 255` on large surfaces so the white text or typography remains the crispest value on the stage.

---

## 8. Dark Stage vs. Light Stage Lighting Comparison

| Attribute | Dark Stage (`#080B12` – `#141824`) | Light Stage (`#F4F6F9` – `#FFFFFF`) |
| :--- | :--- | :--- |
| **Primary Separation Cue** | **1 px Rim Light (8–18% white)** + subtle glow | **Layered tinted shadow** + crisp hairline border |
| **Key Light Visibility** | High contrast, localized pool behind hero | Broad, airy ambient daylight gradient |
| **Fill Behavior** | Dark slate/blue tint (never pure `#000`) | Clean cool-grey/silver ambient fill |
| **Glare Opacity Ceiling** | `4% – 8%` white diagonal gradient | `2% – 5%` white (or skipped completely) |
| **Shadow Opacity Role** | Deepens grounding contact seam; wide ambient halos | Primary depth narrator across all E1–E5 planes |

---

## 9. Lighting Diagnostics & Common Failure Modes

| Symptom | Root Cause | Professional Fix |
| :--- | :--- | :--- |
| **Cards look like flat stickers** | Missing rim light on dark stage or no directional gradient | Add 1 px white inner rim (8–18%) + subtle `155deg` surface gradient. |
| **Muddled, hazy text** | Diagonal glare slicing across headlines or prices | Reposition glare band to corner negative space; cap alpha at `<= 8%`. |
| **"Frankenstein" collage feel** | Two elements lit from contradictory angles | Align all highlights top-left (or top-center) and shadows down/away. |
| **Harsh, crushed black voids** | Fill light omitted; pure `#000` shadows used | Lift fill subtly and tint ambient shadow with background hue. |
| **Over-cooked neon glow** | Accent rim opacity pushed past 30% everywhere | Reserve accent tint for 1 hero focus; keep support rims crisp neutral white. |

---

## 10. Pre-Flight Quality Checklist

Before signing off on any visual stage lighting rig:

- [ ] **Single Key Direction:** Key light originates consistently from **top-left** or **top-center**.
- [ ] **Unified Shadow Vector:** Every shadow falls **down and away** from the key light.
- [ ] **No Dead Black Voids:** Fill light is implied via soft, hue-tinted ambient shadow—never pure flat black.
- [ ] **Dark Stage Rim Light:** Every dark-stage card features a **1 px inner highlight** at **8% – 18% white**.
- [ ] **Single Glare Rule:** No more than **one diagonal gradient glare** per surface, strictly **0% – 8% white**.
- [ ] **Text Glare Clearance:** No glare peak crosses a headline, metric, price, or primary button.
- [ ] **Natural Falloff:** Ambient pools use multi-stop radial decay instead of harsh linear edges.
- [ ] **Matched Black Points:** Composited PNGs/photos share the exact black-point depth of the stage backdrop.

---

## 11. Worked Case Study: Lighting a Dark-Mode Product Stage

**Brief:** Illuminate a dark-mode software showcase with 1 central hero dashboard, 2 flanking support cards, and a top-left key light on a `#0B0E17` backdrop.

1. **Establish Backdrop Pool:** Place a soft radial ambient pool at `top: 0, left: 30%` using muted electric blue (`rgba(37, 99, 235, 0.14)` decaying cleanly to `0%`).
2. **Light the Hero Card (Plane 3):**
   - Subtle surface gradient from `#1B2132` (top-left) to `#121622` (bottom-right).
   - Crisp **1 px rim highlight** via `inset 0 1px 0 rgba(255, 255, 255, 0.16)` along the top catching the key light.
   - One soft diagonal glare (`135deg`, peaking at `0.06` white) strictly fading out before reaching the headline and primary CTA button.
3. **Light the Support Cards (Plane 2):**
   - Flat, slightly dimmer base (`#10141F`) so the hero naturally commands phototropic attention.
   - Receded **1 px rim highlight** at `0.09` white—bright enough to separate from the `#0B0E17` backdrop, quiet enough never to compete with the hero.
4. **Verify Shadow Handoff:** Lock every shadow vector to **down and right** (away from the top-left key) and apply **Module 17** elevation scales (`E4 HERO` center, `E3 SUPPORT` flanks).

---

## 12. Visual Attention Light Hierarchy

A viewer's eye automatically ranks elements on your stage by luminance contrast. Use this clean 4-tier hierarchy:

1. **Tier 1 (Primary Text & Active CTA):** Highest crisp luminance contrast (`>= 7:1` against card surface).
2. **Tier 2 (Hero Rim & Top Key Pool):** Subtle bright edge (`14%–18%` white) framing the hero immediately.
3. **Tier 3 (Support Rims & Glare):** Quiet glass cues (`6%–10%` white) reinforcing physical depth without shouting.
4. **Tier 4 (Ambient Backdrop):** Lowest contrast (`0%–14%` hue pool) grounding the entire composition in calm silence.
---

## 13. Material Response Matrix (Surface Light Interaction)

Different digital and physical surfaces respond uniquely to the exact same four-light rig. Match your gradients, rim highlights, and glare limits to the material being staged:

| Material Type | Surface Gradient Spread | Rim Highlight (Dark Stage) | Glare Limit (Diagonal) | Edge Crispness |
| :--- | :--- | :--- | :--- | :--- |
| **Matte Paper / Card** | Flat or very gentle `2%–4%` | `6% – 8%` white (soft) | `0%` (no glare) | Soft anti-alias |
| **Satin UI Surface** | Smooth `6%–10%` top-to-bottom | `8% – 14%` white (`1 px`) | `0% – 4%` white | Crisp `1 px` border |
| **Anodized Metal** | Linear sheen `12%–18%` | `14% – 18%` white (`1 px`) | `4% – 6%` white | Razor crisp |
| **Frosted / Dark Glass** | Subtle tonal shift + micro-noise | `12% – 18%` white (`1 px`) | `4% – 8%` white (single band) | Sharp specular edge |
| **Glossy Hardware Bezel** | High-contrast edge bevel | `18%` white peak on top corner | `6% – 8%` white (corner only) | Ultra-crisp |

### Material Discipline Rule
Never place glossy `8%` diagonal glass glare on top of matte editorial typography cards. Reserve glare exclusively for simulated glass displays, hardware device screens, and glossy floating badges.

---

## 14. Dynamic Scroll-Linked & Hover Lighting (CSS Interactions)

Static lighting tells a convincing story; subtle reactive lighting makes the stage feel physically alive without violating honesty or triggering motion sickness.

### 14.1 Subtle Top-Edge Rim Boost on Hover
When a viewer hovers an interactive card, simulate the card tilting imperceptibly toward the overhead key light:

```css
.omni-interactive-card {
  border: 1px solid rgba(255, 255, 255, 0.08);
  box-shadow: inset 0 1px 0 rgba(255, 255, 255, 0.09);
  transition: border-color 220ms ease, box-shadow 220ms ease, transform 220ms ease;
}

.omni-interactive-card:hover {
  transform: translateY(-2px);
  border-color: rgba(255, 255, 255, 0.14);
  box-shadow: inset 0 1px 0 rgba(255, 255, 255, 0.18);
}
```

### 14.2 Honesty Rule for Dynamic Lighting
- Never make background decorative cards shimmer or flash continuously to steal focus from primary content.
- Keep all hover rim transitions fast and restrained (`180 ms – 240 ms ease-out`).
- Automatically disable lighting motion under `@media (prefers-reduced-motion: reduce)`.

---

## 15. Cross-Platform Lighting Implementation

### 15.1 Figma Lighting Setup
1. Create a top-level non-interactive layer named `_KeyLightPool` using an elliptical Radial Gradient (`100%` to `0%` opacity). Set Blend Mode to `Screen` or `Plus Lighter` at `8% – 14%` opacity.
2. Add an `Inner Shadow` effect to every dark-stage card: `X: 0, Y: 1, Blur: 0, Spread: 0, Color: #FFFFFF, Opacity: 12%–16%`. That creates an exact, scalable **1 px rim highlight**.
3. For optional glass glare, draw a single angled vector rectangle (`135°`), fill with white `8% -> 0%`, mask it strictly inside the bezel, and place it *behind* the typography layer so text stays 100% untouched.

### 15.2 Photoshop / Image Compositing Setup
1. Group all ambient light pools into a folder set to `Linear Dodge (Add)` or `Screen` at low opacity (`10% – 15%`).
2. Add a clipped `Curves` layer above every pasted device PNG. Anchor the midpoint and pull shadows slightly down or up until the device's darkest bezel pixel matches the ambient stage floor hue.
3. Never apply a heavy `Outer Glow` across every layer—use a tight `1 px` `Inner Glow` or top bevel (`White`, `10%–18%`) to carve silhouettes cleanly out of dark backgrounds.

---

## 16. Ambient Contrast & Accessibility Check

Lighting must **enhance** legibility, never sabotage it:
- Measure WCAG contrast ratios on the **brightest** point of any glare gradient or ambient pool behind body text.
- Maintain **≥ 4.5:1** contrast for body text and **≥ 3:1** for large headlines (`≥ 24 px` or `18.66 px bold`).
- If a top-left radial key light pool washes out white secondary text, lower the pool opacity by 30% or shift the pool slightly outward behind the card border rather than behind the text block.

---

## 17. Final Verification Prompt for Claude

When reviewing or generating any lighting rig, run this honest audit:
- Is there **one single key light** (top-left or top-center)?
- Do all shadows fall **down and away** from that key light?
- Is fill light implied by soft, hue-tinted ambient shadow—never pure flat black?
- Do dark-stage cards carry a crisp **1 px inner rim highlight (white 8%–18%)**?
- Is glare capped at **one diagonal gradient (white 0%–8%)** and kept completely clear of important text?
- Does the brightest focal light serve the true hero rather than decorative noise?

---

## 18. Quick Reference Card (Pocket Summary)

- **Key Light:** Top-left (`-35°` to `-45°`) or top-center (`0°`)
- **Shadows:** Fall down and away from the key light
- **Fill Light:** Implied by soft, hue-tinted ambient shadow (never pure `#000`)
- **Rim Light (Dark Stage):** `1 px` inner highlight, white at `8% – 18%`
- **Glare:** One diagonal gradient, white at `0% – 8%` max
- **Glare Protection:** Never cross headlines, prices, metrics, or primary buttons
- **Falloff:** Smooth multi-stop radial decay (never harsh linear stop)
