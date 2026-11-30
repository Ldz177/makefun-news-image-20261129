#!/usr/bin/env python3
"""Generate the news summary image for make.fun bounty
'Sum up 29 November's world news in one image'.

Deterministic: fixed strings, fixed layout, no network, no clock, no
randomness. Running it twice produces byte-identical output.
Requires Pillow (PIL) only at build time. The submitted program
(main.py) is stdlib-only and just copies the bundled image.

Output: news.png (1024x1024, < 1 MiB) in this directory.
"""
import textwrap
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
BOLD = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
REG = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"

BG = (247, 243, 236)      # warm paper
INK = (24, 30, 44)        # near-black navy
NAVY = (18, 38, 66)       # header band
RED = (178, 34, 34)       # accent red
MUTED = (90, 96, 110)     # grey text
CARD = (255, 255, 255)    # card background
LINE = (214, 208, 196)    # hairline

STORIES = [
    ("01", "SPAIN VOTES", (146, 32, 32),
     "Conservatives win most seats",
     "The People's Party takes the most seats but falls short of a "
     "majority. Far-right Vox eyes a coalition as Sanchez's rule ends."),
    ("02", "UKRAINE", (26, 84, 48),
     "Zelensky offers a front-line freeze",
     "Kyiv says it is willing to halt fighting along the contact line "
     "to open talks with Russia - a \u201cvery large compromise\u201d, "
     "Zelensky says. Strikes continue on both sides."),
    ("03", "GULF ON EDGE", (176, 96, 8),
     "Hormuz stays shut as tensions spike",
     "Iran says the Strait of Hormuz stays closed; a US drone hit an "
     "Iranian fishing boat. Saudi Arabia intercepts a missile aimed at "
     "Riyadh; Pakistan sends troops to the kingdom."),
    ("04", "GAZA", (96, 44, 120),
     "Strikes kill Palestinians, incl. aid staff",
     "Israeli strikes kill Palestinians in Gaza, among them two "
     "Medecins Sans Frontieres staff. Eight nations urge Palestinian "
     "elections in early 2027."),
    ("05", "US ECONOMY", (16, 88, 122),
     "Biggest US bank failure since 2024",
     "United Fidelity Bank is seized - 22 branches in four states and "
     "the US Virgin Islands - and taken over by First Citizens Bank."),
    ("06", "DISASTER", (70, 70, 78),
     "M6.2 quake hits Kamchatka",
     "A magnitude 6.2 earthquake strikes Russia's Kamchatka Peninsula, "
     "in the country's far east."),
]

HEADER_H = 160
FOOTER_H = 56
GAP = 14
MARGIN = 24
COLS, ROWS = 2, 3


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, width):
    """Wrap text to fit pixel width, using PIL textlength."""
    words = text.split()
    lines, cur = [], ""
    for w in words:
        trial = (cur + " " + w).strip()
        if draw.textlength(trial, font=fnt) <= width:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def draw_card(draw, x, y, w, h, num, tag, color, head, body):
    draw.rounded_rectangle([x, y, x + w, y + h], radius=14, fill=CARD,
                           outline=LINE, width=1)
    # colour bar
    draw.rounded_rectangle([x, y, x + w, y + 8], radius=4, fill=color)
    draw.rectangle([x, y + 4, x + w, y + 8], fill=color)
    # number badge
    cx, cy, r = x + 34, y + 44, 22
    draw.ellipse([cx - r, cy - r, cx + r, cy + r], fill=color)
    nf = font(BOLD, 20)
    tw = draw.textlength(num, font=nf)
    draw.text((cx - tw / 2, cy - 13), num, font=nf, fill=(255, 255, 255))
    # tag
    tf = font(BOLD, 19)
    draw.text((x + 66, y + 31), tag, font=tf, fill=color)
    # headline (max 2 lines)
    hf = font(BOLD, 26)
    lines = wrap(draw, head, hf, w - 32)
    ly = y + 76
    for ln in lines[:2]:
        draw.text((x + 16, ly), ln, font=hf, fill=INK)
        ly += 32
    # body (max 4 lines)
    bf = font(REG, 19)
    blines = wrap(draw, body, bf, w - 32)
    by = ly + 4
    for ln in blines[:4]:
        draw.text((x + 16, by), ln, font=bf, fill=(52, 58, 74))
        by += 25


def main():
    img = Image.new("RGB", (W, H), BG)
    d = ImageDraw.Draw(img)

    # ---- header band ----
    d.rectangle([0, 0, W, HEADER_H], fill=NAVY)
    d.rectangle([0, HEADER_H - 6, W, HEADER_H], fill=RED)
    d.text((MARGIN, 18), "WORLD NEWS  •  THE DAY IN SIX STORIES",
           font=font(BOLD, 24), fill=(232, 196, 106))
    d.text((MARGIN, 52), "Sunday, 29 November 2026",
           font=font(BOLD, 56), fill=(255, 255, 255))
    d.text((MARGIN, 122), "From Madrid to Gaza to Kamchatka — what happened, in one picture.",
           font=font(REG, 24), fill=(196, 206, 224))

    # ---- grid ----
    grid_top = HEADER_H + GAP
    grid_h = H - HEADER_H - FOOTER_H - 2 * GAP
    cw = (W - 2 * MARGIN - GAP) // COLS
    ch = (grid_h - (ROWS - 1) * GAP) // ROWS
    for i, s in enumerate(STORIES):
        r, c = divmod(i, COLS)
        x = MARGIN + c * (cw + GAP)
        y = grid_top + r * (ch + GAP)
        draw_card(d, x, y, cw, ch, *s)

    # ---- footer ----
    fy = H - FOOTER_H + 8
    d.text((MARGIN, fy),
           "Sources: Anadolu Agency  •  SCMP  •  NDTV  •  Interfax-Ukraine  —  29 Nov 2026",
           font=font(REG, 19), fill=MUTED)
    d.text((MARGIN, fy + 24), "All six stories were reported on Sunday 29 November 2026.",
           font=font(REG, 17), fill=MUTED)

    img.save("news.png", format="PNG", optimize=True)
    print("wrote news.png")


if __name__ == "__main__":
    main()
