"""Render the 6 December 2026 newspaper front page (1024x1024 PNG).

Draws "THE WORLD TODAY" with five verified world-news stories plus a
two-item bottom strip. Run:  python3 build_image.py  -> writes news.png
next to this file. Deterministic: two runs produce byte-identical output.
"""

import math
import os
from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))

W, H = 1024, 1024
CREAM = (247, 243, 234)
NAVY = (18, 40, 75)
GOLD = (217, 164, 65)
BEIGE = (233, 227, 212)
INK = (20, 20, 20)
GREY = (96, 96, 96)
WHITE = (255, 255, 255)

SERIF_B = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(text, fnt, max_w):
    """Greedy word wrap; returns a list of lines that fit max_w."""
    words = text.split()
    lines, cur = [], ""
    for word in words:
        trial = f"{cur} {word}".strip()
        if fnt.getlength(trial) <= max_w or not cur:
            cur = trial
        else:
            lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def fit_lines(text, fnt, max_w, max_lines):
    """Wrap text; shrink the font until it fits in max_lines."""
    size = fnt.size
    path = fnt.path
    while size > 16:
        f = font(path, size)
        lines = wrap(text, f, max_w)
        if len(lines) <= max_lines:
            return f, lines
        size -= 1
    f = font(path, size)
    return f, wrap(text, f, max_w)


# --- glyphs (white, drawn inside the navy chip, centred on cx, cy) ---

def glyph_scales(d, cx, cy):
    d.line([(cx, cy - 34), (cx, cy + 30)], fill=WHITE, width=6)
    d.line([(cx - 34, cy - 26), (cx + 34, cy - 26)], fill=WHITE, width=5)
    d.line([(cx - 14, cy + 30), (cx + 14, cy + 30)], fill=WHITE, width=6)
    for sx in (cx - 34, cx + 34):
        d.line([(sx, cy - 26), (sx - 16, cy + 4)], fill=WHITE, width=4)
        d.line([(sx, cy - 26), (sx + 16, cy + 4)], fill=WHITE, width=4)
        d.arc([sx - 16, cy - 4, sx + 16, cy + 22], start=0, end=180,
              fill=WHITE, width=5)
    d.ellipse([cx - 5, cy - 39, cx + 5, cy - 29], fill=WHITE)


def glyph_flame(d, cx, cy):
    pts = [
        (cx, cy - 38), (cx + 12, cy - 18), (cx + 26, cy - 6),
        (cx + 30, cy + 12), (cx + 18, cy + 30), (cx, cy + 36),
        (cx - 18, cy + 30), (cx - 30, cy + 12), (cx - 26, cy - 6),
        (cx - 12, cy - 18),
    ]
    d.polygon(pts, fill=WHITE)
    d.ellipse([cx - 9, cy + 2, cx + 9, cy + 24], fill=NAVY)


def glyph_star(d, cx, cy):
    pts = []
    for i in range(10):
        r = 38 if i % 2 == 0 else 16
        a = math.pi * i / 5 - math.pi / 2
        pts.append((cx + r * math.cos(a), cy + r * math.sin(a)))
    d.polygon(pts, fill=WHITE)


def glyph_burst(d, cx, cy):
    pts = []
    for i in range(16):
        r = 38 if i % 2 == 0 else 20
        a = math.pi * i / 8 - math.pi / 2
        pts.append((cx + r * math.cos(a), cy + r * math.sin(a)))
    d.polygon(pts, fill=WHITE)
    d.ellipse([cx - 10, cy - 10, cx + 10, cy + 10], fill=NAVY)


def glyph_chart(d, cx, cy):
    # Three bars with a falling arrow: casualties toll.
    d.rectangle([cx - 32, cy + 2, cx - 16, cy + 32], fill=WHITE)
    d.rectangle([cx - 8, cy - 10, cx + 8, cy + 32], fill=WHITE)
    d.rectangle([cx + 16, cy - 22, cx + 32, cy + 32], fill=WHITE)
    d.line([(cx - 34, cy - 30), (cx + 34, cy + 6)], fill=GOLD, width=6)
    d.polygon([(cx + 34, cy + 6), (cx + 16, cy + 2), (cx + 30, cy + 18)],
              fill=GOLD)


STORIES = [
    ("Fort Hood shooter executed by firing squad",
     "Nidal Hasan put to death at 1:17 pm; first US firing squad since WWII",
     glyph_scales),
    ("Truck fire in China tunnel kills 26",
     "Blaze traps bus in Fujian tunnel; driver detained after fleeing",
     glyph_flame),
    ("Gunmen kill 8 hostages at Pakistan mine",
     "Australian, 2 South Africans among dead at Barrick's Reko Diq site",
     glyph_star),
    ("MI6: 600,000 Russian troops killed in Ukraine",
     "1.6m casualties in all, 50,000 a month, spy chief tells Doha Forum",
     glyph_chart),
    ("Saudi coalition hits back as Houthis threaten Riyadh",
     "'Decisive response' after missiles aimed at capital and Red Sea port",
     glyph_burst),
]

STRIP = [
    ("China tested space weapon, US admiral says",
     "Orbital shot at a missile 'lifts veil' on space warfare"),
    ("Trump picks Waltz as press secretary",
     "UN ambassador takes the podium from 1 January"),
]


def main():
    img = Image.new("RGB", (W, H), CREAM)
    d = ImageDraw.Draw(img)

    # Masthead band.
    d.rectangle([0, 0, W, 158], fill=NAVY)
    title_f = font(SERIF_B, 62)
    title = "THE WORLD TODAY"
    d.text(((W - title_f.getlength(title)) / 2, 20), title,
           font=title_f, fill=WHITE)
    date_f = font(SANS_B, 27)
    date_line = "S U N D A Y — 6 D E C E M B E R 2 0 2 6"
    d.text(((W - date_f.getlength(date_line)) / 2, 98), date_line,
           font=date_f, fill=GOLD)
    d.rectangle([0, 158, W, 164], fill=GOLD)

    # Five story rows, 142 px each from y=166.
    text_x = 164
    text_w = W - 24 - text_x
    for i, (head, sub, glyph) in enumerate(STORIES):
        y0 = 166 + i * 142
        # Navy chip with white glyph.
        d.rounded_rectangle([24, y0 + 12, 24 + 118, y0 + 12 + 118],
                            radius=18, fill=NAVY)
        glyph(d, 24 + 59, y0 + 12 + 59)
        # Headline (max 2 lines) + sub (1 line).
        head_f, head_lines = fit_lines(head, font(SERIF_B, 37), text_w, 2)
        y = y0 + 12
        for line in head_lines:
            d.text((text_x, y), line, font=head_f, fill=INK)
            y += head_f.size + 9
        sub_f = font(SANS, 23)
        d.text((text_x, y + 6), sub, font=sub_f, fill=GREY)
        # Divider between rows.
        if i < 4:
            d.line([(24, y0 + 142), (W - 24, y0 + 142)], fill=(200, 192, 175),
                   width=2)

    # Bottom strip.
    d.rectangle([0, 880, W, 964], fill=BEIGE)
    d.rectangle([0, 880, W, 884], fill=GOLD)
    half = W // 2
    for j, (head, sub) in enumerate(STRIP):
        x0 = 24 if j == 0 else half + 24
        avail = half - 48 - 18
        d.ellipse([x0, 906, x0 + 12, 918], fill=NAVY)
        tx = x0 + 18
        head_f, _ = fit_lines(head, font(SANS_B, 21), avail, 1)
        d.text((tx, 894), head, font=head_f, fill=NAVY)
        sub_f, sub_lines = fit_lines(sub, font(SANS, 17), avail, 2)
        sy = 922
        for line in sub_lines:
            d.text((tx, sy), line, font=sub_f, fill=GREY)
            sy += sub_f.size + 3

    # Footer.
    foot_f = font(SANS, 18)
    footer = "Compiled from wire reports • Sunday 6 December 2026"
    d.text(((W - foot_f.getlength(footer)) / 2, 978), footer,
           font=foot_f, fill=GREY)

    out = os.path.join(HERE, "news.png")
    img.save(out, format="PNG", optimize=True)
    print(f"wrote {out} ({os.path.getsize(out)} bytes)")


if __name__ == "__main__":
    main()
