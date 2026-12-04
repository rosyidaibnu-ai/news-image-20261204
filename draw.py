#!/usr/bin/env python3
"""Front page for news-image-20261204: the world on Friday 4 December 2026.

Drawn fresh in this build session with Pillow primitives and DejaVu fonts.
Six stories, all first reported on 4 December 2026: Kim Jong Un returns home
after his first state visit to China; the US Senate grills Nvidia's chief over
AI chips reaching China; India passes its women's reservation and delimitation
bills; the UN appeals for $2.8bn against hunger in the Horn of Africa; the
strongest El Nino on record is set to peak; Gukesh draws game seven of the
World Chess Championship. Output is deterministic: same input, same bytes.
"""
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
PAPER = (247, 243, 230)
INK = (24, 24, 24)
NAVY = (20, 33, 61)
RED = (172, 38, 38)
GOLD = (198, 158, 36)
BLUE = (28, 92, 164)
GREY = (105, 102, 94)
PALE = (232, 226, 209)
SKY = (214, 230, 240)

SERIF = "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf"
SERIF_B = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"


def F(path, size):
    return ImageFont.truetype(path, size)


def flow(d, text, fnt, x, y, max_w, fill=INK, gap=None):
    """Draw wrapped text starting at (x, y); return y after the last line."""
    if gap is None:
        gap = int(fnt.size * 1.32)
    words = text.split()
    lines, cur = [], ""
    for w in words:
        trial = (cur + " " + w).strip()
        if d.textlength(trial, font=fnt) <= max_w:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    for ln in lines:
        d.text((x, y), ln, font=fnt, fill=fill)
        y += gap
    return y


def rule(d, y, x0=36, x1=988, w=2, fill=INK):
    d.line([(x0, y), (x1, y)], fill=fill, width=w)


def kicker(d, x, y, text, size=21):
    d.text((x, y), text, font=F(SANS_B, size), fill=RED)
    return y + 30


def icon_chip(d, cx, cy, r, colour):
    """Round badge with a microchip glyph: for the Nvidia story."""
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=colour)
    s = r * 0.62
    d.rectangle([cx - s, cy - s, cx + s, cy + s], fill=PAPER)
    d.rectangle([cx - s * 0.45, cy - s * 0.45, cx + s * 0.45, cy + s * 0.45], fill=colour)
    for k in (-1, 0, 1):
        d.line([(cx + k * s * 0.55, cy - s), (cx + k * s * 0.55, cy - s - r * 0.28)], fill=colour, width=4)
        d.line([(cx + k * s * 0.55, cy + s), (cx + k * s * 0.55, cy + s + r * 0.28)], fill=colour, width=4)
        d.line([(cx - s, cy + k * s * 0.55), (cx - s - r * 0.28, cy + k * s * 0.55)], fill=colour, width=4)
        d.line([(cx + s, cy + k * s * 0.55), (cx + s + r * 0.28, cy + k * s * 0.55)], fill=colour, width=4)


def icon_dome(d, cx, cy, r, colour):
    """Round badge with a parliament dome: for the India story."""
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=colour)
    d.pieslice([cx - r * 0.55, cy - r * 0.85, cx + r * 0.55, cy + r * 0.25], 180, 360, fill=PAPER)
    d.rectangle([cx - r * 0.62, cy - r * 0.05, cx + r * 0.62, cy + r * 0.08], fill=PAPER)
    for k in (-2, -1, 0, 1, 2):
        d.rectangle([cx + k * r * 0.22 - 3, cy + r * 0.14, cx + k * r * 0.22 + 3, cy + r * 0.55], fill=PAPER)
    d.rectangle([cx - r * 0.62, cy + r * 0.55, cx + r * 0.62, cy + r * 0.66], fill=PAPER)


def icon_bowl(d, cx, cy, r, colour):
    """Round badge with a bowl of grain: for the UN hunger appeal."""
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=colour)
    d.pieslice([cx - r * 0.6, cy - r * 0.25, cx + r * 0.6, cy + r * 0.75], 0, 180, fill=PAPER)
    d.line([(cx - r * 0.35, cy - r * 0.45), (cx - r * 0.15, cy - r * 0.75)], fill=GOLD, width=5)
    d.line([(cx, cy - r * 0.5), (cx, cy - r * 0.8)], fill=GOLD, width=5)
    d.line([(cx + r * 0.35, cy - r * 0.45), (cx + r * 0.15, cy - r * 0.75)], fill=GOLD, width=5)
    d.ellipse([cx - r * 0.18, cy - r * 0.82, cx - r * 0.02, cy - r * 0.66], fill=GOLD)
    d.ellipse([cx - r * 0.06, cy - r * 0.9, cx + r * 0.1, cy - r * 0.74], fill=GOLD)
    d.ellipse([cx + r * 0.08, cy - r * 0.82, cx + r * 0.24, cy - r * 0.66], fill=GOLD)


def icon_sunwave(d, cx, cy, r, colour):
    """Round badge with sun over waves: for the El Nino story."""
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=colour)
    d.ellipse([cx - r * 0.34, cy - r * 0.62, cx + r * 0.34, cy + r * 0.06], fill=GOLD)
    for yy, ww in ((cy + r * 0.28, r * 0.72), (cy + r * 0.52, r * 0.6)):
        d.arc([cx - ww, yy - r * 0.18, cx + ww, yy + r * 0.18], 180, 360, fill=PAPER, width=5)


def icon_chess(d, cx, cy, r, colour):
    """Round badge with a chess pawn on a board strip: for the Gukesh story."""
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=colour)
    d.ellipse([cx - r * 0.22, cy - r * 0.55, cx + r * 0.22, cy - r * 0.11], fill=PAPER)
    d.polygon([(cx - r * 0.34, cy + r * 0.5), (cx - r * 0.12, cy - r * 0.08),
               (cx + r * 0.12, cy - r * 0.08), (cx + r * 0.34, cy + r * 0.5)], fill=PAPER)
    d.rectangle([cx - r * 0.42, cy + r * 0.5, cx + r * 0.42, cy + r * 0.64], fill=PAPER)


def train_scene(d, x0, y0, x1, y1):
    """Lead illustration: armoured train under a Beijing skyline at dawn."""
    d.rectangle([x0, y0, x1, y1], fill=SKY)
    d.ellipse([x1 - 78, y0 + 14, x1 - 18, y0 + 74], fill=GOLD)
    towers = [0.06, 0.22, 0.36, 0.52, 0.68, 0.82, 0.94]
    heights = [0.42, 0.60, 0.50, 0.68, 0.46, 0.58, 0.40]
    for t, h in zip(towers, heights):
        tx = x0 + t * (x1 - x0)
        d.rectangle([tx - 16, y0 + (1 - h) * (y1 - y0) * 0.62, tx + 16, y0 + 0.62 * (y1 - y0)], fill=(122, 143, 168))
    gy = y0 + 0.62 * (y1 - y0)
    d.rectangle([x0, gy, x1, gy + 8], fill=GREY)
    # flag mast on the train roof
    d.line([(x0 + 52, gy - 64), (x0 + 52, gy - 8)], fill=INK, width=4)
    d.polygon([(x0 + 52, gy - 64), (x0 + 104, gy - 50), (x0 + 52, gy - 36)], fill=RED)
    d.ellipse([x0 + 66, gy - 58, x0 + 78, gy - 46], fill=GOLD)
    # the train
    d.rectangle([x0 + 12, gy + 8, x1 - 12, gy + 62], fill=RED)
    for i in range(7):
        wx = x0 + 34 + i * 44
        d.rectangle([wx, gy + 20, wx + 28, gy + 48], fill=PAPER)
    for wx in (x0 + 52, x0 + (x1 - x0) // 2, x1 - 52):
        d.ellipse([wx - 13, gy + 62, wx + 13, gy + 88], fill=INK)
    d.rectangle([x0, y0, x1, y1], outline=NAVY, width=3)
    d.rectangle([x0, y1 - 34, x1, y1], fill=NAVY)
    d.text((x0 + 14, y1 - 30), "ARMOURED TRAIN  ·  AT DAWN",
           font=F(SANS_B, 15), fill=PAPER)


def story(d, x, y, w, icon, colour, tag, head, deck, head_size=30, deck_size=19):
    """One small story: round icon, kicker, headline, deck. Returns bottom y."""
    r = 34
    icon(d, x + r, y + r, r, colour)
    tx = x + 2 * r + 16
    d.text((tx, y + 6), tag, font=F(SANS_B, 18), fill=RED)
    y = flow(d, head, F(SERIF_B, head_size), tx, y + 34, w - (2 * r + 16), gap=int(head_size * 1.12))
    y = flow(d, deck, F(SANS, deck_size), tx, y + 2, w - (2 * r + 16), gap=int(deck_size * 1.3))
    return y


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)

    # Masthead
    d.rectangle([36, 26, 988, 132], fill=NAVY)
    d.text((512, 44), "THE WORLD IN ONE DAY", font=F(SERIF_B, 62), fill=PAPER, anchor="mt")
    d.text((512, 108), "A FRONT PAGE OF THE DAY'S NEWS  ·  DRAWN FOR MAKE.FUN",
           font=F(SANS, 16), fill=(212, 196, 130), anchor="mt")
    # Date line
    d.text((512, 148), "FRIDAY, 4 DECEMBER 2026", font=F(SERIF_B, 44), fill=RED, anchor="mt")
    rule(d, 208)
    rule(d, 214, w=1)

    # Lead story: text left, illustration right
    ly = 236
    kicker(d, 36, ly, "CHINA  ·  NORTH KOREA")
    y = flow(d, "KIM HOME FROM FIRST STATE VISIT TO CHINA", F(SERIF_B, 42), 36, ly + 34, 560, gap=48)
    flow(d, "Kim crosses back by armoured train at dawn; KCNA says ties are at \u201ca new stage\u201d.",
         F(SANS, 24), 36, y + 8, 560, gap=32)
    train_scene(d, 628, 236, 988, 470)
    rule(d, 500, w=2)

    # Middle row: three stories
    my = 524
    col_w = 304
    story(d, 36, my, col_w, icon_chip, BLUE, "USA  ·  TECHNOLOGY",
          "SENATE GRILLS NVIDIA CHIEF", "Senators press Jensen Huang over AI chips said to have reached China.",
          head_size=25, deck_size=17)
    story(d, 360, my, col_w, icon_dome, NAVY, "INDIA  ·  POLITICS",
          "INDIA PASSES WOMEN'S RESERVATION BILLS", "Parliament clears the 132nd Amendment and delimitation bills; 177\u201365.",
          head_size=25, deck_size=17)
    story(d, 684, my, col_w, icon_bowl, GOLD, "AFRICA  ·  AID",
          "UN SEEKS $2.8BN TO FIGHT HUNGER", "Guterres appeals for the Horn of Africa as the risk of famine grows.",
          head_size=25, deck_size=17)
    rule(d, 736, w=2)

    # Bottom row: two stories
    by = 760
    story(d, 36, by, 464, icon_sunwave, RED, "CLIMATE",
          "STRONGEST EL NI\u00d1O EVER SET TO PEAK", "The UN warns the record event peaks in December\u2013January.")
    story(d, 524, by, 464, icon_chess, NAVY, "SPORT  ·  CHESS",
          "GUKESH DRAWS GAME SEVEN", "The world champion holds Sindarov in Geneva; the title race stays level.")
    rule(d, 976, w=2)
    d.text((512, 986), "THE WORLD IN ONE DAY  ·  4 DECEMBER 2026  ·  SIX STORIES, ONE DAY",
           font=F(SANS_B, 15), fill=GREY, anchor="mt")

    img.save("entry.png", optimize=True)
    print("saved entry.png", img.size)


if __name__ == "__main__":
    main()
