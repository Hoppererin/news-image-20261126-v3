#!/usr/bin/env python3
"""news-image-20261126 v3 — draws the 26 Nov 2026 front page.
All artwork is flat-vector drawn with Pillow. No photos, no network,
no randomness, no runtime timestamps. Deterministic output.
"""
import sys
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
PAPER = (247, 243, 234)
INK = (20, 20, 20)
RED = (179, 32, 44)
NAVY = (27, 58, 92)
BLUE = (46, 98, 150)
GREY = (110, 108, 100)
LIGHT = (233, 228, 216)
GOLD = (198, 142, 32)
GREEN = (34, 120, 70)
ORANGE = (230, 110, 20)
SKY = (176, 208, 232)
SEA = (214, 230, 240)

NOTO_SANS = "/usr/share/fonts/truetype/noto/NotoSans-Regular.ttf"
NOTO_SANS_B = "/usr/share/fonts/truetype/noto/NotoSans-Bold.ttf"
NOTO_SERIF = "/usr/share/fonts/truetype/noto/NotoSerif-Regular.ttf"
NOTO_SERIF_B = "/usr/share/fonts/truetype/noto/NotoSerif-Bold.ttf"

_fonts = {}


def font(path, size):
    key = (path, size)
    if key not in _fonts:
        _fonts[key] = ImageFont.truetype(path, size)
    return _fonts[key]


TRUNCATIONS = []


def wrap(draw, text, fnt, max_w):
    """Greedy word wrap; returns list of lines."""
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


def draw_fit(draw, text, fnt, x, y, max_w, max_lines, leading, fill=INK, tag=""):
    """Draw wrapped text; record a truncation if it does not fit."""
    lines = wrap(draw, text, fnt, max_w)
    if len(lines) > max_lines:
        TRUNCATIONS.append(f"{tag}: {len(lines)} lines > {max_lines}: {text[:60]}")
        lines = lines[:max_lines]
    for i, ln in enumerate(lines):
        draw.text((x, y + i * leading), ln, font=fnt, fill=fill)
    return y + len(lines) * leading


def text_w(draw, text, fnt):
    return draw.textlength(text, font=fnt)


# ---------------------------------------------------------------- scenes
def scene_tariffs(d, x, y, w, h):
    """Falling market bars + globe."""
    d.rectangle([x, y, x + w, y + h], fill=(24, 42, 68))
    d.ellipse([x + w - 78, y + 8, x + w - 18, y + 68], fill=(70, 140, 190),
              outline=(220, 230, 240), width=2)
    d.ellipse([x + w - 66, y + 20, x + w - 30, y + 56], outline=(220, 230, 240), width=1)
    d.line([x + w - 78, y + 38, x + w - 18, y + 38], fill=(220, 230, 240), width=1)
    base = y + h - 18
    bars = [0.85, 0.70, 0.78, 0.55, 0.62, 0.38, 0.45, 0.22]
    bw = 18
    for i, v in enumerate(bars):
        bx = x + 14 + i * 24
        bh = int((h - 40) * v)
        d.rectangle([bx, base - bh, bx + bw, base], fill=(230, 80, 70))
    d.line([x + 10, base, x + w - 12, base], fill=(240, 240, 240), width=2)
    d.line([x + 16, y + 16, x + w - 90, y + h - 26], fill=(255, 210, 60), width=3)
    d.polygon([(x + w - 96, y + h - 30), (x + w - 84, y + h - 30),
               (x + w - 90, y + h - 16)], fill=(255, 210, 60))
    d.text((x + 14, y + 6), "TARIFFS  -14 PARTNERS", font=font(NOTO_SANS_B, 13),
           fill=(255, 210, 60))


def scene_tanker(d, x, y, w, h):
    """Overturned fuel tanker on fire."""
    d.rectangle([x, y, x + w, y + h], fill=(58, 44, 40))
    d.rectangle([x, y + h - 34, x + w, y + h], fill=(40, 40, 40))
    d.line([x, y + h - 34, x + w, y + h - 34], fill=(240, 200, 60), width=2)
    # tanker cylinder on its side
    d.rounded_rectangle([x + 30, y + h - 78, x + w - 90, y + h - 44], radius=16,
                        fill=(200, 200, 200), outline=(120, 120, 120), width=2)
    d.ellipse([x + w - 96, y + h - 78, x + w - 62, y + h - 44], fill=(170, 170, 170),
              outline=(120, 120, 120), width=2)
    d.rectangle([x + 44, y + h - 96, x + 84, y + h - 74], fill=(180, 40, 30))
    # flames
    for i, (fx, fw, fh) in enumerate([(x + 60, 46, 52), (x + 110, 60, 70),
                                      (x + 170, 50, 58), (x + 220, 40, 44)]):
        d.polygon([(fx, y + h - 76), (fx + fw // 2, y + h - 76 - fh),
                   (fx + fw, y + h - 76)], fill=(255, 150, 20))
        d.polygon([(fx + 10, y + h - 76), (fx + fw // 2, y + h - 76 - fh + 22),
                   (fx + fw - 10, y + h - 76)], fill=(255, 220, 60))
    # smoke
    for cx, cy, r in [(x + 90, y + 22, 16), (x + 140, y + 12, 20), (x + 195, y + 20, 15)]:
        d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(120, 115, 110))


def scene_jets(d, x, y, w, h):
    """Airbase runway, five jets, explosion."""
    d.rectangle([x, y, x + w, y + h], fill=(150, 180, 205))
    d.polygon([(x, y + h), (x + w, y + h), (x + w, y + 40), (x, y + 70)],
              fill=(90, 95, 100))
    d.line([x + 20, y + h - 12, x + w - 20, y + h - 52], fill=(255, 255, 255), width=3)
    for i in range(5):
        jx = x + 24 + i * 56
        jy = y + h - 58 - (i % 2) * 26
        d.polygon([(jx, jy), (jx + 34, jy + 8), (jx, jy + 16)], fill=(70, 75, 85))
        d.polygon([(jx + 8, jy + 2), (jx + 20, jy + 8), (jx + 8, jy + 14)],
                  fill=(120, 125, 135))
    ex, ey = x + w - 66, y + 26
    for r, c in [(26, (255, 200, 40)), (18, (255, 120, 20)), (10, (255, 60, 20))]:
        d.ellipse([ex - r, ey - r, ex + r, ey + r], fill=c)
    d.text((x + 12, y + 6), "AIRBASE HIT", font=font(NOTO_SANS_B, 13), fill=(20, 20, 20))


def scene_refinery(d, x, y, w, h):
    """Oil refinery towers + smoke."""
    d.rectangle([x, y, x + w, y + h], fill=(250, 225, 170))
    d.rectangle([x, y + h - 26, x + w, y + h], fill=(120, 100, 80))
    for tx in (x + 12, x + 40, x + 68):
        d.rectangle([tx, y + 26, tx + 16, y + h - 26], fill=(90, 90, 95))
        d.rectangle([tx - 3, y + 18, tx + 19, y + 26], fill=(70, 70, 75))
    d.ellipse([x + w - 34, y + 30, x + w - 6, y + h - 26], fill=(150, 150, 155),
              outline=(90, 90, 95), width=2)
    for cx, cy, r in [(x + 20, y + 12, 8), (x + 48, y + 8, 10), (x + 76, y + 12, 8)]:
        d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(150, 145, 140))


def scene_mine(d, x, y, w, h):
    """Illegal gold mine shaft."""
    d.rectangle([x, y, x + w, y + h], fill=(120, 88, 50))
    d.polygon([(x + 8, y + h), (x + w // 2, y + 8), (x + w - 8, y + h)],
              fill=(60, 40, 22))
    d.rectangle([x + w // 2 - 14, y + 26, x + w // 2 + 14, y + h], fill=(30, 20, 12))
    for rx, ry in [(x + 18, y + h - 22), (x + w - 30, y + h - 18), (x + 26, y + 30)]:
        d.polygon([(rx, ry), (rx + 12, ry - 8), (rx + 22, ry), (rx + 10, ry + 8)],
                  fill=(150, 150, 150))
    d.ellipse([x + w // 2 - 8, y + 34, x + w // 2 + 8, y + 48], fill=(255, 210, 60))


def scene_leak(d, x, y, w, h):
    """Leaked document with casualty figure."""
    d.rectangle([x, y, x + w, y + h], fill=(240, 238, 230))
    d.rectangle([x + 8, y + 8, x + w - 8, y + h - 8], fill=(255, 255, 255),
                outline=(150, 150, 150), width=1)
    for i in range(4):
        d.line([x + 16, y + 26 + i * 10, x + w - 26, y + 26 + i * 10],
               fill=(180, 180, 180), width=2)
    d.text((x + 16, y + 58), "490,334", font=font(NOTO_SANS_B, 20), fill=(179, 32, 44))
    d.text((x + 16, y + 80), "DEAD", font=font(NOTO_SANS_B, 12), fill=(179, 32, 44))


def scene_city(d, x, y, w, h):
    """City skyline under smoke."""
    d.rectangle([x, y, x + w, y + h], fill=(210, 200, 180))
    d.rectangle([x, y + h - 20, x + w, y + h], fill=(90, 85, 75))
    for bx, bw, bh in [(x + 6, 18, 52), (x + 30, 22, 70), (x + 58, 16, 44)]:
        d.rectangle([bx, y + h - 20 - bh, bx + bw, y + h - 20], fill=(70, 70, 78))
        for wy in range(3):
            d.rectangle([bx + 4, y + h - 26 - bh + wy * 12, bx + 10,
                         y + h - 20 - bh + wy * 12 + 6], fill=(255, 220, 100))
    for cx, cy, r in [(x + 40, y + 14, 10), (x + 66, y + 8, 12)]:
        d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(140, 135, 130))


def scene_drone(d, x, y, w, h):
    """Drone over a map pin."""
    d.rectangle([x, y, x + w, y + h], fill=(200, 220, 235))
    cx, cy = x + w // 2, y + 34
    d.ellipse([cx - 12, cy - 8, cx + 12, cy + 8], fill=(60, 65, 75))
    d.line([cx - 26, cy - 6, cx + 26, cy - 6], fill=(60, 65, 75), width=3)
    d.ellipse([cx - 30, cy - 12, cx - 18, cy - 2], fill=(40, 40, 45))
    d.ellipse([cx + 18, cy - 12, cx + 30, cy - 2], fill=(40, 40, 45))
    d.line([cx, cy + 8, cx, cy + 22], fill=(60, 65, 75), width=2)
    px, py = x + w // 2, y + h - 26
    d.ellipse([px - 14, py - 14, px + 14, py + 6], fill=(179, 32, 44))
    d.polygon([(px - 14, py), (px + 14, py), (px, py + 16)], fill=(179, 32, 44))
    d.ellipse([px - 5, py - 9, px + 5, py + 1], fill=(255, 255, 255))


def scene_ships(d, x, y, w, h):
    """Tankers in the Gulf + warning triangle."""
    d.rectangle([x, y, x + w, y + h], fill=(170, 205, 225))
    d.rectangle([x, y + h - 30, x + w, y + h], fill=(60, 110, 160))
    for sx in (x + 10, x + 52):
        d.rectangle([sx, y + h - 52, sx + 34, y + h - 30], fill=(140, 40, 35))
        d.rectangle([sx + 8, y + h - 62, sx + 16, y + h - 52], fill=(90, 90, 95))
    tx, ty = x + w - 30, y + 22
    d.polygon([(tx, ty - 12), (tx + 13, ty + 10), (tx - 13, ty + 10)],
              fill=(255, 200, 40), outline=(20, 20, 20))
    d.text((tx - 2, ty - 8), "!", font=font(NOTO_SANS_B, 12), fill=(20, 20, 20))


def scene_rocket(d, x, y, w, h):
    """Rocket + station ring (small scene for the astronaut brief)."""
    d.rectangle([x, y, x + w, y + h], fill=(18, 30, 55))
    for sx, sy in [(x + 6, y + 6), (x + w - 8, y + 14), (x + 10, y + h - 10)]:
        d.ellipse([sx - 2, sy - 2, sx + 2, sy + 2], fill=(255, 255, 255))
    cx = x + w // 2
    d.polygon([(cx - 7, y + 8), (cx + 7, y + 8), (cx + 5, y + h - 18),
               (cx - 5, y + h - 18)], fill=(240, 240, 240))
    d.polygon([(cx - 7, y + 8), (cx, y - 2), (cx + 7, y + 8)], fill=(179, 32, 44))
    d.polygon([(cx - 5, y + h - 18), (cx, y + h - 6), (cx + 5, y + h - 18)],
              fill=(255, 150, 20))
    d.ellipse([cx - 16, y + 6, cx + 16, y + 26], outline=(150, 200, 240), width=2)


# ---------------------------------------------------------------- map
# Rough equirectangular continent blobs on a 640x118 strip.
CONTINENTS = [
    # North America
    [(18, 18), (60, 8), (120, 6), (168, 14), (176, 30), (150, 44), (120, 52),
     (96, 44), (70, 52), (44, 44), (28, 30)],
    # South America
    [(128, 62), (158, 58), (180, 70), (172, 96), (152, 112), (136, 92),
     (124, 74)],
    # Europe
    [(300, 10), (340, 4), (368, 12), (360, 30), (330, 34), (306, 24)],
    # Africa
    [(300, 44), (340, 40), (372, 52), (368, 82), (340, 104), (316, 86),
     (300, 62)],
    # Asia
    [(372, 6), (470, 2), (560, 8), (610, 20), (600, 44), (540, 52),
     (480, 46), (420, 40), (380, 30)],
    # SE Asia / Indonesia
    [(520, 62), (570, 58), (600, 66), (560, 74), (520, 70)],
    # Australia
    [(540, 86), (590, 82), (612, 94), (580, 108), (544, 100)],
]


def draw_map(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=SEA, outline=(150, 170, 185), width=1)
    for poly in CONTINENTS:
        pts = [(x + px, y + py) for px, py in poly]
        d.polygon(pts, fill=(205, 200, 170), outline=(120, 115, 95))
    # numbered dots: (lon-ish px, py, number, label)
    dots = [
        (52, 30, "1", "Washington"), (318, 52, "2", "Cairo"),
        (368, 14, "3", "Savasleyka"), (392, 44, "4", "Riyadh / Hormuz"),
        (540, 62, "5", "W. Java"), (352, 50, "7", "Gaza"),
        (338, 66, "8", "Sudan"), (330, 10, "6", "Moscow"),
        (560, 34, "9", "Hong Kong"),
    ]
    for dx, dy, num, _lab in dots:
        cx, cy = x + dx, y + dy
        d.ellipse([cx - 8, cy - 8, cx + 8, cy + 8], fill=RED, outline=(255, 255, 255),
                  width=1)
        d.text((cx - 3, cy - 6), num, font=font(NOTO_SANS_B, 10), fill=(255, 255, 255))
    return dots


# ---------------------------------------------------------------- data
HEROES = [
    dict(num="1", kicker="TRADE WAR  ·  USA", scene=scene_tariffs,
         headline="Trump proposes tariffs on 14 trading partners",
         deck="China, EU, Japan, India targeted. Nasdaq nears bear market; "
              "S&P -0.25%, Euro Stoxx -1.82%."),
    dict(num="2", kicker="EGYPT  ·  CAIRO", scene=scene_tanker,
         headline="Fuel tanker fire kills 31 on Cairo ring road",
         deck="Tanker overturned and burst into flames; 31 dead, about 21 hurt, "
              "health ministry says."),
    dict(num="3", kicker="UKRAINE  ·  RUSSIA", scene=scene_jets,
         headline="Ukraine says it hit five jets at Savasleyka",
         deck="Kyiv claims the Nizhny Novgorod strike as Russian missiles hit "
              "the capital."),
]

MIDS = [
    dict(num="4", kicker="GULF  ·  CLAIM", scene=scene_refinery,
         headline="Houthis claim Ras Tanura refinery hit",
         deck="Two tankers mined in Hormuz (claim). Brent $91.19 (+0.6%)."),
    dict(num="5", kicker="INDONESIA  ·  W. JAVA", scene=scene_mine,
         headline="Illegal gold mine collapse kills 13; 13 still trapped",
         deck="Rescuers dig through the rubble of the unlicensed pit in West Java."),
    dict(num="6", kicker="RUSSIA  ·  LEAK", scene=scene_leak,
         headline="Leaked data: 490,334 Russian soldiers dead",
         deck="True toll may pass 700,000, BBC Russian says. Kremlin denies it."),
    dict(num="7", kicker="GAZA", scene=scene_city,
         headline="Israeli strike kills Hamas security chief in Gaza",
         deck="Mohammed Abu al-Ouf is killed as the war in Gaza grinds on."),
    dict(num="8", kicker="SUDAN  ·  BLUE NILE", scene=scene_drone,
         headline="Drone strike kills 19 civilians in Sudan's Blue Nile",
         deck="Nineteen people dead in the attack, verified by two sources."),
    dict(num="9", kicker="IRAN  ·  GULF", scene=scene_ships,
         headline="US tells citizens to leave Iran; Iran hits US targets",
         deck="Third strike on US targets in Bahrain after a two-month pause."),
]

BRIEFS = [
    ("SPACE", "Pakistan's first astronaut reaches Tiangong station",
     "Muhammad Zeeshan Ali arrives aboard Shenzhou-24."),
    ("SPACE", "FCC approves SpaceX plan for one million satellites",
     "The largest satellite constellation ever cleared."),
    ("CULTURE", "Miss Universe 2026: Jennifer Barreto of Puerto Rico wins",
     "Crowned in San Juan in front of a home crowd."),
    ("SPORT", "Liverpool beat Club Brugge 3-0 in the Champions League",
     "A comfortable night at Anfield for the Reds."),
    ("USA", "Macy's Thanksgiving parade delayed by bad weather",
     "High winds hold back the floats in New York."),
    ("CHINA", "Hong Kong renovation fire kills 168",
     "The deadliest blaze in the city in decades."),
    ("EUROPE", "Spain calls snap election for Sunday; right leads polls",
     "Voters head to the polls days after the announcement."),
    ("ASIA", "Kim Jong Un vows to expand North Korea's nuclear arsenal",
     "Pyongyang doubles down on its weapons programme."),
    ("S. AMERICA", "Colombia police free 76 supermarket hostages",
     "All hostages released alive after the siege."),
    ("DIPLOMACY", "Australia and Solomon Islands sign security pact",
     "Canberra deepens its Pacific security ties."),
    ("TECH", "Huawei found guilty of stealing US trade secrets",
     "A US court rules against the Chinese giant."),
    ("MIDDLE EAST", "Netanyahu graft case: judge suggests dropping charges",
     "The long-running corruption trial may end."),
]

MICROS = [
    "Italy to recruit 500,000 foreign workers, 2026-28",
    "Bangladesh press crackdown: 84 journalists held, 19 dead",
    "Pakistan, Saudi Arabia and Turkiye activate joint defence pact",
    "Poland declares a no-fly zone",
    "Georgia marks two years of pro-EU protests",
    "China runs Interpol from inside: 14,000+ returned since 2014",
    "US pressures the International Criminal Court",
    "Ukraine hits Crimea Bridge, a cargo ship and a Russian warship",
    "BepiColombo arrives at Mercury (ESA)",
    "Venezuela's debt stands at $237.5 billion",
    "India marks Constitution Day, 18 years since 26/11",
    "Bangladesh garment wages rise 36%",
    "Colombia marks 10 years of the peace deal",
    "Petrobras unveils a $122bn plan",
    "Duran Duran guitarist Andy Taylor dies, aged 65",
    "German ship broker accused of supplying Channel smuggling gangs",
    "DR Congo demands answers over Uganda general's threat",
]


def build():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)

    # ---------------- masthead
    d.rectangle([0, 0, W, 84], fill=NAVY)
    d.text((16, 8), "THE WORLD TODAY", font=font(NOTO_SERIF_B, 42), fill=(255, 255, 255))
    d.text((16, 56), "THURSDAY 26 NOVEMBER 2026",
           font=font(NOTO_SANS_B, 19), fill=(255, 210, 60))
    d.text((W - 16, 56), "38 STORIES  ·  9 REGIONS", font=font(NOTO_SANS_B, 14),
           fill=(200, 215, 230), anchor="ra")
    d.text((W - 16, 12), "ONE DAY  ·  ONE PAGE", font=font(NOTO_SANS_B, 13),
           fill=(200, 215, 230), anchor="ra")

    # ---------------- heroes (y 92..330)
    hy, hh = 92, 238
    col_w, gap = 328, 8
    for i, hro in enumerate(HEROES):
        x = 12 + i * (col_w + gap)
        d.rectangle([x, hy, x + col_w, hy + hh], fill=(255, 255, 255),
                    outline=(180, 175, 165), width=1)
        hro["scene"](d, x + 1, hy + 1, col_w - 2, 108)
        ty = hy + 116
        d.text((x + 10, ty), hro["kicker"], font=font(NOTO_SANS_B, 11), fill=RED)
        ty += 16
        ty = draw_fit(d, hro["headline"], font(NOTO_SERIF_B, 24), x + 10, ty,
                      col_w - 20, 2, 29, tag="hero " + hro["num"])
        ty += 4
        draw_fit(d, hro["deck"], font(NOTO_SANS, 13), x + 10, ty, col_w - 20, 2, 16,
                 tag="hero deck " + hro["num"])

    # ---------------- map + honesty box (y 338..448)
    my, mh = 338, 110
    d.text((12, my), "WHERE IT HAPPENED", font=font(NOTO_SANS_B, 12), fill=NAVY)
    draw_map(d, 12, my + 18, 640, mh - 18)
    bx = 664
    d.rectangle([bx, my + 18, 1012, my + mh], fill=(255, 250, 235),
                outline=RED, width=2)
    d.text((bx + 10, my + 24), "CLAIMED vs CONFIRMED", font=font(NOTO_SANS_B, 13),
           fill=RED)
    honesty = [
        "Ras Tanura hit: Houthi CLAIM only; damage not confirmed.",
        "Hormuz mines: Iranian CLAIM; not independently confirmed.",
        "Russian toll: LEAKED data; Kremlin denies it.",
    ]
    hyy = my + 42
    for line in honesty:
        draw_fit(d, line, font(NOTO_SANS, 11), bx + 10, hyy, 328, 1, 14,
                 tag="honesty")
        hyy += 22

    # ---------------- mid (y 456..664, 2 rows x 3 cols)
    my0 = 456
    mw, mh2 = 328, 100
    for i, mid in enumerate(MIDS):
        r, c = divmod(i, 3)
        x = 12 + c * (mw + gap)
        y = my0 + r * (mh2 + 8)
        d.rectangle([x, y, x + mw, y + mh2], fill=(255, 255, 255),
                    outline=(180, 175, 165), width=1)
        mid["scene"](d, x + 1, y + 1, 96, mh2 - 2)
        tx = x + 104
        d.text((tx, y + 6), mid["kicker"], font=font(NOTO_SANS_B, 10), fill=RED)
        ty = draw_fit(d, mid["headline"], font(NOTO_SANS_B, 15), tx, y + 22,
                      mw - 112, 2, 18, tag="mid " + mid["num"])
        draw_fit(d, mid["deck"], font(NOTO_SANS, 11), tx, ty + 2, mw - 112, 2, 14,
                 tag="mid deck " + mid["num"])

    # ---------------- briefs (y 672..868, 2 cols x 6 rows)
    by0 = 672
    bw, bh = 500, 32
    d.text((12, by0 - 2), "", font=font(NOTO_SANS_B, 11), fill=NAVY)
    for i, (kick, head, deck) in enumerate(BRIEFS):
        r, c = divmod(i, 2)
        x = 12 + c * (bw + 8)
        y = by0 + r * (bh + 1)
        if i == 0:
            scene_rocket(d, x, y + 2, 28, 28)
            tx = x + 34
        else:
            tx = x
        d.text((tx, y), kick + "  ", font=font(NOTO_SANS_B, 11), fill=RED)
        kw = text_w(d, kick + "  ", font(NOTO_SANS_B, 11))
        draw_fit(d, head, font(NOTO_SANS_B, 12), tx + kw, y, bw - kw - (34 if i == 0 else 0),
                 1, 15, tag="brief " + str(i + 10))
        draw_fit(d, deck, font(NOTO_SANS, 11), tx, y + 15, bw - (34 if i == 0 else 0),
                 1, 14, tag="brief deck " + str(i + 10))
        d.line([x, y + bh - 2, x + bw, y + bh - 2], fill=(215, 210, 200), width=1)

    # ---------------- micro (y 876..982, 2 cols x 9 rows)
    my0 = 874
    d.text((12, my0), "ALSO TODAY", font=font(NOTO_SANS_B, 12), fill=NAVY)
    d.text((W - 12, my0), "17 MORE STORIES", font=font(NOTO_SANS_B, 11), fill=GREY,
           anchor="ra")
    rows = 9
    for i, line in enumerate(MICROS):
        c, r = divmod(i, rows)
        x = 12 + c * 506
        y = my0 + 16 + r * 10
        draw_fit(d, "•  " + line, font(NOTO_SANS, 10), x, y, 494, 1, 12,
                 tag="micro " + str(i + 23))

    # ---------------- footer (y 986..1024)
    d.line([12, 986, 1012, 986], fill=NAVY, width=2)
    d.text((12, 992), "Sources: Reuters · BBC Russian · AP · ESA · Mediazona · OneTurn",
           font=font(NOTO_SANS, 11), fill=GREY)
    d.text((12, 1007), "Events first reported 26 Nov 2026 unless dated. "
           "All illustrations drawn for this page; no photographs.",
           font=font(NOTO_SANS, 11), fill=GREY)
    d.text((W - 12, 1007), "THE WORLD TODAY", font=font(NOTO_SERIF_B, 12),
           fill=NAVY, anchor="ra")

    if TRUNCATIONS:
        for t in TRUNCATIONS:
            print("TRUNCATED:", t, file=sys.stderr)
        raise SystemExit("render aborted: text truncated")
    print("no truncations")
    return img


if __name__ == "__main__":
    out = sys.argv[1] if len(sys.argv) > 1 else "entry.png"
    image = build()
    image.save(out, "PNG", optimize=True)
    print("wrote", out)
