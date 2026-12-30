#!/usr/bin/env python3
"""Smoke test: every preset with 1-3 screens, redaction, upscale warning."""
import os, tempfile
from PIL import Image, ImageDraw
from stage import render, PRESETS

with tempfile.TemporaryDirectory() as d:
    paths = []
    for i, c in enumerate(["#2563eb", "#059669", "#d97706"]):
        im = Image.new("RGB", (1170, 2532), "#f1f5f9")
        g = ImageDraw.Draw(im); g.rectangle([0, 0, 1170, 300], fill=c)
        for y in range(420, 2300, 260): g.rounded_rectangle([60, y, 1110, y + 200], 36, fill="white")
        paths.append(os.path.join(d, f"s{i}.png")); im.save(paths[-1])
    for preset in PRESETS:
        for n in (1, 2, 3):
            out = os.path.join(d, "o.png")
            r = render(paths[:n], out, preset, headline="Track every order",
                       redactions={"s0.png": [[60, 420, 500, 200]]})
            assert Image.open(out).size == (2400, 1350)
            assert not r["warnings"], (preset, n, r["warnings"])
    Image.new("RGB", (100, 200)).save(os.path.join(d, "tiny.png"))
    r = render([os.path.join(d, "tiny.png")], os.path.join(d, "t.png"))
    assert any("upscaled" in w for w in r["warnings"])
    render(paths, "/tmp/sample.png", "midnight", headline="Track every order")
print("OK: 12 renders + upscale warning passed")
