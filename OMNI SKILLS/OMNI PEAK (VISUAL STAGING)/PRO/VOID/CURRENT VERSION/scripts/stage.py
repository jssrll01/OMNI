#!/usr/bin/env python3
"""Stage 1-3 screenshots into one showcase PNG. Needs Pillow and NumPy.
  python stage.py hero.png [left.png] [right.png] -o out.png [--preset midnight]
"""
import argparse, json, math, os, sys
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageEnhance, ImageColor, ImageChops

PRESETS = {  # bg top, bg bottom, glow, text, shadow alpha, side brightness
    "midnight": ("#111827", "#05070c", "#2563eb", "#f8fafc", .55, .70),
    "studio":   ("#ffffff", "#e8ecf2", "#ffffff", "#0f172a", .22, .94),
    "aurora":   ("#1e1b4b", "#0b1023", "#7c3aed", "#f8fafc", .50, .72),
    "mono":     ("#262626", "#0a0a0a", "#737373", "#fafafa", .55, .65),
}
SS = 2

def rgb(c): return ImageColor.getrgb(c)

def luminance(c):
    v = [x / 255 for x in c[:3]]
    v = [x / 12.92 if x <= .04045 else ((x + .055) / 1.055) ** 2.4 for x in v]
    return .2126 * v[0] + .7152 * v[1] + .0722 * v[2]

def contrast(a, b):
    hi, lo = sorted((luminance(a), luminance(b)), reverse=True)
    return (hi + .05) / (lo + .05)

def background(w, h, top, bottom, glow):
    t = np.linspace(0, 1, h)[:, None, None]
    a = np.array(rgb(top)) * (1 - t) + np.array(rgb(bottom)) * t
    a = np.repeat(a, w, axis=1)
    y, x = np.mgrid[0:h, 0:w]
    g = np.clip(1 - np.hypot((x - w * .5) / (w * .45), (y - h * .45) / (h * .55)), 0, 1)[..., None] ** 2 * .28
    a = a * (1 - g) + np.array(rgb(glow)) * g
    return Image.fromarray(a.astype(np.uint8)).convert("RGBA")

def redact(img, boxes):
    d = ImageDraw.Draw(img)
    for x, y, w, h in boxes:
        d.rectangle([x, y, x + w - 1, y + h - 1], fill=(100, 116, 139, 255))
    return img

def rounded(img, radius):
    w, h = img.size
    m = Image.new("L", (w * 2, h * 2), 0)
    ImageDraw.Draw(m).rounded_rectangle([0, 0, w * 2 - 1, h * 2 - 1], radius * 2, fill=255)
    m = m.resize((w, h), Image.LANCZOS)
    img.putalpha(ImageChops.multiply(img.getchannel("A"), m))
    ImageDraw.Draw(img).rounded_rectangle([0, 0, w - 1, h - 1], radius, outline=(148, 163, 184, 110), width=SS)
    return img

def tilt(img, yaw, pad=4):
    """One shared camera: rotate about the vertical axis, project, premultiplied warp."""
    if not yaw: return img
    w, h = img.size
    f, c, s = 3.2 * max(w, h), math.cos(math.radians(yaw)), math.sin(math.radians(yaw))
    dst = []
    for x, y in [(-w/2, -h/2), (w/2, -h/2), (w/2, h/2), (-w/2, h/2)]:
        k = f / (f + x * s)
        dst.append((x * c * k, y * k))
    mx, my = min(p[0] for p in dst) - pad, min(p[1] for p in dst) - pad
    dst = [(x - mx, y - my) for x, y in dst]
    out = (math.ceil(max(p[0] for p in dst)) + pad, math.ceil(max(p[1] for p in dst)) + pad)
    src = [(0, 0), (w, 0), (w, h), (0, h)]
    A, b = [], []
    for (x, y), (u, v) in zip(dst, src):
        A += [[x, y, 1, 0, 0, 0, -u*x, -u*y], [0, 0, 0, x, y, 1, -v*x, -v*y]]
        b += [u, v]
    coef = np.linalg.solve(np.array(A, float), np.array(b, float))
    return img.convert("RGBa").transform(out, Image.PERSPECTIVE, tuple(coef), Image.BICUBIC).convert("RGBA")

def shadow(canvas, layer, x, y, blur, dy, alpha):
    pad, q = blur * 3, 4
    m = Image.new("L", (layer.width + pad * 2, layer.height + pad * 2), 0)
    m.paste(layer.getchannel("A"), (pad, pad))
    small = m.resize((max(1, m.width // q), max(1, m.height // q))).filter(ImageFilter.GaussianBlur(blur / q))
    m = small.resize(m.size).point(lambda v: int(v * alpha))
    black = Image.new("RGBA", m.size, (0, 0, 0, 255)); black.putalpha(m)
    composite(canvas, black, x - pad, y - pad + dy)

def composite(canvas, layer, x, y):
    full = Image.new("RGBA", canvas.size, (0, 0, 0, 0))
    full.paste(layer, (x, y))
    canvas.alpha_composite(full)

def font(size, path=None):
    for p in [path, "DejaVuSans-Bold.ttf", "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",
              "arialbd.ttf", "/system/fonts/Roboto-Regular.ttf"]:
        if not p: continue
        try: return ImageFont.truetype(p, size)
        except OSError: pass
    sys.exit("No font found. Pass --font /path/to/font.ttf")

def render(paths, out, preset="midnight", size=(2400, 1350), headline=None, yaw=10,
           redactions=None, font_path=None):
    if not 1 <= len(paths) <= 3: sys.exit("Give 1 to 3 screenshots (hero first).")
    top, bot, glow, text, sh_a, dim = PRESETS[preset]
    W, H = size[0] * SS, size[1] * SS
    canvas = background(W, H, top, bot, glow)
    report = {"output": out, "size": list(size), "preset": preset, "warnings": []}
    srcs = []
    for i, p in enumerate(paths):
        im = Image.open(p).convert("RGBA")
        boxes = (redactions or {}).get(os.path.basename(p), [])
        srcs.append(redact(im, boxes))
    head_h = int(H * .19) if headline else int(H * .07)
    margin = int(H * .08)
    avail_h, avail_w = H - head_h - margin, int(W * .90)
    scales, overlap = [1.0, .82, .82], .16
    # natural sizes at full available height, then one global fit to width
    sizes = [(s.width * avail_h * scales[i] / s.height, avail_h * scales[i]) for i, s in enumerate(srcs)]
    total = sizes[0][0] + sum(w * (1 - overlap) for w, _ in sizes[1:])
    fit = min(1.0, avail_w / total)
    sizes = [(max(1, round(w * fit)), max(1, round(h * fit))) for w, h in sizes]
    hw = sizes[0][0]
    left = sizes[1][0] * (1 - overlap) if len(srcs) > 1 else 0
    right = sizes[2][0] * (1 - overlap) if len(srcs) > 2 else 0
    hx = (W - (left + hw + right)) / 2 + left
    xs = [hx]
    if len(srcs) > 1: xs.append(hx - left)
    if len(srcs) > 2: xs.append(hx + hw - sizes[2][0] * overlap)
    for i in list(range(1, len(srcs))) + [0]:  # sides first, hero last
        w, h = sizes[i]
        factor = w / srcs[i].width / SS
        if factor > 1.001:
            report["warnings"].append(f"{os.path.basename(paths[i])} upscaled {factor:.2f}x; use a larger capture")
        card = rounded(srcs[i].resize((w, h), Image.LANCZOS), int(min(w, h) * .055))
        if i:
            a = card.getchannel("A")
            card = ImageEnhance.Brightness(card.convert("RGB")).enhance(dim)
            card = ImageEnhance.Color(card).enhance(.75).convert("RGBA"); card.putalpha(a)
        layer = tilt(card, 0 if not i else (-yaw if i == 1 else yaw))
        x = round(xs[i] - (layer.width - w) / 2)
        y = round(head_h + (avail_h - layer.height) / 2)
        shadow(canvas, layer, x, y, blur=(28 if i == 0 else 16) * SS,
               dy=(30 if i == 0 else 16) * SS, alpha=sh_a * (1 if i == 0 else .75))
        composite(canvas, layer, x, y)
    if headline:
        d = ImageDraw.Draw(canvas)
        fs = int(H * .060)
        f = font(fs, font_path)
        while d.textlength(headline, font=f) > W * .88 and fs > 20:
            fs -= 4; f = font(fs, font_path)
        tw = d.textlength(headline, font=f)
        xy = ((W - tw) / 2, (head_h - fs) / 2)
        box = tuple(int(v) for v in d.textbbox(xy, headline, font=f))
        under = canvas.crop(box).resize((1, 1), Image.BOX).getpixel((0, 0))
        ratio = contrast(rgb(text), under)
        report["headline_contrast"] = round(ratio, 2)
        if ratio < 4.5: report["warnings"].append(f"headline contrast {ratio:.2f} below 4.5")
        if fs / SS * 360 / size[0] < 11:
            report["warnings"].append("headline too small on a 360px-wide phone; shorten it")
        d.text(xy, headline, font=f, fill=rgb(text))
    canvas.resize(size, Image.LANCZOS).convert("RGB").save(out, "PNG")
    return report

def main():
    a = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    a.add_argument("screens", nargs="+", help="hero first, then left, then right")
    a.add_argument("-o", "--out", default="stage.png")
    a.add_argument("--preset", choices=PRESETS, default="midnight")
    a.add_argument("--size", default="2400x1350", help="WIDTHxHEIGHT")
    a.add_argument("--headline")
    a.add_argument("--yaw", type=float, default=10, help="side card angle, 0 = flat")
    a.add_argument("--redact", help='JSON file: {"hero.png": [[x,y,w,h]]} in source pixels')
    a.add_argument("--font")
    n = a.parse_args()
    size = tuple(int(v) for v in n.size.lower().split("x"))
    red = json.load(open(n.redact)) if n.redact else None
    if red:
        unknown = set(red) - {os.path.basename(p) for p in n.screens}
        if unknown: sys.exit(f"Redaction names match no input: {sorted(unknown)}")
    print(json.dumps(render(n.screens, n.out, n.preset, size, n.headline, n.yaw, red, n.font), indent=2))

if __name__ == "__main__":
    main()
