#!/usr/bin/env python3
"""make_og.py — og.png 1200x630 for the Brass Monkey Bread Co. demo host.
Lane painter pattern (deannas/honey-bistro lineage): palette = site CSS tokens,
every text line width-measured and asserted before save (jeyas lesson: shorten
the line, never shrink tracking). Cold-midnight band = the brass-monkey weather."""
import os
from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "public", "og.png")

W, H = 1200, 630
COLD = (19, 28, 40)      # --cold
CREAM = (243, 236, 217)  # --cold-ink
CREAM2 = (200, 192, 171) # --cold-ink2
BRASS = (168, 117, 36)
BRASS_HI = (201, 150, 62)

def F(size, bold=False, italic=False):
    cands = []
    if bold:
        cands += ["/System/Library/Fonts/Supplemental/Iowan Old Style Bold.ttf",
                  "/System/Library/Fonts/Supplemental/Times New Roman Bold.ttf"]
    elif italic:
        cands += ["/System/Library/Fonts/Supplemental/Iowan Old Style Italic.ttf",
                  "/System/Library/Fonts/Supplemental/Times New Roman Italic.ttf"]
    cands += ["/System/Library/Fonts/Supplemental/Iowan Old Style Roman.ttf",
              "/System/Library/Fonts/Supplemental/Times New Roman.ttf"]
    for c in cands:
        if os.path.exists(c):
            try:
                return ImageFont.truetype(c, size)
            except OSError:
                continue
    return ImageFont.load_default()

def MONO(size):
    for c in ["/System/Library/Fonts/Menlo.ttc", "/System/Library/Fonts/Monaco.ttf"]:
        if os.path.exists(c):
            try:
                return ImageFont.truetype(c, size)
            except OSError:
                continue
    return ImageFont.load_default()

def tracked(draw, xy, text, font, fill, tracking, maxw):
    x, y = xy
    width = 0
    for ch in text:
        w = draw.textlength(ch, font=font)
        width += w + tracking
    width -= tracking
    assert width <= maxw, f"line too wide ({width:.0f} > {maxw}): {text!r}"
    cx, cy = x, y
    for ch in text:
        draw.text((cx, cy), ch, font=font, fill=fill)
        cx += draw.textlength(ch, font=font) + tracking
    return width

img = Image.new("RGB", (W, H), COLD)
d = ImageDraw.Draw(img)

# brass top rule + brass dot mark
d.rectangle([0, 0, W, 7], fill=BRASS)
d.ellipse([84, 96, 124, 136], fill=BRASS)
d.ellipse([92, 104, 108, 120], fill=BRASS_HI)

tracked(d, (146, 102), "BRASS MONKEY BREAD CO.", MONO(24), CREAM, 5.5, 640)
tracked(d, (84, 176), "POINT BREEZE  \u00b7  PHILADELPHIA  \u00b7  OPENING SOON", MONO(21), BRASS_HI, 2.5, 1030)

d.text((84, 226), "Breads and baked goods", font=F(92, bold=True), fill=CREAM)
d.text((84, 328), "to warm your soul.", font=F(92, bold=True), fill=CREAM)

d.text((84, 448), "100% sourdough. No commercial yeast, ever.", font=F(34, italic=True), fill=CREAM2)
tracked(d, (84, 506), "SELL-OUT POP-UPS ACROSS PHILADELPHIA  \u2014  FIRST STOREFRONT AT 20TH & DICKINSON", MONO(19), CREAM2, 1.5, 1032)

d.rectangle([0, H - 10, W, H], fill=BRASS)

img.save(OUT, "PNG", optimize=True)
print("wrote", OUT, os.path.getsize(OUT), "bytes")
