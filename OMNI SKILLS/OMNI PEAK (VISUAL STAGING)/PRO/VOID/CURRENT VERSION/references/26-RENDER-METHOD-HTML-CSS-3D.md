---
name: render-method-html-css-3d
description: Exact HTML and CSS 3D staging pipeline for rendering crisp screenshots into showcase images—preserve-3d hierarchy, canonical hero/support/ambient classes, flattening gotchas, headless browser capture, font/image wait rules, and 2x–3x DPR export.
module: 26
series: OMNI PEAK — Visual Staging
---

# 26. RENDER METHOD: HTML AND CSS 3D (SCREENSHOT TO IMAGE)

> **Core Doctrine:** HTML and CSS 3D give you mathematical precision, instant token restyling, and razor-sharp vector text—**provided you obey browser stacking-context laws**. One misplaced `filter`, `opacity < 1`, or `overflow: hidden` on a `preserve-3d` parent silently crushes your entire 3D stage flat as a pancake.

---

## 1. Canonical HTML & CSS 3D Structure

This exact baseline establishes a clean three-plane stage driven by perspective depth:

```css
.stage {
  perspective: 1800px;
}

.scene {
  transform-style: preserve-3d;
  transform: rotateX(8deg) rotateY(-16deg);
}

.card {
  position: absolute;
  border-radius: 28px;
  backface-visibility: hidden;
}

.hero {
  transform: translateZ(120px);
  box-shadow: 0 40px 80px rgb(0 0 0 / 0.35);
}

.support {
  transform: translateZ(0) scale(0.84);
  filter: brightness(0.84);
}

.ambient {
  transform: translateZ(-160px) scale(0.70);
  filter: brightness(0.55) blur(6px);
}
```

### Minimal Matching HTML Skeleton
```html
<div class="stage">
  <div class="scene">
    <img class="card ambient" src="ambient.png" alt="Ambient screen" />
    <img class="card support" src="support.png" alt="Support screen" />
    <img class="card hero"    src="hero.png"    alt="Hero screen" />
  </div>
</div>
```

---

## 2. Critical 3D Flattening Gotchas (Read Before Debugging)

Under the CSS Transforms Level 2 specification, the following properties on a **`transform-style: preserve-3d` parent** force the browser to flatten all 3D children into a single 2D bitmap plane (`transform-style: flat`):

| Property on `preserve-3d` Parent | Result | Mandatory Fix |
| :--- | :--- | :--- |
| **`filter: ...` (blur, brightness, etc.)** | **Flattens entire 3D scene** | Move `filter` strictly onto **leaf cards** (`.support`, `.ambient`). |
| **`opacity < 1`** | **Flattens entire 3D scene** | Keep `opacity: 1` on `.scene`; apply scrim/brightness on leaf cards. |
| **`overflow` other than `visible`** | **Flattens entire 3D scene** | Keep `overflow: visible` on `.scene`; clip on outer `.stage` or leaf card. |
| **`mask` / `clip-path`** | **Flattens entire 3D scene** | Apply masks strictly to leaf cards or an outer 2D wrapper outside `.stage`. |
| **Missing `preserve-3d` on intermediate div** | Breaks Z-depth pass-through | Set **`transform-style: preserve-3d`** on **every** level that must stay in 3D. |

---

## 3. Headless Browser Capture Pipeline (Sharp Export)

### Why You Should NOT Use DOM-to-Canvas Libraries
JavaScript DOM-to-canvas libraries (like `html2canvas`) frequently misrender CSS `perspective`, `preserve-3d` Z-sorting, `backdrop-filter`, complex `box-shadow` stacks, and `mask-image` gradients.

**Professional Standard:** Export directly via a **headless Chromium browser** (Playwright or Puppeteer) with `deviceScaleFactor: 2` or `3`.

### Production Playwright Capture Script (Node.js)
```javascript
import { chromium } from "playwright";

const browser = await chromium.launch();
const page = await browser.newPage({
  viewport: { width: 1200, height: 900 },
  deviceScaleFactor: 2, // Use 2 or 3 for Retina-sharp export
});

await page.goto(`file://${process.cwd()}/stage.html`, { waitUntil: "networkidle" });

// 1. Wait for all custom web fonts to finish loading
await page.evaluate(() => document.fonts.ready);

// 2. Wait for all <img> assets to decode cleanly
await page.evaluate(async () => {
  const imgs = Array.from(document.querySelectorAll("img"));
  await Promise.all(
    imgs.map((img) =>
      img.complete ? img.decode().catch(() => {}) : new Promise((res) => { img.onload = img.onerror = res; })
    )
  );
});

// 3. Capture lossless PNG
await page.screenshot({ path: "stage-export-2x.png", type: "png" });
await browser.close();
```

---

## 4. Pre-Flight Quality Checklist

- [ ] **Exact Depth Stack:** `.stage` sets `perspective: 1800px`, `.scene` sets `transform-style: preserve-3d`.
- [ ] **No Flattening Parents:** Zero `filter`, `opacity < 1`, non-`visible` `overflow`, or `mask` placed on any `preserve-3d` parent container.
- [ ] **Effects on Leaves Only:** `brightness()`, `blur()`, `box-shadow`, and `mask` live exclusively on leaf `.card` elements.
- [ ] **Every 3D Level Preserved:** Nested wrapper divs that participate in Z-depth carry `transform-style: preserve-3d`.
- [ ] **Headless Browser Export:** Rendered with Playwright/Puppeteer (never broken DOM-to-canvas hacks).
- [ ] **Asset Wait Verified:** Script explicitly awaits `document.fonts.ready` and image decoding before screenshot.
- [ ] **High-DPR Export:** `deviceScaleFactor` set to **`2` or `3`** and exported as lossless **PNG**.
