---
name: spacing-overlap-and-occlusion
description: Professional visual staging rules for spatial rhythm, controlled card overlap, occlusion ethics, and Z-axis depth separation on 1200 px reference stages and responsive viewports.
module: 15
series: OMNI PEAK — Visual Staging
---

# 15. SPACING, OVERLAP, AND OCCLUSION

> **Core Doctrine:** Space is not empty—it is the acoustic dampening that lets the hero element speak. Overlap is not clutter—it is a depth cue that tells the human visual cortex which object sits closer to the eye. Occlusion is only honest when it hides what the viewer does not need and reveals what they came to understand.

---

## 1. Visual Attention Psychology of Space & Depth

The human visual system resolves a flat 2D screen into a 3D mental model in under 120 milliseconds using **monocular depth cues**. In visual staging, spacing, overlap, and occlusion are the three primary structural levers that govern this perception before a single pixel of shadow or light is rendered.

### 1.1 The Four Foundational Laws
1. **Law of Proximity (Gestalt):** Elements separated by less than half the distance to their neighbors are parsed as a single functional unit. In UI staging, cards inside a group must sit closer to each other than the group sits to the viewport edge or adjacent sections.
2. **Law of Interposition (Occlusion):** When object A interrupts the continuous contour of object B, the brain assigns A to a closer depth plane with near-100% certainty. Interposition overrides size cues and even minor brightness cues.
3. **Law of Continuity:** When a viewer's eye follows the edge of a foreground card across a support screen, it subconsciously completes the hidden rectangle behind it. If the cut lands awkwardly on a focal point, the brain experiences **visual tension** (cognitive friction) rather than effortless depth.
4. **Law of Figure-Ground Segregation:** Ample breathing room around a focal cluster forces the brain to classify the cluster as the *figure* and the surrounding canvas as the *ground*. Crowded canvases collapse figure and ground into noise.

### 1.2 Honest Eye Guidance vs. Manipulative Clutter
- **Honest staging** uses overlap to establish clear hierarchy: primary focal product or headline in front, secondary context behind, decorative chrome tucked into low-value corners.
- **Manipulative staging** overlaps unrelated messages to manufacture artificial urgency, hides pricing terms behind badges, or creates chaotic "exploded" layouts where the eye has no resting anchor.
- Every pixel of overlap must answer one question: *Does this occlusion make the hierarchy faster to read?* If the answer is no, separate the elements using clean gap rhythm.

---

## 2. Quantitative Ratios (1200 px Reference Stage)

All core measurements are anchored to a **1200 px canonical stage width**. When staging for narrower (mobile 390 px) or wider (desktop 1440 px / 1920 px) canvases, scale proportionally or clamp within the defined CSS ranges.

| Spatial Parameter | Canonical Range | 1200 px Equivalent | Primary Use Case |
| :--- | :--- | :--- | :--- |
| **Card Overlap** | 12% – 40% of card width | e.g. 48–160 px on a 400 px card | Layered proof cards, fanned showcases, hero + support pairing |
| **Non-Overlapping Gap** | 3% – 8% of canvas width | 36 px – 96 px | Side-by-side comparison cards, bento grids, editorial splits |
| **Depth Step (`translateZ`)** | 60 px – 160 px | 60 px – 160 px per plane | CSS 3D perspective stacks, parallax staging, floating modals |
| **Safe Margin (Outer Padding)** | 5% – 10% of canvas width | 60 px – 120 px | Stage breathing room preventing edge-bleed tension |
| **Micro-Gap (Internal)** | 8 px – 24 px | 8 px – 24 px | Icon-to-label, title-to-subtitle, badge-to-edge |

### 2.1 Card Overlap Calibration (12% to 40%)
Overlap is not a continuous free-for-all. Different percentages trigger distinct psychological readings:

- **12% – 18% (Subtle Kiss / Architectural Layer):**
  - *Best for:* Editorial cards, clean B2B dashboards, minimalist product showcases.
  - *Effect:* Signals gentle hierarchy without hiding meaningful content. Almost the entire rear card remains scannable.
- **19% – 28% (Balanced Depth / Standard Staging):**
  - *Best for:* SaaS feature stacks, hero device + floating metric card, dual-screen mobile showcases.
  - *Effect:* The "sweet spot" of visual staging. Clearly triggers interposition while preserving balanced visual mass.
- **29% – 40% (Dramatic Deck / Hero Dominance):**
  - *Best for:* Fanned card decks, editorial magazine covers, spotlighting a single primary hero over muted support screens.
  - *Effect:* High drama and strong foreground priority. Rear cards become purely contextual anchors rather than readable peers.
- **Forbidden Zones:**
  - *< 10% overlap:* Looks like an accidental collision or broken CSS margin. The eye interprets it as a layout bug.
  - *> 40% overlap:* Destroys the rear card's silhouette unless the deck contains 4+ cascading items where only edge spines are meant to show.

### 2.2 Non-Overlapping Gap Calibration (3% to 8%)
When elements are **not** overlapping, whitespace carries the entire structural load:

- **3% (36 px on 1200 px stage):** Tight, cohesive grouping. Ideal for sibling cards belonging to the exact same category or comparison row.
- **4.5% – 5.5% (54 px – 66 px):** Standard editorial rhythm. Balances crisp separation with clear visual pairing.
- **6% – 8% (72 px – 96 px):** Generous gallery spacing. Used between distinct visual narratives (e.g., Hero visual vs. Feature explanation column) to create a decisive visual pause.
- **Tangent Trap Warning:** Never leave a gap between 1 px and 16 px between two major cards on a 1200 px stage. Tiny gaps create **visual vibrating seams** that distract the eye more than full overlap.

---

## 3. Z-Axis Depth Architecture (`translateZ`)

When staging in 3D CSS (`perspective: 1200px` to `1800px`), depth is mathematically governed by `translateZ` increments.

### 3.1 The Canonical Depth Ladder
On a 1200 px stage, separate adjacent depth planes by **60 px to 160 px** along the Z-axis:

```
Plane 0 (Stage Floor / Canvas)       : translateZ(0px)
Plane 1 (Background Context / Grid)  : translateZ(60px)   [+60 px step]
Plane 2 (Support Screen / Secondary) : translateZ(160px)  [+100 px step]
Plane 3 (Hero Focal Object)          : translateZ(280px)  [+120 px step]
Plane 4 (Floating Callout / Badge)   : translateZ(420px)  [+140 px step]
```

### 3.2 Perspective Compensation Formula
Moving an element forward along `Z` makes it appear larger on screen according to the projection formula:

```
Effective Scale = perspective / (perspective - translateZ)
```

For example, with `perspective: 1200px` and `translateZ(120px)`:
- `Effective Scale = 1200 / (1200 - 120) = 1200 / 1080 = 1.111` (an 11.1% apparent growth).
- To keep a card's exact intended layout width while still giving it true 3D depth parallax, apply a compensating scale:

```css
.stage-plane-support {
  transform: translateZ(120px) scale(0.9);
}
```

### 3.3 Avoiding Depth Collapse
- **Rule of Minimum Step:** Never place two overlapping cards less than `60px` apart in `translateZ` if the stage uses scroll parallax or hover tilt—smaller steps flatten out visually and risk Z-fighting on GPU compositors.
- **Rule of Maximum Step:** Exceeding `160px` between two directly paired cards causes foreshortening distortion unless intentionally staging an extreme macro floating element.

---

## 4. Occlusion Ethics & Sacred Content Zones

The single most common mistake in amateur visual staging is treating overlap as a blind geometric rule without respecting **semantic value**. A professional staging designer maps every card into *high-value* and *low-value* zones before allowing any occlusion.

### 4.1 The Sacred Zone Map (Never Occlude)
You must **never** cut through, obscure, or crowd the following elements on any support or hero screen:
1. **Headlines & Titles:** Even clipping the descender of a letter breaks reading flow and signals carelessness.
2. **Prices & Numerical Values:** Obscuring a digit, currency symbol, or decimal point destroys trust immediately.
3. **Primary Buttons & CTAs:** The viewer must perceive the complete silhouette of the primary action to register its affordance.
4. **Faces & Eyes in Avatars/Portraits:** The human fusiform face area locks onto eyes within 50 ms. Cutting across a face or eye triggers immediate subconscious discomfort.
5. **Brand Logos & Wordmarks:** Unless intentionally using a subtle cropped watermark at low opacity (5%–10%) in a background layer.

### 4.2 Safe Occlusion Zones (Low-Value Areas)
When overlapping a support screen, place the foreground element exclusively over:
- Empty padding / internal margins along the card perimeter.
- Decorative gridlines, faint charts tails, or muted secondary metadata (timestamps, footer notes).
- Lower-third gradient washes or blank background regions inside a device mockup.
- Repetitive placeholder rows in a long table where the first 2–3 rows already communicate the pattern.

### 4.3 Edge-Clearing Margin (The 16 px Buffer)
When an overlapping card stops near a sacred element (like a headline or face), maintain a **minimum 16 px clearance** (scaled proportionally on smaller screens) from the edge of the foreground card's border—and ensure the foreground card's drop shadow does not muddy the text contrast below 4.5:1.

---

## 5. Directional Overlap Consistency

Human spatial perception expects a coherent physical world. When multiple objects overlap on the same stage, they must obey a single directional grammar.

### 5.1 Pattern A: Inward Convergence (Center-Hero Symmetry)
- Left-side support cards tuck **behind** the center hero from the left edge.
- Right-side support cards tuck **behind** the center hero from the right edge.
- Both flanks yield visually to the centerpiece.
- *Best for:* Product launches, pricing hero comparisons, flagship app showcases.

```
[ Support L ] ---> [   HERO   ] <--- [ Support R ]
  (z: 100)           (z: 240)           (z: 100)
```

### 5.2 Pattern B: Unidirectional Cascade (Editorial Flow)
- Every card overlaps the next in one consistent reading direction—typically **left-to-right** (matching LTR reading order) or **top-left to bottom-right** (matching the natural key-light falloff vector).
- Card 1 (front-left) overlaps Card 2 (mid), which overlaps Card 3 (back-right).
- *Best for:* Step-by-step workflows, timeline stories, fanned mobile screens, feature decks.

```
[ Card 1 ] ---> overlaps [ Card 2 ] ---> overlaps [ Card 3 ]
 (z: 240)                  (z: 150)                  (z: 60)
```

### 5.3 Forbidden Pattern: Escher / Contradictory Interleaving
- **Never** make Card A overlap Card B on the left while Card C overlaps Card A on the right and Card B overlaps Card C.
- Mixed-direction overlap breaks the mental depth map, forcing the viewer to consciously decode "which card is on top?" instead of absorbing the message.

---

## 6. Stage Composition Templates (CSS Blueprints)

Below are production-ready CSS blueprints calibrated directly to the 1200 px canonical stage.

### 6.1 Dual-Card Asymmetric Overlap (24% Overlap)
```css
.omni-stage {
  position: relative;
  width: min(100%, 1200px);
  margin: 0 auto;
  padding: clamp(24px, 5vw, 72px);
  perspective: 1400px;
  display: flex;
  align-items: center;
  justify-content: center;
}

.omni-card-support {
  width: 420px;
  transform: translateZ(80px);
  z-index: 1;
  /* Push right side low-value margin under hero */
}

.omni-card-hero {
  width: 460px;
  /* 24% overlap relative to support card width (~101px) */
  margin-left: -101px;
  transform: translateZ(200px);
  z-index: 2;
}
```

### 6.2 Three-Card Inward Convergence Stage
```css
.omni-convergence {
  position: relative;
  width: min(100%, 1200px);
  display: grid;
  grid-template-columns: 1fr 1.18fr 1fr;
  align-items: center;
  perspective: 1600px;
}

.omni-flank-left {
  transform: translateX(18%) translateZ(70px) rotateY(8deg);
  z-index: 1;
}

.omni-center-hero {
  transform: translateZ(210px);
  z-index: 3;
}

.omni-flank-right {
  transform: translateX(-18%) translateZ(70px) rotateY(-8deg);
  z-index: 1;
}
```

### 6.3 Non-Overlapping Gallery Grid (5% Gap)
```css
.omni-gallery-grid {
  width: min(100%, 1200px);
  margin: 0 auto;
  display: grid;
  grid-template-columns: repeat(3, 1fr);
  /* 5% of 1200px = 60px gap */
  gap: clamp(20px, 5%, 60px);
}
```

### 6.4 Unidirectional Cascade Deck (18% Progressive Overlap)
```css
.omni-cascade {
  position: relative;
  display: flex;
  align-items: flex-start;
  perspective: 1500px;
}

.omni-cascade-item {
  width: 340px;
  flex-shrink: 0;
}

.omni-cascade-item:not(:first-child) {
  /* 18% of 340px ≈ 61px overlap */
  margin-left: -61px;
}

.omni-cascade-item:nth-child(1) { transform: translateY(0px) translateZ(240px); z-index: 3; }
.omni-cascade-item:nth-child(2) { transform: translateY(24px) translateZ(150px); z-index: 2; }
.omni-cascade-item:nth-child(3) { transform: translateY(48px) translateZ(60px); z-index: 1; }
```

---

## 7. Image Editing & Compositing Rules

When staging static images (PNG/WebP device mockups, product photography, UI screenshots) in Photoshop, Figma, or CSS:

1. **Alpha Feathering vs. Crisp Edges:** UI cards and hardware devices keep crisp, anti-aliased edges. Never feather the edges of a foreground card to "blend" it into a rear screen—that creates a foggy halo.
2. **Optical Margin Alignment:** Rounded corners overlapping another rounded corner look best when the *outer radius* equals the *inner radius + gap*. Avoid aligning two identical sharp curves tangent to each other.
3. **Atmospheric Receding (Depth Haze):** For rear support cards sitting 120–160 px deeper on the Z-axis, apply a subtle opacity reduction (`opacity: 0.82–0.92`) or slight desaturation (`filter: saturate(0.85)`) so the viewer's eye locks effortlessly onto the crisp, full-saturation hero in front.
4. **Anti-Collision Audit at 100% and 50% Zoom:** Zoom out to 50% (or squint test). If two overlapping cards merge into one confusing silhouette, either increase the tonal contrast between them, widen the overlap cleanly past 18%, or add a subtle rim light and E3/E4 shadow separation.

---

## 8. Responsive Adaptation Matrix

Spacing and overlap ratios designed for a 1200 px desktop stage must gracefully adapt to smaller viewports without crushing sacred zones.

| Viewport Width | Card Overlap Rule | Non-Overlapping Gap | `translateZ` Behavior |
| :--- | :--- | :--- | :--- |
| **Desktop (1200px+)** | Full 12% – 40% | 3% – 8% (36–96 px) | Full 60–160 px depth steps |
| **Tablet (768–1199px)** | Clamp to 12% – 22% | 3% – 5% (24–48 px) | Halve steps (30–80 px) |
| **Mobile (< 768px)** | Unstack vertically or 0–10% peek | Fixed 16 px – 24 px | Flatten to 2D (`translateZ(0)`) |

### Responsive Fail-Safe Principle
If shrinking the viewport forces an overlapping card to touch a headline, price, button, or face, **immediately break the overlap** into a clean vertical stack with a 24 px gap. Content legibility always outranks decorative depth.

---

## 9. Staging Diagnostics & Common Failure Modes

Use this diagnostic table to spot and fix spatial defects quickly:

| Symptom | Root Cause | Professional Fix |
| :--- | :--- | :--- |
| **Visual itch / "almost touching"** | Gap is 2–14 px or overlap is < 10% | Either push apart to ≥ 3% canvas width (36 px+) or overlap cleanly ≥ 12%. |
| **Cluttered, noisy hero** | Too many cards overlapping at equal opacity | Reduce support cards to 0.85 opacity, deepen hero shadow to E4, keep max 2 overlap layers behind hero. |
| **Clipped text or buried CTA** | Foreground card placed over high-value zone | Mirror overlap side, shift Y-axis offset, or crop support card to show only neutral margins. |
| **Flat "sticker" look** | Zero Z-step and no ambient separation | Apply 60–160 px `translateZ` steps + layered drop shadow (see Module 17). |
| **Confusing "which is on top?"** | Contradictory overlap directions | Unify all cards into inward convergence OR single-direction cascade. |
| **Edge suffocation** | Stage padding < 5% of canvas width | Add minimum 60 px outer margin around the full visual cluster on a 1200 px stage. |

---

## 10. Pre-Flight Quality Checklist

Before approving any visual staging composition, verify every single item:

- [ ] **Overlap Ratio:** Every overlapping pair sits strictly within **12% – 40%** of card width.
- [ ] **Gap Ratio:** Every non-overlapping pair maintains **3% – 8%** of canvas width (36–96 px on 1200 px).
- [ ] **Depth Step:** Adjacent 3D planes separate cleanly by **60 px – 160 px** along `translateZ`.
- [ ] **Zero Sacred Occlusion:** No overlap cuts through a headline, price, primary button, or face in an avatar.
- [ ] **Clearance Buffer:** Minimum **16 px** breathing space between any overlapping edge and nearby critical text.
- [ ] **Directional Unity:** All overlaps flow consistently inward toward the hero OR cascade in one direction.
- [ ] **Low-Value Coverage Only:** Support screens are occluded only in empty margins, decorative tails, or muted secondary areas.
- [ ] **Squint Test Passed:** At 50% zoom, the hero is unmistakable in under 0.5 seconds.
- [ ] **Responsive Fail-Safe:** Below 768 px, overlaps cleanly flatten or unstack before any text collides.

---

## 11. Worked Case Study: SaaS Analytics Hero Stage

**Brief:** Stage a flagship analytics dashboard card alongside two support cards (Revenue Sparkline and Customer Testimonial Avatar) on a 1200 px dark canvas.

1. **Identify Hierarchy:**
   - Primary Hero: Main Analytics Dashboard (`520 px × 360 px`, `z: 220px`)
   - Secondary Support Left: Revenue Sparkline (`300 px × 200 px`, `z: 100px`)
   - Secondary Support Right: Customer Testimonial (`280 px × 180 px`, `z: 100px`)
2. **Apply Directional Grammar:**
   - Choose **Inward Convergence**. Both left and right support cards tuck slightly behind the central hero.
3. **Calculate Overlap:**
   - Left card overlaps hero by `20%` of its width → `300 × 0.20 = 60 px` tucked behind hero's left edge.
   - Right card overlaps hero by `16%` of its width → `280 × 0.16 = 45 px` tucked behind hero's right edge.
4. **Verify Sacred Zones:**
   - Left card's revenue number (`$48,290`) is left-aligned with `24 px` padding; only the trailing flat tail of the sparkline graph sits in the `60 px` overlapped zone. **PASS.**
   - Right card's circular avatar and quote start on the right side? **FAIL** — moving the avatar to the right-aligned edge keeps the face 100% clear of the left overlap seam!
5. **Confirm Lighting & Shadow Integration:**
   - Hand off Z-heights to **Module 16 (Lighting Model)** for rim highlights on the hero card, and **Module 17 (Drop-Shadow Separation)** to assign `E4 HERO` to the main dashboard and `E3 SUPPORT` to both flanks.

---

## 12. Visual Attention Flow Audit Formula

When reviewing a finished stage, trace the eye's natural **S-curve or Z-path**:
1. **Anchor (0–150 ms):** Viewer hits the largest, highest-contrast, forward-most element (`translateZ` max).
2. **Context (150–450 ms):** Eye slides gently across the **12%–40%** overlap seam into the supporting card's unoccluded headline or metric.
3. **Validation (450–800 ms):** Eye lands on the clear, unoccluded avatar, price, or secondary proof card.
4. **Action (800 ms+):** Eye settles on the primary CTA button with zero competing overlaps nearby.

If the eye ever bounces backward because of a clipped word, tight 4 px gap, or inconsistent overlap edge, stop and adjust the geometry before touching colors or fonts.
---

## 13. Advanced Multi-Card Depth Matrix (4+ Card Staging)

When staging more than three elements simultaneously, unrestricted overlap quickly collapses into visual soup. Use this strict allocation matrix:

| Card Slot | Role | Max Allowed Overlap | Recommended `translateZ` | Opacity | Saturation |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **Hero (Slot 1)** | Primary narrative & conversion anchor | 0% (never occluded) | `260 px` | `1.00` | `1.00` |
| **Support A (Slot 2)** | Direct quantitative proof / metric | 16% – 24% under Hero | `140 px` | `0.94` | `0.94` |
| **Support B (Slot 3)** | Human proof / quote / visual context | 16% – 24% under Hero | `140 px` | `0.92` | `0.92` |
| **Anchor C (Slot 4)** | Atmospheric context / UI chrome | 28% – 38% under Support | `60 px` | `0.78` | `0.80` |
| **Backdrop D (Slot 5)** | Non-essential wireframe / texture | Free background bleed | `0 px` | `0.40` | `0.60` |

### Key Rule for 4+ Cards
- **Maximum Depth Layers:** Keep no more than **3 readable overlapping planes** in a single visual cluster. Any fourth or fifth card must recede into low-contrast atmospheric context.
- **No Stacked Text Edges:** Never let a headline on Support A sit vertically aligned behind the bottom edge of the Hero card where a single line of text could get bisected horizontally.

---

## 14. Optical Rhythm & Asymmetric Balance

Mathematical centering does not always equal **optical balance**. A large dark card on the left feels heavier than a light wireframe card of identical pixel dimensions on the right.

### 14.1 Visual Mass Compensation Rules
1. **Density Rule:** A card filled with dense charts, dark photography, or high-contrast typography carries ~1.3× the visual weight of a card filled with whitespace.
2. **Offset Rule:** When pairing a heavy Hero card with a light Support card in an asymmetric split, shift the combined group slightly toward the lighter side (typically `12 px – 28 px` on a 1200 px stage) so the visual center of gravity locks onto the true canvas midline.
3. **Negative Space Counterweight:** Leave a wider outer margin (`7% – 8%`) on the side holding the most dramatic overlap cluster, allowing the viewer's eye room to exhale.

---

## 15. Cross-Platform Handoff Specifications

### 15.1 Figma Auto-Layout & Layer Naming
- Group each depth plane as a dedicated frame: `Stage / Plane-3-Hero`, `Stage / Plane-2-Support`, `Stage / Plane-1-Backdrop`.
- Apply negative item spacing in Auto Layout (`-60 px` to `-120 px`) to enforce exact, repeatable **12% – 40%** overlaps without manual nudging.
- Lock sacred zones using red non-exporting overlay guides during stakeholder review so future editors cannot accidentally drag a badge over a price or face.

### 15.2 Photoshop / Image Editor Smart-Object Staging
- Keep every UI screen, device frame, and portrait as an independent **Smart Object** with uncropped canvas edges.
- Name every layer with its exact Z-height and overlap direction: `[Z240] Hero_Dashboard (FRONT)`, `[Z120] Support_Left (INWARD-L)`.
- Run a quick **50% Zoom & Grayscale Check**: convert the canvas temporarily to black-and-white (`Hue/Saturation: -100`). If the Hero still separates cleanly from its overlapping neighbors through value and spacing alone, the geometry is rock solid.

### 15.3 Tailwind CSS Utility Mapping (1200 px Stage)
```html
<section class="relative mx-auto w-full max-w-[1200px] px-16 py-20">
  <div class="flex items-center justify-center">
    <!-- Support card (tucked 20% under hero) -->
    <div class="z-10 w-[340px] -mr-[68px] opacity-90">
      <!-- Keep sacred content left-aligned -->
    </div>
    <!-- Hero card (front, unoccluded) -->
    <div class="z-20 w-[480px]">
      <!-- Full contrast, primary focus -->
    </div>
  </div>
</section>
```

---

## 16. Accessibility, Motion & Reduced-Motion Integrity

Visual staging must guide the eye **honestly** for every viewer—including users with vestibular sensitivity or low vision.

1. **Respect `prefers-reduced-motion`:** If your stage uses `translateZ` parallax scrolling or 3D tilt hover states, flatten dynamic motion cleanly while keeping the static overlap, lighting, and shadow hierarchy intact:
   ```css
   @media (prefers-reduced-motion: reduce) {
     .omni-stage * {
       transform: none !important;
       transition: none !important;
     }
   }
   ```
2. **Screen Reader & DOM Order:** Overlap is purely visual. Keep DOM order strictly semantic (`Hero` → `Primary CTA` → `Supporting Proof`) so keyboard focus rings and screen readers never jump backward across occluded layers.
3. **Focus Ring Clearance:** When a support card is partially tucked behind a hero, ensure no interactive link or focusable button sits inside the occluded region—preventing invisible or clipped focus outlines.

---

## 17. Final Verification Prompt for Claude

When reviewing or generating any staged visual layout, apply this internal verification pass before delivering code or design feedback:
- Are overlaps strictly **12%–40%** of card width, or gaps strictly **3%–8%** of canvas width?
- Are 3D depth steps strictly **60–160 px** in `translateZ` on a 1200 px stage?
- Are **zero** headlines, prices, primary buttons, or avatar faces cut or crowded?
- Do all overlaps flow in **one consistent direction** (inward convergence OR one-way cascade)?
- Does the staging guide the viewer's eye honestly to the true hero without clutter or visual tricks?

---

## 18. Quick Reference Card (Pocket Summary)

- **Overlap:** `12% – 40%` of card width (sweet spot: `19% – 28%`)
- **Non-overlap gap:** `3% – 8%` of canvas width (`36 px – 96 px` on `1200 px`)
- **Depth step:** `translateZ(60px – 160px)` on `1200 px` stage
- **Minimum sacred clearance:** `16 px` buffer from headlines, prices, CTAs, faces
- **Allowed coverage:** Low-value margins, grid tails, secondary metadata only
- **Directional grammar:** All inward toward hero OR all cascading one way
- **Responsive breakpoint:** Flatten / unstack cleanly below `768 px`
