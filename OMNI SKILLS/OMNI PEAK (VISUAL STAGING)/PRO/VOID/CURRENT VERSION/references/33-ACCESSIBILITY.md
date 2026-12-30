---
name: accessibility
description: Inclusive visual staging standards—WCAG 4.5:1 body and 3:1 large text contrast, descriptive composition alt text, non-tilted essential info placement, non-color ranking cues, and small-screen headline legibility.
module: 33
series: OMNI PEAK — Visual Staging
---

# 33. ACCESSIBILITY

> **Core Doctrine:** If a showcase looks stunning in a studio monitor review but becomes unreadable to someone with low vision, color-vision deficiency, or a 6-inch mobile screen on a bright bus, the visual staging has failed. **Accessibility is not an afterthought—it is visual clarity engineered for every human eye.**

---

## 1. Visual Attention Psychology of Inclusive Staging

Accessible staging helps *all* viewers process information faster:

1. **Luminance Contrast Drives Instant Legibility:** High foreground-to-background contrast reduces saccade fatigue and speeds headline comprehension even in glare or low-brightness displays.
2. **Redundant Ranking Cues Eliminate Ambiguity:** When rank (Hero vs. Support vs. Ambient) uses **size, depth, sharpness, and position**—not color alone—every viewer immediately grasps hierarchy.
3. **Flat Anchor Copy Protects Reading Speed:** Tilted 3D text strains foveal decoding. Keeping essential claims flat in the `COPY` layer guarantees effortless reading on every screen size.

---

## 2. The Five Non-Negotiable Accessibility Standards

| Rule | Exact Standard | Failure Mode to Avoid |
| :--- | :--- | :--- |
| **1. Contrast Ratios** | Body text **≥ `4.5:1`** · Large text **≥ `3:1`** | Low-contrast pale gray captions on off-white or dark navy |
| **2. Descriptive Alt Text** | Write alt text describing **what the composition shows** | Generic `"hero image"` or `"app screenshot"` |
| **3. No Essential Info Only in Tilt** | Keep key claims, prices & CTAs flat in live HTML/copy layer | Burying the only copy inside a steep `rotateY(-20deg)` bitmap |
| **4. Not Color Alone for Ranking** | Combine **scale + depth + blur + shadow + brightness** | Marking the active card only with a green or blue border |
| **5. Small-Screen Legibility** | Keep headlines crisp and readable at **320 px–390 px** mobile width | Microscopic display type that collapses when scaled down |

---

## 3. Deep Dive: Writing Composition Alt Text

Good staging alt text tells a blind or screen-reader user **the product claim AND the visual arrangement** concisely:
- **Weak:** `"Screenshot of dashboard"`
- **Strong:** `"Three layered dark-mode screens of a project management app: a sharp center task board showing 4 active sprints, flanked by dimmed team chat and analytics cards behind it."`

---

## 4. Contrast Quick-Reference Pairing Table

| Stage Polarity | Canvas Bg | Body Text (≥ `4.5:1`) | Muted Subhead (≥ `4.5:1`) | Large Display (≥ `3:1`) |
| :--- | :--- | :--- | :--- | :--- |
| **Dark (`MIDNIGHT GLASS`)** | `#080B12` | `#F8FAFC` (~`18.5:1`) | `#94A3B8` (~`6.8:1`) | `#60A5FA` (~`7.5:1`) |
| **Light (`CLEAN STUDIO`)** | `#F8FAFC` | `#0F172A` (~`16.8:1`) | `#475569` (~`7.0:1`) | `#2563EB` (~`4.9:1`) |

---

## 5. Pre-Flight Quality Checklist

- [ ] **Body Contrast ≥ `4.5:1`:** Verified against exact canvas background hex.
- [ ] **Large Text Contrast ≥ `3:1`:** Checked for headlines and oversized badges.
- [ ] **Composition Alt Text Written:** Describes both hierarchy and UI content clearly.
- [ ] **Zero Tilt-Only Essentials:** Critical headlines, prices, and claims exist flat outside skewed renders.
- [ ] **Multi-Cue Ranking:** Hierarchy uses scale, Z-depth, sharpness, and shadow—never color alone.
- [ ] **Small-Screen Readable:** Headline remains crisp when previewed at mobile width.
