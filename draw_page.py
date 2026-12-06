#!/usr/bin/env python3
"""Draw the front page for Monday 7 December 2026 (1024x1024 PNG).

Fresh code written for this entry only. Uses Pillow at draw time;
the shipped main.py is stdlib-only and only copies this pre-rendered PNG.
"""
import os
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
PAPER = (251, 247, 238)
INK = (18, 18, 18)
RED = (178, 34, 34)
BLUE = (28, 52, 96)
GREY = (90, 90, 88)
LIGHT = (232, 226, 210)
NAVY = (30, 45, 80)
GOLD = (176, 132, 40)
GREEN = (34, 110, 60)
TEAL = (28, 105, 105)

FONT_DIR = "/usr/share/fonts/truetype/dejavu"


def font(name, size):
    return ImageFont.truetype(os.path.join(FONT_DIR, name), size)


SERIF_B = lambda s: font("DejaVuSerif-Bold.ttf", s)
SERIF = lambda s: font("DejaVuSerif.ttf", s)
SANS_B = lambda s: font("DejaVuSans-Bold.ttf", s)
SANS = lambda s: font("DejaVuSans.ttf", s)


def wrap(draw, text, fnt, max_w):
    words = text.split()
    lines, cur = [], ""
    for w in words:
        trial = (cur + " " + w).strip()
        if draw.textlength(trial, font=fnt) <= max_w:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def para(draw, xy, text, fnt, max_w, leading, color=INK):
    x, y = xy
    for line in wrap(draw, text, fnt, max_w):
        draw.text((x, y), line, font=fnt, fill=color)
        y += leading
    return y


def rule(draw, x0, x1, y, width=2, color=INK):
    draw.line([(x0, y), (x1, y)], fill=color, width=width)


def kicker(draw, x, y, text, color=RED):
    draw.text((x, y), text, font=SANS_B(15), fill=color)
    return y + 22


# ---------------------------------------------------------------- illustrations
def draw_flag_halfstaff(d, x, y, w, h):
    """Flag at half-staff over a battleship silhouette."""
    d.rectangle([x, y, x + w, y + h], fill=(214, 230, 240))
    # sky sun
    d.ellipse([x + w - 52, y + 10, x + w - 14, y + 48], fill=(232, 190, 90))
    # flagpole
    px = x + 26
    d.rectangle([px, y + 12, px + 5, y + h - 58], fill=(60, 60, 60))
    d.ellipse([px - 3, y + 6, px + 8, y + 17], fill=(200, 170, 60))
    # flag at half-staff: hanging partway down the pole
    fx, fy, fw, fh = px + 5, y + 58, 118, 62
    for i in range(7):
        col = (178, 34, 34) if i % 2 == 0 else (250, 250, 250)
        d.rectangle([fx, fy + i * fh // 7, fx + fw, fy + (i + 1) * fh // 7], fill=col)
    d.rectangle([fx, fy, fx + 48, fy + 34], fill=BLUE)
    # sea
    d.rectangle([x, y + h - 58, x + w, y + h], fill=(70, 110, 150))
    d.line([(x, y + h - 44), (x + w, y + h - 44)], fill=(200, 220, 235), width=2)
    d.line([(x, y + h - 26), (x + w, y + h - 26)], fill=(200, 220, 235), width=2)
    # battleship silhouette
    hx, hy = x + 60, y + h - 92
    d.polygon([(hx, hy + 34), (hx + 210, hy + 34), (hx + 196, hy + 12),
               (hx + 14, hy + 12)], fill=(40, 44, 52))
    d.rectangle([hx + 66, hy - 8, hx + 130, hy + 12], fill=(40, 44, 52))
    d.rectangle([hx + 92, hy - 26, hx + 106, hy - 8], fill=(40, 44, 52))
    d.rectangle([hx + 20, hy + 2, hx + 52, hy + 12], fill=(40, 44, 52))
    d.line([(hx + 20, hy + 2), (hx + 52, hy + 2)], fill=(40, 44, 52), width=3)
    d.rectangle([x, y, x + w - 1, y + h - 1], outline=INK, width=2)


def draw_ballot(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(226, 236, 226))
    # ballot box
    d.rectangle([x + 18, y + 62, x + w - 18, y + h - 8], fill=(52, 110, 70))
    d.rectangle([x + 10, y + 50, x + w - 10, y + 66], fill=(34, 88, 54))
    d.rectangle([x + w // 2 - 22, y + 54, x + w // 2 + 22, y + 60], fill=(18, 18, 18))
    # ballot paper going in
    d.polygon([(x + w // 2 - 26, y + 8), (x + w // 2 + 26, y + 8),
               (x + w // 2 + 20, y + 56), (x + w // 2 - 20, y + 56)], fill=(255, 255, 255))
    d.rectangle([x + w // 2 - 26, y + 8, x + w // 2 + 26, y + 56], outline=INK, width=2)
    d.line([(x + w // 2 - 18, y + 20), (x + w // 2 + 18, y + 20)], fill=INK, width=2)
    d.line([(x + w // 2 - 18, y + 30), (x + w // 2 + 10, y + 30)], fill=INK, width=2)
    # check mark
    d.line([(x + w // 2 - 12, y + 44), (x + w // 2 - 2, y + 52),
            (x + w // 2 + 16, y + 34)], fill=GREEN, width=4)
    d.rectangle([x, y, x + w - 1, y + h - 1], outline=INK, width=2)


def draw_voter_card(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(226, 232, 244))
    # card
    d.rounded_rectangle([x + 10, y + 22, x + w - 10, y + h - 22], radius=8,
                        fill=(255, 255, 255), outline=BLUE, width=3)
    d.rectangle([x + 16, y + 34, x + 48, y + 72], fill=(120, 150, 190))
    d.ellipse([x + 24, y + 40, x + 40, y + 54], fill=(240, 220, 180))
    d.arc([x + 20, y + 50, x + 44, y + 74], 180, 360, fill=(240, 220, 180), width=5)
    d.text((x + 54, y + 32), "PVC", font=SANS_B(20), fill=BLUE)
    d.text((x + 50, y + 58), "VOTER CARD", font=SANS_B(7), fill=INK)
    for i, yy in enumerate((86, 100, 114)):
        d.line([(x + 22, y + yy), (x + w - 22, y + yy)], fill=(150, 150, 150), width=2)
    d.rectangle([x, y, x + w - 1, y + h - 1], outline=INK, width=2)


def draw_skyline(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(238, 214, 180))
    d.ellipse([x + w - 46, y + 12, x + w - 10, y + 48], fill=(220, 120, 60))
    base = y + h - 10
    buildings = [(0, 62), (24, 88), (48, 48), (70, 76), (90, 58)]
    for bx, bh in buildings:
        d.rectangle([x + bx, base - bh, x + bx + 20, base], fill=(70, 60, 70))
        for wy in range(base - bh + 8, base - 6, 14):
            d.rectangle([x + bx + 4, wy, x + bx + 8, wy + 7], fill=(250, 210, 120))
            d.rectangle([x + bx + 12, wy, x + bx + 16, wy + 7], fill=(250, 210, 120))
    d.rectangle([x, y, x + w - 1, y + h - 1], outline=INK, width=2)


def draw_mine(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(222, 232, 240))
    d.polygon([(x, y + h), (x + 62, y + 18), (x + 118, y + h)], fill=(120, 110, 96))
    d.polygon([(x + 58, y + h), (x + 104, y + 34), (x + w, y + h)], fill=(96, 88, 78))
    d.polygon([(x + 46, y + 34), (x + 62, y + 18), (x + 78, y + 34)], fill=(245, 245, 245))
    # mine entrance
    d.pieslice([x + 44, y + h - 52, x + 92, y + h], 180, 360, fill=(30, 28, 26))
    d.rectangle([x + 44, y + h - 26, x + 92, y + h], fill=(30, 28, 26))
    d.rectangle([x, y, x + w - 1, y + h - 1], outline=INK, width=2)


def draw_capitol_ben(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(228, 232, 240))
    # Capitol dome
    cx = x + 34
    d.rectangle([cx - 24, y + h - 34, cx + 24, y + h - 6], fill=(225, 225, 225))
    d.pieslice([cx - 16, y + 58, cx + 16, y + 90], 180, 360, fill=(215, 215, 215))
    d.rectangle([cx - 16, y + 74, cx + 16, y + h - 34], fill=(215, 215, 215))
    d.rectangle([cx - 2, y + 50, cx + 2, y + 60], fill=(240, 240, 240))
    d.rectangle([cx - 30, y + h - 42, cx + 30, y + h - 34], fill=(200, 200, 200))
    # Big Ben
    bx = x + w - 44
    d.rectangle([bx, y + 18, bx + 26, y + h - 6], fill=(150, 120, 80))
    d.polygon([(bx - 3, y + 18), (bx + 13, y + 4), (bx + 29, y + 18)], fill=(90, 70, 50))
    d.ellipse([bx + 3, y + 26, bx + 23, y + 46], fill=(250, 250, 240))
    d.line([(bx + 13, y + 36), (bx + 13, y + 28)], fill=INK, width=2)
    d.line([(bx + 13, y + 36), (bx + 19, y + 36)], fill=INK, width=2)
    d.rectangle([x, y, x + w - 1, y + h - 1], outline=INK, width=2)


def draw_trophy(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(240, 232, 200))
    cx = x + w // 2
    # cup
    d.polygon([(cx - 30, y + 18), (cx + 30, y + 18), (cx + 22, y + 62),
               (cx - 22, y + 62)], fill=GOLD)
    d.arc([cx - 48, y + 22, cx - 22, y + 56], 90, 270, fill=GOLD, width=6)
    d.arc([cx + 22, y + 22, cx + 48, y + 56], 270, 90, fill=GOLD, width=6)
    d.rectangle([cx - 5, y + 62, cx + 5, y + 82], fill=GOLD)
    d.rectangle([cx - 26, y + 82, cx + 26, y + 92], fill=GOLD)
    d.rectangle([cx - 34, y + 92, cx + 34, y + 100], fill=(120, 90, 30))
    # ball
    d.ellipse([x + 10, y + h - 34, x + 42, y + h - 2], fill=(250, 250, 250))
    d.ellipse([x + 20, y + h - 26, x + 32, y + h - 14], fill=INK)
    d.rectangle([x, y, x + w - 1, y + h - 1], outline=INK, width=2)


# ---------------------------------------------------------------- page
def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    M = 36  # margin
    X1 = W - M

    # ---- masthead
    title = "THE DAILY FRONT PAGE"
    tw = d.textlength(title, font=SERIF_B(48))
    d.text(((W - tw) / 2, 22), title, font=SERIF_B(48), fill=INK)
    dateline = "Monday, 7 December 2026  •  World News in One Page  •  Price: One Read"
    dw = d.textlength(dateline, font=SANS(16))
    d.text(((W - dw) / 2, 84), dateline, font=SANS(16), fill=INK)
    rule(d, M, X1, 108, 3)
    rule(d, M, X1, 114, 1)

    # ---- lead story
    ly = 126
    kicker(d, M, ly, "LEAD  •  UNITED STATES")
    d.text((M, ly + 24), "PEARL HARBOR AT 85", font=SERIF_B(44), fill=INK)
    lead = ("Monday 7 December 2026 marks 85 years since the attack on Pearl "
            "Harbor. On National Pearl Harbor Remembrance Day, the US flag flies "
            "at half-staff in honour of those who died.")
    y = para(d, (M, ly + 78), lead, SANS(18), 590, 25)
    d.text((M, y + 6), "Source: Dawn Reporter; 36 U.S.C. §129 — 7 Dec 2026",
           font=SANS(14), fill=GREY)
    draw_flag_halfstaff(d, 668, ly + 4, 320, 178)
    rule(d, M, X1, 324, 2)

    # ---- today strip
    sy = 334
    d.text((M, sy), "TODAY  •  ", font=SANS_B(16), fill=RED)
    strip = ("India marks Armed Forces Flag Day  •  US SEC comment period on "
             "digital-asset custody standards closes today")
    d.text((M + 92, sy), strip, font=SANS(16), fill=INK)
    d.text((M, sy + 22), "Sources: Studmentor; SEC / Lone Star Dispatch — 7 Dec 2026",
           font=SANS(13), fill=GREY)
    rule(d, M, X1, 374, 1)

    # ---- cards
    def card(x, y, w, h, kick, head, body, src, illu):
        d.rectangle([x, y, x + w, y + h], fill=(255, 255, 255), outline=INK, width=2)
        tx = x + 14
        yy = y + 10
        yy = kicker(d, tx, yy, kick) - 4
        hh = para(d, (tx, yy), head, SERIF_B(23), w - 146, 28)
        yy = para(d, (tx, hh + 4), body, SANS(15), w - 146, 20)
        d.text((tx, y + h - 24), src, font=SANS(11), fill=GREY)
        illu(d, x + w - 126, y + 10, 112, h - 20)

    cy = 384
    ch = 180
    cw = (X1 - M - 16) // 2
    card(M, cy, cw, ch, "GAMBIA  •  ELECTION",
         "Barrow leads as Gambia counts its votes",
         "Barrow leads with 50% of counted votes, ahead of Darboe on "
         "28%. A declaration is expected tonight or Monday.",
         "Sources: Alkamba Times, 3News, Reuters — 7 Dec 2026",
         draw_ballot)
    card(M + cw + 16, cy, cw, ch, "NIGERIA  •  ELECTIONS 2027",
         "Voter-card collection opens today",
         "Voter-card collection opens at ward centres nationwide today, "
         "running to 13 December ahead of the 2027 elections.",
         "Source: INEC — 7 Dec 2026",
         draw_voter_card)

    # ---- background section
    by = cy + ch + 8
    d.rectangle([M, by, X1, by + 28], fill=INK)
    d.text((M + 10, by + 5), "THE WEEKEND — background, 5–6 December 2026",
           font=SANS_B(15), fill=(255, 255, 255))
    by += 36

    card(M, by, cw, ch, "GAZA  •  BACKGROUND",
         "Strike kills Hamas military chief",
         "A pre-dawn strike on Sunday killed Hamas military chief Nafiz "
         "Sobaih. Six died in Gaza City, including two children.",
         "Sources: AP / Reuters — 6 Dec 2026 (background)",
         draw_skyline)
    card(M + cw + 16, by, cw, ch, "PAKISTAN  •  BACKGROUND",
         "Barrick halts work at Reko Diq mine",
         "Barrick halted work at the Reko Diq mine after militants killed eight "
         "hostages on Saturday. Over 1,300 staff evacuated.",
         "Sources: AP / Reuters — 6 Dec 2026 (background)",
         draw_mine)

    by2 = by + ch + 8
    card(M, by2, cw, ch, "WASHINGTON & LONDON",
         "Schumer to retire; MI6 chief warns on AI",
         "Schumer will retire in 2028: \u201cIt\u2019s time to pass the torch.\u201d "
         "MI6\u2019s chief warns of \u201cpotentially catastrophic\u201d AI risks.",
         "Reported 5–6 Dec 2026 (background)",
         draw_capitol_ben)
    card(M + cw + 16, by2, cw, ch, "SPORT  •  BACKGROUND",
         "United end drought; Hadjar takes pole",
         "Manchester United beat Coventry 3–1, ending an 11-match winless "
         "run. Hadjar took his maiden F1 pole in Abu Dhabi.",
         "Reported 6 Dec 2026 (background)",
         draw_trophy)

    fy = by2 + ch + 8
    rule(d, M, X1, fy, 2)
    foot = ("All stories dated Monday 7 December 2026 unless marked background "
            "(5–6 Dec). Sources as named on each story.")
    fw = d.textlength(foot, font=SANS(14))
    d.text(((W - fw) / 2, fy + 10), foot, font=SANS(14), fill=GREY)

    out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "page.png")
    img.save(out, "PNG", optimize=True)
    print("saved", out, os.path.getsize(out), "bytes")


if __name__ == "__main__":
    main()
