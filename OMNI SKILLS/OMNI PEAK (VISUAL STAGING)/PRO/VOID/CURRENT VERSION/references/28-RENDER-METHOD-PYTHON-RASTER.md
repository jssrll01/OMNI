---
name: render-method-python-raster
description: Default production raster staging pipeline using Pillow, NumPy, OpenCV, and Playwright—9-step compositing sequence, shared camera model corners, premultiplied alpha handling, supersampling, and single-config reproducibility.
module: 28
series: OMNI PEAK — Visual Staging
---

# 28. RENDER METHOD: PYTHON AND RASTER (DEFAULT)

> **Core Doctrine:** Python + raster compositing (`Pillow`, `NumPy`, `OpenCV`, and optional `Playwright` for crisp HTML captures) is the **most reliable, deterministic, artifact-free render pipeline** for visual staging. Every corner coordinate comes from one shared camera model, every edge is supersampled cleanly, and every parameter lives in one single config block.

---

## 1. Core Toolchain

| Library | Exact Responsibility |
| :--- | :--- |
| **`Pillow` (PIL)** | Lossless RGBA I/O, supersampled rounded masks, LANCZOS downsampling, PNG export |
| **`NumPy`** | Vectorized premultiplied alpha math, luminance dimming, vignette ramps, grain synthesis |
| **`OpenCV` (`cv2`)** | Exact homography / 4-corner perspective warping (`warpPerspective`), fast Gaussian blur |
| **`Playwright`** | Optional sharp `2×–3×` HTML/UI screenshot capture feeding cleanly into the raster pipeline |

---

## 2. The Canonical 9-Step Raster Pipeline

Follow this exact sequence every time so shadows, masks, and lighting never fight each other:

1. **Load and validate sources as `RGBA`** — Force `img.convert("RGBA")`; verify exact dimensions and zero corrupt channels.
2. **Apply rounded corner mask at `2×` to `4×` size** — Draw the rounded rectangle mask oversized, then downsample onto the alpha channel for razor-smooth anti-aliased curves.
3. **Apply brightness, saturation, and blur** — Suppress ambient support layers cleanly using Module 18/19 calibration.
4. **Warp with a perspective transform (four destination corners)** — Compute all 4 destination `(x, y)` corners from **one shared camera model** and apply `cv2.warpPerspective`.
5. **Build shadow from the warped alpha, offset and blur it** — Extract the exact warped silhouette alpha, shift along the light-away vector, tint to canvas hue, and Gaussian-blur.
6. **Composite back to front** — Layer `Far Ambient → Shadow → Near Ambient → Shadow → Hero` using **premultiplied alpha** blending.
7. **Add vignette and grain** — Apply subtle `10%–35%` vignette (Module 19) and final **`1%–3%` fine grain** (Module 20).
8. **Downsample with a high-quality filter** — Shrink supersampled canvas (`2×`–`3×`) down to final output width using `Image.Resampling.LANCZOS`.
9. **Export and visually inspect** — Save lossless PNG and inspect corners, text legibility, shadow edges, and dark halos at 100% zoom.

---

## 3. The Four Non-Negotiable Raster Rules

1. **Compute Corner Points From One Shared Camera Model:** Never eyeball 4 corners per card independently. Derive every card's 4 projected corners through a single focal-length / rotation / translation matrix so every card obeys identical vanishing points.
2. **Handle Premultiplied Alpha to Avoid Dark Fringes:** Warping or blurring straight (`unpremultiplied`) RGBA images mixes RGB `0,0,0` transparent pixels into visible edges, creating ugly **dark muddy fringes**. Multiply `RGB *= A` before warping/blurring, and divide back out cleanly afterwards.
3. **Supersample to Remove Jagged Edges:** Render masks, warps, and lines at **`2×` to `4×`**, then downsample with `LANCZOS`.
4. **Keep Parameters in One Config Block:** Place canvas size, camera angles, depth steps, dim levels, blur radii, vignette, and grain inside one single `CONFIG` dict at the top of the script.

---

## 4. Reference Python Skeleton (Premultiplied Alpha + Warp)

```python
import cv2
import numpy as np
from PIL import Image, ImageDraw

CONFIG = {
    "canvas": (1200, 900),
    "supersample": 2,
    "radius": 28,
    "shadow_offset": (18, 36),
    "shadow_blur": 26,
    "shadow_alpha": 0.35,
    "vignette_strength": 0.22,
    "grain_strength": 0.02,
}

def make_rounded_mask(size, radius, ss=4):
    w, h = size
    big = Image.new("L", (w * ss, h * ss), 0)
    draw = ImageDraw.Draw(big)
    draw.rounded_rectangle([0, 0, w * ss - 1, h * ss - 1], radius=radius * ss, fill=255)
    return big.resize((w, h), Image.Resampling.LANCZOS)

def warp_premultiplied_rgba(img_rgba: Image.Image, dst_corners, out_size):
    arr = np.asarray(img_rgba, dtype=np.float32) / 255.0
    rgb, a = arr[..., :3], arr[..., 3:4]
    # Premultiply to eliminate dark edge fringes during interpolation
    premult = np.concatenate([rgb * a, a], axis=-1)

    h, w = arr.shape[:2]
    src = np.float32([[0, 0], [w, 0], [w, h], [0, h]])
    dst = np.float32(dst_corners)
    M = cv2.getPerspectiveTransform(src, dst)
    warped = cv2.warpPerspective(premult, M, out_size, flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_CONSTANT)

    wa = warped[..., 3:4]
    wrgb = np.divide(warped[..., :3], np.maximum(wa, 1e-6))
    out = np.clip(np.concatenate([wrgb, wa], axis=-1) * 255.0, 0, 255).astype(np.uint8)
    return Image.fromarray(out, mode="RGBA")
```

---

## 5. Pre-Flight Quality Checklist

- [ ] **RGBA Validated:** All inputs converted and checked as `RGBA`.
- [ ] **Supersampled Masks:** Rounded corners rasterized at `2×–4×` before resizing.
- [ ] **Shared Camera Model:** All warped corners projected from one unified camera matrix.
- [ ] **Premultiplied Alpha:** Zero dark muddy fringes around tilted card borders.
- [ ] **Matched Shadow Silhouette:** Shadow built directly from the warped card alpha.
- [ ] **Back-to-Front Order:** Composited cleanly with vignette + `1%–3%` grain applied last.
- [ ] **High-Quality Downsample:** Final output downsampled with `LANCZOS` and visually inspected at 100%.
