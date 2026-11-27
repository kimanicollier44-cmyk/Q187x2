#!/usr/bin/env python3
"""Generate the Q187x2 cover pic: 2736x912 PNG.

Darion's house style — dark grid background, bold title block on the
left, a quantum-orbit emblem on the right, lane chips below the title.
Pure PIL, deterministic (fixed seed), no external assets.
"""
import random
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

W, H = 2736, 912
OUT = Path(__file__).resolve().parent / "assets" / "cover.png"

CYAN = (0, 229, 255)
VIOLET = (160, 110, 255)
LIGHT = (140, 160, 255)
GOLD = (255, 196, 64)


def font(size, bold=True):
    path = ("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf" if bold
            else "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf")
    try:
        return ImageFont.truetype(path, size)
    except OSError:
        return ImageFont.load_default()


def fit_font(draw, text, max_width, start_size):
    size = start_size
    while size > 20 and draw.textlength(text, font=font(size)) > max_width:
        size -= 2
    return font(size)


def chip(draw, x, y, label, colour, fnt, height=62):
    tw = draw.textlength(label, font=fnt)
    draw.rounded_rectangle([x, y, x + tw + 42, y + height], radius=14,
                           outline=colour, width=4, fill=(10, 18, 40))
    draw.text((x + 21, y + 13), label, font=fnt, fill=(255, 255, 255))
    return x + tw + 42 + 20


def main():
    rng = random.Random(20261127)
    img = Image.new("RGB", (W, H), (5, 8, 18))
    draw = ImageDraw.Draw(img, "RGBA")

    # dark grid
    for x in range(0, W, 76):
        draw.line([(x, 0), (x, H)], fill=(28, 40, 78, 110), width=2)
    for y in range(0, H, 76):
        draw.line([(0, y), (W, y)], fill=(28, 40, 78, 110), width=2)

    # sparse star field
    for _ in range(700):
        x, y = rng.uniform(0, W), rng.uniform(0, H)
        r = rng.choice([1, 1, 2])
        tone = rng.randint(110, 210)
        draw.ellipse([x - r, y - r, x + r, y + r],
                     fill=(tone - 25, tone - 5, tone, 160))

    # accent bars
    draw.rectangle([0, 0, W, 10], fill=VIOLET)
    draw.rectangle([0, H - 10, W, H], fill=CYAN)

    # Quantum orbit emblem, right side: nucleus + three orbit rings
    cx, cy = 2330, 380
    for rr, col in [(320, VIOLET), (264, LIGHT), (208, CYAN)]:
        draw.ellipse([cx - rr, cy - int(rr * 0.62), cx + rr, cy + int(rr * 0.62)],
                     outline=col + (190,), width=6)
    for rr, alpha in [(84, 40), (60, 70)]:
        draw.ellipse([cx - rr, cy - rr, cx + rr, cy + rr],
                     outline=GOLD + (alpha,), width=5)
    draw.ellipse([cx - 42, cy - 42, cx + 42, cy + 42], fill=GOLD)

    # Title block, left
    draw.text((104, 70), "Q187x2", font=font(230), fill=(255, 255, 255))
    subtitle = "374 Divisions \u2014 87 Quantum Repos Merged + 287 More To Create"
    draw.text((110, 330), subtitle,
              font=fit_font(draw, subtitle, 1760, 62), fill=CYAN)
    draw.text((110, 420),
              "SIx Core \u2022 Argon 4 DECIDER",
              font=font(48, bold=False), fill=(198, 212, 255))
    draw.text((110, 492),
              "374 divisions, one engine \u2014 Q187-001 to Q187-374",
              font=font(40, bold=False), fill=(255, 255, 255))

    # lane chips — three rows, all 14 lanes
    cf = font(34)
    rows = [
        (("ALGORITHMS", VIOLET), ("ERROR CORRECTION", LIGHT),
         ("QUANTUM INFO", CYAN), ("HARDWARE", GOLD),
         ("PHOTONICS + NETWORKS", VIOLET)),
        (("SENSING", LIGHT), ("MATERIALS + MANY-BODY", CYAN),
         ("QUANTUM AI", GOLD), ("CRYPTO + SECURITY", VIOLET),
         ("SIMULATION", LIGHT)),
        (("FRONTIER", CYAN), ("ADJACENT", GOLD),
         ("CHEMISTRY + SIM", VIOLET), ("CONTROL + SOFTWARE", LIGHT)),
    ]
    y = 580
    for row in rows:
        x = 110
        for label, col in row:
            x = chip(draw, x, y, label, col, cf)
        y += 84

    # bottom line
    draw.text((110, 848),
              "Offline deterministic core - O(1) routing - sha256 cycle "
              "receipt - by Darion Kellar",
              font=font(36, bold=False), fill=(150, 170, 220))

    OUT.parent.mkdir(parents=True, exist_ok=True)
    img.save(OUT)
    print(OUT, img.size)


if __name__ == "__main__":
    main()
