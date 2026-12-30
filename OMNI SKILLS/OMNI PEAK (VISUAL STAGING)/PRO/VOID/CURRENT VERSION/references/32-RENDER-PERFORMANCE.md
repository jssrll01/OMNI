---
name: render-performance
description: High-speed visual staging rendering optimizations—pre-resizing sources before heavy effects, downscaled large blurs, layer caching across slide sets, and disciplined 2x supersampling.
module: 32
series: OMNI PEAK — Visual Staging
---

# 32. RENDER PERFORMANCE

> **Core Doctrine:** Fast staging pipelines encourage better design—because when a full render finishes in 0.8 seconds instead of 18 seconds, you actually inspect, iterate, and refine the lighting honestly instead of settling for "good enough."

---

## 1. The Four Core Performance Rules

| Rule | Exact Optimization | Why It Works Without Hurting Quality |
| :--- | :--- | :--- |
| **1. Resize Before Heavy Effects** | Downsize oversized `4K/5K` source PNGs to the **needed target size** *before* applying warp, blur, or tone filters | Eliminates wasted CPU/RAM work on discarded pixels |
| **2. Downscale Large Blurs** | Compute heavy Gaussian blurs (`10 px+`) on a `0.5×` or `0.25×` copy, then upscale smoothly back | Blurs destroy high-frequency detail anyway—upscaled blur is visually identical and **`4×–16×` faster** |
| **3. Reuse Shared Layers** | Cache background gradients, glow pools, vignettes, grain overlays, and identical shadow masks across a slide set | Renders an entire 6-slide App Store panorama set in a fraction of the time |
| **4. Keep Supersampling at `2×`** | Default supersampling to **`2×`** unless ultra-fine diagonal edges or tiny hairlines genuinely need `3×` or `4×` | `2×` removes visible jaggies cleanly while cutting memory by **`4×` vs `4×` SS** |

---

## 2. Fast Downscaled Blur Pattern (Python / Pillow)

```python
from PIL import Image, ImageFilter

def fast_large_blur(img: Image.Image, radius: float, downscale: int = 2) -> Image.Image:
    if radius < 6 or downscale <= 1:
        return img.filter(ImageFilter.GaussianBlur(radius=radius))
    w, h = img.size
    small = img.resize((max(1, w // downscale), max(1, h // downscale)), Image.Resampling.BILINEAR)
    blurred = small.filter(ImageFilter.GaussianBlur(radius=radius / downscale))
    return blurred.resize((w, h), Image.Resampling.BILINEAR)
```

---

## 3. Pre-Flight Quality Checklist

- [ ] **Pre-Sized Sources:** Input images resized to target dimensions before heavy filters.
- [ ] **Downscaled Large Blurs:** Heavy ambient/background blurs (`10 px+`) computed on a downscaled buffer.
- [ ] **Layer Caching Enabled:** Shared backgrounds, grain, vignettes, and shadows reused across multi-slide sets.
- [ ] **Supersampling Disciplined:** Kept at **`2×`** unless thin edges clearly show aliasing.
