---
name: failure-modes-and-fixes
description: Diagnostic troubleshooting matrix for all 14 visual staging failure modes—no focal point, flat depth, muddy contrast, clutter, unreadable UI, jagged edges, wrong float, mismatched depth, stretched screenshots, banding, clipped shadows, collapsed 3D, blur halos, and lost thumbnail text—with root causes and surgical fixes.
module: 36
series: OMNI PEAK — Visual Staging
---

# 36. FAILURE MODES AND FIXES

> **Core Doctrine:** When a visual stage feels "off," amateurs randomly crank up saturation, drop shadows, or blur until the image collapses. Professionals **diagnose the exact symptom**, isolate its root physics or psychology cause, and apply **one surgical fix** from this matrix.

---

## 1. Visual Attention Psychology of Defect Detection

The human visual system detects **optical lies** in under 150 ms—often before the viewer can articulate what looks wrong:
- **Competing Focal Points** trigger saccadic ping-pong, draining comprehension.
- **Shadow/Lighting Mismatches** break depth constancy and scream "cheap paste job."
- **Edge Artifacts (Jaggies, Halos, Banding)** instantly signal low-effort export quality.

---

## 2. The 14 Canonical Failure Modes & Surgical Fixes

| # | Failure Symptom | Root Cause | Surgical Fix | Linked Module |
| :-: | :--- | :--- | :--- | :--- |
| **1** | **No focal point** | Equal size, brightness, and sharpness across screens | **Enlarge hero, dim the rest** (`0.45–0.70` brightness + scrim) | Mod 15, 18 |
| **2** | **Looks flat** | Missing occlusion, uniform sizing, weak shadow | **Add overlap (`12%–40%`), a size step, and layered shadows** | Mod 15, 17 |
| **3** | **Looks muddy** | Stacked dark scrims + overly low contrast | **Reduce dim layers, lift background value** slightly | Mod 18 |
| **4** | **Clutter** | Too many cards competing inside tight edges | **Remove cards, add margin** (restore breathing room) | Mod 15 |
| **5** | **UI unreadable** | Extreme tilt angle or low-DPI input bitmap | **Reduce angle, raise resolution** (`2×/3×` source) | Mod 24, 25 |
| **6** | **Jagged edges** | Straight 1× warp with zero edge buffer | **Supersample (`2×–4×`), add transparent padding** | Mod 28 |
| **7** | **Floating wrongly** | Only a wide ambient shadow, zero grounding | **Add contact shadow** tight under bottom edge | Mod 17 |
| **8** | **Mismatched depth** | Different vanishing points or key light angles | **Unify camera and light** into one shared rig | Mod 16, 24 |
| **9** | **Stretched screenshot** | Forced container aspect ratio warping UI | **Restore ratio, crop instead** | Mod 21, 25 |
| **10** | **Banding** | Smooth 8-bit dark gradients with zero dither | **Add fine noise (`1%–3%` grain)** as final pass | Mod 20 |
| **11** | **Clipped shadow** | Default SVG filter region or tight overflow box | **Enlarge container or filter region** (`x="-50%" width="200%"`) | Mod 26, 27 |
| **12** | **3D collapsed** | Parent has `overflow: hidden`, `filter`, or `opacity < 1` | **Remove flattening property from the parent** | Mod 26 |
| **13** | **Halo around blur** | Blur kernel sampling hard image edges | **Oversize then crop** back to exact target bounds | Mod 19, 28 |
| **14** | **Text lost in thumbnail** | Wordy headline or low display-to-canvas scale | **Shorten and enlarge headline** until crisp at `120–240 px` | Mod 33, 35 |

---

## 3. Diagnostic Triage Order (Fastest Path to Clean Renders)

Fix defects strictly from **structural → optical → finish** so you never waste time polishing a broken layout:
1. **Structural First:** `No focal point`, `Clutter`, `Stretched screenshot`, `3D collapsed`.
2. **Optical Second:** `Looks flat`, `Mismatched depth`, `Floating wrongly`, `Looks muddy`, `UI unreadable`.
3. **Finish Third:** `Jagged edges`, `Clipped shadow`, `Halo around blur`, `Banding`, `Text lost in thumbnail`.

---

## 4. Pre-Flight Quality Checklist

- [ ] **Structural Pass:** Zero stretching, zero collapsed 3D parents, zero clutter.
- [ ] **Optical Pass:** Unified camera/light, grounded contact shadows, unmistakable hero.
- [ ] **Finish Pass:** Zero jagged edges, clipped shadows, blur halos, or gradient banding.
