---
name: screenshot-preparation
description: Professional pre-staging preparation for UI screenshots—2x/3x Retina capture, lossless PNG discipline, clean status bars, ethical solid-fill redaction, exact bounding crops, rounded masks, single-theme discipline, and silhouette differentiation.
module: 25
series: OMNI PEAK — Visual Staging
---

# 25. SCREENSHOT PREPARATION

> **Core Doctrine:** Great lighting and 3D camera angles cannot rescue a blurry, poorly cropped, JPEG-compressed screenshot filled with messy notifications and real personal data. **Garbage in, garbage out.** Prepare every screenshot with editorial discipline before it ever touches the stage.

---

## 1. Visual Attention Psychology of Clean Capture

1. **Resolution Builds Trust:** Crisp `2×` or `3×` Retina typography signals engineered craftsmanship; fuzzy `1×` screenshots immediately scream low effort.
2. **Noise Removal Protects the Hero:** Random `34%` low-battery red icons, chaotic notification counts, and real names act as **cognitive speed bumps** that steal eye fixations away from your product's value.
3. **Ethical Privacy Redaction:** Using **solid fills** (not reversible Gaussian blur) protects real users honestly and cleanly—never leaking readable shapes through weak blur kernels.

---

## 2. The Eight Screenshot Preparation Rules

| Rule | Exact Standard | Why It Matters |
| :--- | :--- | :--- |
| **1. Capture Density** | **`2×` or `3×`** Retina pixel ratio | Keeps `1 px` hairlines and micro-text razor sharp after 3D tilt |
| **2. File Format** | **PNG** for UI; avoid repeated JPEG saves | Prevents mosquito ringing artifacts around crisp text edges |
| **3. Status Bar** | Clean, consistent (`9:41`, full signal, full battery) | Removes nagging visual clutter across multi-screen sets |
| **4. Data & Redaction** | Obvious sample data; **solid fills** (NOT blur) | Protects privacy permanently; looks cleaner than smudgy blur |
| **5. Exact Crop** | Crop strictly to **exact screen bounds** | Prevents stray outer pixels from warping frame borders |
| **6. Corner Rounding** | Round corners with a **clean mask** (`border-radius`/clip) | Eliminates jagged aliased white corners on tilted cards |
| **7. Single Theme** | **One theme per scene** (unless comparing themes) | Prevents chaotic dark/light visual clashes in one stage |
| **8. Distinct Silhouettes** | Pick screens that **differ visibly at small size** | Keeps multi-card clusters readable even as tiny thumbnails |

---

## 3. Deep Dive: Redaction & Sample Data Ethics

### Why Solid Fills Beat Blur Every Time
- **Security:** Light Gaussian blur is frequently reversible via deconvolution. A **solid color fill** matching the UI surface or muted neutral token destroys the underlying text permanently.
- **Aesthetics:** A blurry smudge inside a razor-sharp UI hero looks like a rendering glitch. A clean rounded pill or solid tinted bar looks intentional and editorial.
- **Best Practice:** Whenever possible, populate the staging build with **realistic, obviously fictional sample data** (e.g., *Alex Rivera*, *alex@example.com*, *Acme Studio*).

---

## 4. The Silhouette Thumbnail Test

Before staging 3 to 6 screens together in **A03 Triptych Fan**, **A04 Cascade**, or **A06 Orbit**, shrink all candidate screenshots down to **120 px wide** and squint:
- **Pass:** One screen is a **bold chart**, one is a **grid/list**, one is a **map/media card**—every card has an unmistakable silhouette from across the room.
- **Fail:** Three nearly identical white settings lists stacked next to each other—they blur into one repetitive rectangle.

---

## 5. Pre-Flight Quality Checklist

- [ ] **Sharp Density:** Captured at **`2×` or `3×` DPR**.
- [ ] **Lossless UI Format:** Saved and worked strictly as **PNG** (zero repeated JPEG re-saves).
- [ ] **Status Bar Hygiene:** Time, Wi-Fi, signal, and battery identical across every screen in the set.
- [ ] **Zero Real Personal Data:** Replaced with obvious sample data or permanently redacted with **solid fills** (never blur).
- [ ] **Exact Screen Bounds:** Zero extra desktop wallpaper, cursor arrows, or scrollbar slivers left around edges.
- [ ] **Clean Corner Masking:** Corners masked cleanly rather than crudely erased.
- [ ] **Single Theme Polarity:** All screens match light or dark mode (unless an explicit comparison showcase).
- [ ] **Distinct Silhouettes:** Each screen reads differently even when shrunk to thumbnail size.
