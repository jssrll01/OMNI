---
name: canvas-sizes-and-export
description: Canonical working canvas dimensions, aspect ratios, export format trade-offs (PNG, JPEG 85–92, WebP), and official specification verification rules for visual staging deliverables.
module: 31
series: OMNI PEAK — Visual Staging
---

# 31. CANVAS SIZES AND EXPORT

> **Core Doctrine:** Choosing the right canvas dimensions and export format ensures razor-sharp UI typography, zero awkward platform cropping, and fast load times. Always **design at working scale** and verify current official store/banner specs right before final export.

---

## 1. Canonical Working Canvas Sizes

| Deliverable Type | Working Dimensions (`W × H`) | Aspect Ratio | Primary Use Case |
| :--- | :---: | :---: | :--- |
| **Landscape Hero** | **`2400 × 1350`** | `16:9` | Flagship landing hero banners, product launches |
| **Wide Banner** | **`2400 × 1000`** | `12:5` | Website headers, promotional wide strips |
| **Social Square** | **`1080 × 1080`** | `1:1` | Instagram/LinkedIn/X square feed posts |
| **Social Portrait** | **`1080 × 1350`** | `4:5` | High-performing vertical social feed posts |
| **Story / Vertical** | **`1080 × 1920`** | `9:16` | Stories, Reels/TikTok cover frames |
| **Link Preview (OG)** | **`1200 × 630`** | `~1.91:1` | Open Graph social share cards |
| **Deck Slide** | **`1920 × 1080`** | `16:9` | Pitch decks, keynote presentations |

### Official Store Spec Rule
**App Store, Google Play, and ad-platform screenshot/banner requirements change periodically.** Always check the current official platform specification before final production export (especially safe margins, max file size, and alpha transparency bans).

---

## 2. Export Formats & Trade-Offs

| Format | Transparency | Quality / Compression | Best Staging Use Case |
| :--- | :---: | :--- | :--- |
| **PNG** *(Default)* | **Yes** (Full alpha) | Lossless, razor-sharp UI edges | Master renders, sharp text UI, transparent cutouts |
| **JPEG** | **No** | Quality **`85` to `92`** | Smaller files when full-bleed background has no alpha |
| **WebP** | **Yes** | Lossy or lossless (much smaller) | Final production web delivery and fast hero loads |

### Format Selection Rules
- **Default to PNG** during editing, staging, and archival—never repeatedly re-save UI screenshots as JPEG.
- Use **JPEG (`quality 85–92`)** only at final delivery when no transparency is needed and file size is strictly capped.
- Use **WebP** for modern web pages needing compact transfer size with sharp visual fidelity.

---

## 3. Pre-Flight Quality Checklist

- [ ] **Right Working Size:** Canvas matches target channel dimensions cleanly (e.g., `2400×1350`, `1080×1350`, `1920×1080`).
- [ ] **Official Specs Verified:** Checked current store/platform requirements before final export.
- [ ] **Correct Format:** Exported as lossless **PNG** by default (or **JPEG 85–92** / **WebP** for delivery).
- [ ] **Text Safe Margin:** Headlines and CTAs sit safely inside platform crop margins.
