---
name: device-frames-and-mockups
description: Professional visual staging standards for device frames and mockups—frameless cards, minimal bezels, realistic hardware, browser/desktop windows, clay mockups, aspect-ratio integrity, and brand licensing ethics.
module: 21
series: OMNI PEAK — Visual Staging
---

# 21. DEVICE FRAMES AND MOCKUPS

> **Core Doctrine:** A frame is a quiet gallery wall, not a competing painting. The best device frame disappears just enough that the viewer falls immediately into the interface inside it—while honestly representing the exact platform the product actually runs on.

---

## 1. Visual Attention Psychology of Framing Hardware

The human brain uses familiar physical silhouettes (smartphones, laptops, browser windows) as **instant context shortcuts**. Before reading a single word of copy, the frame answers three subconscious questions in under 100 milliseconds:

1. **Where does this live?** (Mobile app, web SaaS, desktop pro tool, or cross-platform system.)
2. **How real is it?** (Accurate aspect ratios, honest platform chrome, and crisp nested radii signal shipped software rather than vaporware.)
3. **Where should my eye rest?** (Overly ornate, shiny, heavily branded frames steal foveal attention away from the UI inside.)

### Honest Staging Principle
- **Honest framing** showcases the true aspect ratio and native platform of the product.
- **Dishonest framing** stretches a 16:9 desktop chart into a tall phone screen, puts a web-only app inside an iOS hardware frame, or uses unlicensed trademarked renders.

---

## 2. The Six Canonical Frame Styles

Choose **exactly one** frame style per scene to maintain unified visual grammar:

| Frame Style | Visual Profile | Best Use Case | Attention Weight |
| :--- | :--- | :--- | :--- |
| **1. Frameless Card** | Clean rounded UI surface, zero hardware chrome | Modern SaaS, design systems, floating hero dashboards | Lowest (100% UI focus) |
| **2. Minimal Generic Bezel** | Thin matte neutral border, zero brand logos/notches | Safe cross-platform mobile/tablet showcases | Very low |
| **3. Realistic Device** | Photorealistic hardware with glass, metal, & shadows | Flagship app launches (*only licensed/official assets*) | High |
| **4. Browser Window** | Minimal tab/address bar, subtle traffic-light dots | Web applications, SaaS portals, interactive landing pages | Low-Medium |
| **5. Desktop Window** | Native OS titlebar chrome with crisp hairline edge | Desktop software, IDEs, creative pro tools | Low-Medium |
| **6. Clay Mockup** | Single-color matte sculpted device shell (zero screen glare) | Editorial product shots, pastel/minimalist showcases | Low (sculptural calm) |

### 2.1 Frameless Card
- **Strengths:** Timeless, ultra-flexible, never looks "dated" when a phone manufacturer releases a new camera bump or notch.
- **Finish:** Pair with **Module 20** nested corner radii (`inner = outer - padding`), `1 px` low-alpha border (`6%–14%`), and **Module 17** `E3–E4` elevation shadow.

### 2.2 Minimal Generic Bezel
- **Strengths:** Universally safe across iOS and Android audiences; zero brand-guideline risk.
- **Finish:** Thin uniform matte frame (`6 px–10 px` on desktop mockups, `8 px–12 px` on mobile mockups) in dark graphite (`#161922`) or soft silver (`#E2E8F0`).

### 2.3 Realistic Device
- **Strict Licensing Rule:** Use **only** official manufacturer design resources (e.g., Apple Design Resources, Google Pixel mockups) or commercially licensed mockup packs.
- **Visual Caution:** Keep metallic rim glares subtle so hardware reflections never overpower the inner UI typography.

### 2.4 Browser Window
- **Anatomy:** Slim `32 px–40 px` top chrome bar containing three quiet dots (muted monochrome or soft low-saturation circles) and a subtle recessed URL pill.
- **Rule:** Never clutter the browser bar with fake bookmarks, browser extensions, or busy notification badges.

### 2.5 Desktop Window
- **Anatomy:** Crisp OS-neutral title bar matching the app's light or dark polarity. Keep toolbar chrome quiet (`brightness: 0.90` relative to canvas content) so the inner workspace stays dominant.

### 2.6 Clay Mockup
- **Anatomy:** Entire device shell rendered in a single matte neutral or pastel hue matching the stage (white clay on off-white studio, slate clay on dark stage, muted blue clay on pastel blue stage).
- **Psychological Effect:** Immediately tells the eye: *"The hardware shape is just context; look directly at the crisp colorful UI glowing on the screen."*

---

## 3. The Four Golden Rules of Device Framing

1. **Match Screenshot Ratio to the Screen Opening — NEVER Stretch:**
   - A `19.5:9` mobile screenshot goes strictly inside a `19.5:9` frame opening.
   - A `16:10` or `16:9` desktop dashboard goes strictly inside a `16:10` or `16:9` browser/laptop opening.
   - If ratios mismatch slightly, **crop excess background padding** or re-export the UI at the exact opening aspect ratio—never apply non-uniform X/Y scaling.
2. **Use One Frame Style Per Scene:**
   - Never mix a photorealistic shiny iPhone with a flat matte clay tablet and a frameless floating web card in the same hero cluster.
   - Exception: **A14 Device Family** scenes may pair desktop + tablet + phone *provided all three share the exact same frame style* (e.g., all Clay, all Minimal Generic, or all Realistic).
3. **Do Not Show a Platform the Product Does Not Support:**
   - Never stage a web-only dashboard inside a mobile App Store phone mockup.
   - Never stage an Android-only APK inside a recognizable iPhone hardware shell.
4. **Check Brand Guidelines Before Using a Maker's Device Imagery:**
   - Always verify manufacturer marketing guidelines (no altering proportions, no overlapping logos across device cutouts, no misleading endorsements).

---

## 4. Production CSS Blueprints

### 4.1 Minimal Browser Window Frame
```css
.omni-browser-frame {
  border-radius: 14px;
  overflow: hidden;
  border: 1px solid rgba(255, 255, 255, 0.10);
  background: #111520;
  box-shadow: var(--omni-e4);
}

.omni-browser-chrome {
  height: 36px;
  padding: 0 14px;
  display: flex;
  align-items: center;
  gap: 7px;
  background: rgba(255, 255, 255, 0.03);
  border-bottom: 1px solid rgba(255, 255, 255, 0.07);
}

.omni-browser-dot {
  width: 9px;
  height: 9px;
  border-radius: 50%;
  background: rgba(255, 255, 255, 0.18);
}

.omni-browser-url {
  margin-left: 12px;
  height: 20px;
  flex: 0 1 220px;
  border-radius: 6px;
  background: rgba(255, 255, 255, 0.05);
}
```

### 4.2 Clay Mobile Mockup Frame
```css
.omni-clay-phone {
  width: 280px;
  padding: 10px;
  border-radius: 40px;
  background: #e9edf3; /* Single-color matte clay shell */
  border: 1px solid rgba(255, 255, 255, 0.85);
  box-shadow:
    inset 0 2px 4px rgba(255, 255, 255, 0.90),
    inset 0 -3px 6px rgba(15, 23, 42, 0.08),
    0 24px 48px rgba(15, 23, 42, 0.12);
}

.omni-clay-screen {
  aspect-ratio: 9 / 19.5;
  width: 100%;
  /* Nested radius formula: outer (40) - padding (10) = 30px */
  border-radius: 30px;
  overflow: hidden;
  object-fit: cover;
}
```

---

## 5. Pre-Flight Quality Checklist

- [ ] **Aspect Ratio Integrity:** Every screenshot matches its frame opening ratio exactly (zero stretching).
- [ ] **Single Frame Style:** Exactly one frame style used across the entire scene.
- [ ] **Platform Honesty:** Frame accurately reflects supported platform(s) only.
- [ ] **Brand Licensing:** Any realistic maker hardware is official or properly licensed.
- [ ] **Nested Radius Math:** Inner screen radius obeys **`inner = outer − padding`** (Module 20).
- [ ] **Quiet Chrome:** Browser/desktop bars never distract from the inner hero UI.
