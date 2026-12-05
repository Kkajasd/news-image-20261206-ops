#!/usr/bin/env python3
"""Draw the news-image-20261206-ops front page with Pillow (stdlib + PIL only).

One 1024x1024 newspaper front page summing up Sunday 6 December 2026:
a big dated masthead, a lead Gambia election panel, and four smaller
panels (Waltz, Israel, Indonesia, chess) plus a footer ticker. Every story
names its source and the date 6 December 2026 on the page; see SOURCES.md.
Deterministic: fixed layout, fixed fonts, no timestamps, no randomness.
Run:  python3 tools/draw_frontpage.py   (writes entry.png next to main.ts)
"""

import math
import os
from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
OUT = os.path.join(ROOT, "entry.png")

W, H = 1024, 1024
PAPER = (248, 244, 232)
CARD = (255, 253, 246)
INK = (22, 21, 19)
RED = (164, 31, 31)
BLUE = (29, 78, 137)
GOLD = (201, 147, 39)
GOLD_DARK = (150, 105, 20)
GREY = (90, 86, 78)
LIGHT_GREY = (210, 205, 190)
TEAL = (31, 110, 110)

SERIF_B = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SERIF = "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf"
SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, max_w):
    """Greedy word wrap; returns list of lines that fit max_w."""
    words = text.split()
    lines, cur = [], ""
    for word in words:
        trial = f"{cur} {word}".strip()
        if draw.textlength(trial, font=fnt) <= max_w or not cur:
            cur = trial
        else:
            lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def text_block(draw, x, y, lines, fnt, fill=INK, leading=None, align="left"):
    """Draw lines of text; returns y just below the last line."""
    lh = leading or int(fnt.size * 1.22)
    for line in lines:
        if align == "center":
            w = draw.textlength(line, font=fnt)
            draw.text((x - w / 2, y), line, font=fnt, fill=fill)
        else:
            draw.text((x, y), line, font=fnt, fill=fill)
        y += lh
    return y


def rule(draw, x0, y, x1, color=INK, width=2):
    draw.line([(x0, y), (x1, y)], fill=color, width=width)


def panel(draw, x, y, w, h, accent=RED):
    """A card with a thick accent top bar and a thin ink border."""
    draw.rectangle([x, y, x + w, y + h], fill=CARD, outline=INK, width=2)
    draw.rectangle([x, y, x + w, y + 8], fill=accent)


def kicker(draw, x, y, label, color=RED):
    draw.text((x, y), label, font=font(SANS_B, 17), fill=color)


def source_line(draw, x, y, text):
    draw.text((x, y), text, font=font(SANS_B, 14), fill=GREY)


def starburst(draw, cx, cy, r_out, r_in, points, fill):
    pts = []
    for i in range(points * 2):
        r = r_out if i % 2 == 0 else r_in
        a = math.pi * i / points - math.pi / 2
        pts.append((cx + r * math.cos(a), cy + r * math.sin(a)))
    draw.polygon(pts, fill=fill)


img = Image.new("RGB", (W, H), PAPER)
d = ImageDraw.Draw(img)

# ---- outer double border -------------------------------------------------
d.rectangle([10, 10, W - 11, H - 11], outline=INK, width=3)
d.rectangle([18, 18, W - 19, H - 19], outline=INK, width=1)

# ---- masthead ------------------------------------------------------------
d.text((W / 2, 34), "T H E   W O R L D   I N   O N E   D A Y",
       font=font(SANS_B, 24), fill=GREY, anchor="mt")
rule(d, 60, 72, W - 60, INK, 2)
d.text((W / 2, 88), "SUNDAY, 6 DECEMBER 2026",
       font=font(SERIF_B, 46), fill=INK, anchor="mt")
d.text((W / 2, 148), "The day's biggest stories, from every corner of the globe",
       font=font(SERIF, 22), fill=GREY, anchor="mt")
rule(d, 60, 182, W - 60, INK, 3)
rule(d, 60, 187, W - 60, INK, 1)

# ---- lead story: GAMBIA ----------------------------------------------------
LX, LY, LW, LH = 36, 200, 952, 232
panel(d, LX, LY, LW, LH, RED)

# art: ballot box, marbles, Gambian flag stripes, left side
AX, AY, AW = LX + 16, LY + 24, 300
d.rectangle([AX, AY, AX + AW, LY + LH - 16], fill=(243, 236, 214), outline=LIGHT_GREY, width=1)
# Gambian flag stripes across the top of the art box
d.rectangle([AX, AY, AX + AW, AY + 14], fill=(206, 17, 38))
d.rectangle([AX, AY + 14, AX + AW, AY + 18], fill=(255, 253, 246))
d.rectangle([AX, AY + 18, AX + AW, AY + 32], fill=(12, 93, 195))
d.rectangle([AX, AY + 32, AX + AW, AY + 36], fill=(255, 253, 246))
d.rectangle([AX, AY + 36, AX + AW, AY + 50], fill=(28, 119, 70))
# ballot box
bx0, by0, bx1, by1 = AX + 62, AY + 96, AX + 238, AY + 176
d.rectangle([bx0, by0, bx1, by1], fill=(122, 84, 40), outline=INK, width=3)
d.rectangle([bx0 - 8, by0 - 12, bx1 + 8, by0], fill=(96, 64, 28), outline=INK, width=2)
d.line([(bx0 + 62, by0 - 12), (bx1 - 62, by0 - 12)], fill=INK, width=4)
d.text(((bx0 + bx1) / 2, (by0 + by1) / 2 + 8), "VOTE",
       font=font(SANS_B, 30), fill=(255, 253, 246), anchor="mm")
# marbles dropping into the slot, plus two resting beside the box
for (mx, my, mr, col) in [(AX + 84, AY + 66, 13, (206, 17, 38)),
                          (AX + 150, AY + 60, 13, (12, 93, 195)),
                          (AX + 216, AY + 66, 13, (28, 119, 70)),
                          (AX + 40, AY + 130, 11, (206, 17, 38)),
                          (AX + 262, AY + 130, 11, (28, 119, 70))]:
    d.ellipse([mx - mr, my - mr, mx + mr, my + mr], fill=col, outline=INK, width=2)
    d.ellipse([mx - mr + 4, my - mr + 4, mx - mr + 9, my - mr + 9], fill=(255, 255, 255))

# text: right side; headline fits one line (font steps down until it does)
TX = LX + 348
TW = LW - 348 - 16
kicker(d, TX, LY + 22, "AFRICA  •  LEAD STORY")
lead_head = "GAMBIA COUNTS THE VOTES"
lead_size = 38
while lead_size > 28 and d.textlength(lead_head, font=font(SERIF_B, lead_size)) > TW:
    lead_size -= 2
y = text_block(d, TX, LY + 50, [lead_head], font(SERIF_B, lead_size), leading=lead_size + 6)
lead_subs = wrap(d, "Barrow, 61, seeks a third term after a decade in power. "
                    "More than a million voters cast marbles into drums; "
                    "results are expected tonight.",
                 font(SANS, 20), TW)
y = text_block(d, TX, y + 12, lead_subs, font(SANS, 20), fill=(52, 48, 42), leading=26)
source_line(d, TX, LY + LH - 26, "REUTERS — 6 DECEMBER 2026")
print("lead headline size", lead_size, "subs", lead_subs)

# ---- small panels ---------------------------------------------------------
def small_panel(x, y, w, h, accent, kick, headline, sub_text, src, draw_art):
    panel(d, x, y, w, h, accent)
    ax, ay, aw = x + 14, y + 22, 132
    draw_art(ax, ay, aw, h - 36)
    tx = x + 162
    tw = w - 162 - 14
    kicker(d, tx, y + 20, kick, color=accent)
    lines = wrap(d, headline, font(SERIF_B, 29), tw)
    assert len(lines) <= 2, f"headline wraps to {len(lines)} lines: {lines}"
    yy = text_block(d, tx, y + 46, lines, font(SERIF_B, 29), leading=34)
    subs = wrap(d, sub_text, font(SANS, 18), tw)
    assert len(subs) <= 3, f"subs wrap to {len(subs)} lines: {subs}"
    text_block(d, tx, yy + 6, subs, font(SANS, 18), fill=(52, 48, 42), leading=23)
    source_line(d, tx, y + h - 26, src)
    print(kick, "headline", lines, "subs", subs)


def art_podium(ax, ay, aw, ah):
    d.rectangle([ax, ay, ax + aw, ay + ah], fill=(226, 233, 242), outline=LIGHT_GREY, width=1)
    # flag backdrop stripes
    for i, col in enumerate([(164, 31, 31), (255, 253, 246), (29, 78, 137)]):
        d.rectangle([ax + 10 + i * 8, ay + 10, ax + 16 + i * 8, ay + 60], fill=col)
    # lectern
    d.polygon([(ax + 34, ay + 84), (ax + aw - 34, ay + 84), (ax + aw - 22, ay + ah - 12),
               (ax + 22, ay + ah - 12)], fill=(96, 64, 28), outline=INK, width=2)
    d.rectangle([ax + 30, ay + 78, ax + aw - 30, ay + 88], fill=(122, 84, 40), outline=INK, width=2)
    # seal
    d.ellipse([ax + aw / 2 - 20, ay + 104, ax + aw / 2 + 20, ay + 144],
              fill=(255, 253, 246), outline=BLUE, width=3)
    d.text((ax + aw / 2, ay + 124), "*", font=font(SANS_B, 30), fill=BLUE, anchor="mm")
    # microphones
    d.line([(ax + 52, ay + 84), (ax + 44, ay + 56)], fill=INK, width=4)
    d.line([(ax + aw - 52, ay + 84), (ax + aw - 44, ay + 56)], fill=INK, width=4)
    d.ellipse([ax + 36, ay + 46, ax + 52, ay + 62], fill=INK)
    d.ellipse([ax + aw - 52, ay + 46, ax + aw - 36, ay + 62], fill=INK)


def art_knesset(ax, ay, aw, ah):
    d.rectangle([ax, ay, ax + aw, ay + ah], fill=(238, 232, 216), outline=LIGHT_GREY, width=1)
    # parliament building: pediment, columns, base
    d.polygon([(ax + 14, ay + 56), (ax + aw - 14, ay + 56), (ax + aw / 2, ay + 30)], fill=BLUE)
    d.rectangle([ax + 14, ay + 56, ax + aw - 14, ay + 64], fill=BLUE)
    for i in range(3):
        cx = ax + 30 + i * 36
        d.rectangle([cx - 8, ay + 68, cx + 8, ay + ah - 56], fill=(255, 255, 255), outline=BLUE, width=2)
    d.rectangle([ax + 14, ay + ah - 56, ax + aw - 14, ay + ah - 48], fill=BLUE)
    d.rectangle([ax + 8, ay + ah - 46, ax + aw - 8, ay + ah - 36], fill=INK)
    # deadline clock on the middle column
    ccx, ccy, cr = ax + aw / 2, ay + 118, 26
    d.ellipse([ccx - cr, ccy - cr, ccx + cr, ccy + cr], fill=(255, 253, 246), outline=RED, width=3)
    d.line([(ccx, ccy), (ccx, ccy - 16)], fill=INK, width=3)
    d.line([(ccx, ccy), (ccx + 11, ccy + 6)], fill=INK, width=3)
    d.ellipse([ccx - 3, ccy - 3, ccx + 3, ccy + 3], fill=RED)


def art_bali(ax, ay, aw, ah):
    d.rectangle([ax, ay, ax + aw, ay + ah], fill=(243, 236, 214), outline=LIGHT_GREY, width=1)
    # split temple gate (candi bentar) at the top
    d.polygon([(ax + 26, ay + 12), (ax + 54, ay + 12), (ax + 54, ay + 66),
               (ax + 26, ay + 66)], fill=(150, 105, 20), outline=INK, width=2)
    d.polygon([(ax + aw - 54, ay + 12), (ax + aw - 26, ay + 12), (ax + aw - 26, ay + 66),
               (ax + aw - 54, ay + 66)], fill=(150, 105, 20), outline=INK, width=2)
    d.rectangle([ax + 22, ay + 8, ax + 58, ay + 14], fill=GOLD_DARK)
    d.rectangle([ax + aw - 58, ay + 8, ax + aw - 22, ay + 14], fill=GOLD_DARK)
    # rising bars for the $194bn pipeline
    base = ay + ah - 16
    for i, bh in enumerate([24, 40, 58, 76]):
        x0 = ax + 12 + i * 30
        d.rectangle([x0, base - bh, x0 + 20, base], fill=TEAL, outline=INK, width=1)
    d.line([(ax + 12, base - 88), (ax + aw - 16, base - 88)], fill=RED, width=3)
    d.polygon([(ax + aw - 16, base - 88), (ax + aw - 26, base - 94),
               (ax + aw - 26, base - 82)], fill=RED)


def art_chess(ax, ay, aw, ah):
    d.rectangle([ax, ay, ax + aw, ay + ah], fill=(238, 232, 216), outline=LIGHT_GREY, width=1)
    s = 30
    ox, oy = ax + 6, ay + 14
    for r in range(4):
        for c in range(4):
            fill = INK if (r + c) % 2 == 0 else (255, 253, 246)
            d.rectangle([ox + c * s, oy + r * s, ox + (c + 1) * s, oy + (r + 1) * s], fill=fill)
    # white king on a light square, black pawn on a dark square
    kx, ky = ox + 1 * s + s / 2, oy + 1 * s + s / 2
    d.ellipse([kx - 12, ky - 12, kx + 12, ky + 12], fill=(255, 253, 246), outline=INK, width=2)
    d.text((kx, ky - 1), "K", font=font(SERIF_B, 17), fill=INK, anchor="mm")
    px, py = ox + 2 * s + s / 2, oy + 2 * s + s / 2
    d.ellipse([px - 9, py - 9, px + 9, py + 9], fill=INK, outline=INK, width=2)
    d.text((px, py - 1), "p", font=font(SERIF_B, 17), fill=(255, 253, 246), anchor="mm")
    d.text((ax + aw / 2, ay + ah - 16), "5.5 – 3.5", font=font(SANS_B, 18), fill=GREY, anchor="mb")


PW, PH = 468, 244
PY1, PY2 = 448, 704
small_panel(36, PY1, PW, PH, BLUE, "UNITED STATES", "WALTZ NAMED SPOKESMAN",
            "Trump's UN envoy takes the podium from 1 January 2027, "
            "after the Signal chat row.",
            "CNN — 6 DECEMBER 2026",
            art_podium)
small_panel(520, PY1, PW, PH, RED, "ISRAEL", "EISENKOT'S DEADLINE DAY",
            "His mandate expires today; he may ask President Herzog "
            "for 14 more days.",
            "REUTERS — 6 DECEMBER 2026",
            art_knesset)
small_panel(36, PY2, PW, PH, TEAL, "ASIA  •  BUSINESS", "$194BN FROM BALI FORUM",
            "New Asia Forum closes with 30+ deals signed; energy "
            "takes $124bn of the total.",
            "CAIXIN — 6 DECEMBER 2026",
            art_bali)
small_panel(520, PY2, PW, PH, INK, "SPORT  •  CHESS", "GUKESH NEEDS A WIN TODAY",
            "Sindarov leads 5.5–3.5 after nine games; "
            "Gukesh must win today.",
            "CHESS.COM — 6 DECEMBER 2026",
            art_chess)

# ---- footer ticker ---------------------------------------------------------
FY = 960
d.rectangle([36, FY, 988, FY + 44], fill=RED)
d.text((512, FY + 22), "ALSO TODAY:  Steelers host the Texans in Sunday Night Football, 8:20pm ET",
       font=font(SANS_B, 20), fill=(255, 253, 246), anchor="mm")

img.save(OUT, "PNG", optimize=True)
print(f"wrote {OUT} {os.path.getsize(OUT)} bytes")
