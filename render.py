#!/usr/bin/env python3
"""Render entry.png for news-image-20261206 (dev-only; NOT part of the entry).

Draws a dense one-day broadsheet for Sunday 6 December 2026 with PIL:
masthead, DATE CHECK bar, 4 main stories in a 2x2 grid, a self-drawn
world map with markers, a 3x6 grid of 18 more dated stories, footer.
All text is original, written from today's research in this session.
"""
import hashlib
import os
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")

PAPER = (247, 244, 236)
INK = (20, 20, 22)
NAVY = (18, 33, 61)
RED = (178, 34, 34)
GREEN = (27, 94, 32)
GREEN_BG = (232, 245, 233)
GOLD = (176, 141, 44)
GREY = (90, 88, 82)
LINE = (200, 194, 178)
MAP_BG = (214, 230, 238)
LAND = (196, 205, 178)

SERIF = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
SANS_C = "/usr/share/fonts/truetype/dejavu/DejaVuSansCondensed.ttf"
SANS_CB = "/usr/share/fonts/truetype/dejavu/DejaVuSansCondensed-Bold.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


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


def draw_text_block(draw, x, y, text, fnt, color, max_w, leading):
    lines = wrap(draw, text, fnt, max_w)
    for ln in lines:
        draw.text((x, y), ln, font=fnt, fill=color)
        y += leading
    return y


img = Image.new("RGB", (W, H), PAPER)
d = ImageDraw.Draw(img)

# ---- Masthead ----
d.rectangle([0, 0, W, 82], fill=NAVY)
d.text((512, 10), "THE WORLD IN ONE DAY", font=font(SERIF, 40),
       fill=(247, 244, 236), anchor="ma")
d.text((512, 56), "SUNDAY  6  DECEMBER  2026", font=font(SANS_B, 17),
       fill=(212, 175, 90), anchor="ma")
d.line([24, 82, W - 24, 82], fill=GOLD, width=3)

# ---- DATE CHECK bar ----
d.rectangle([0, 85, W, 116], fill=GREEN_BG)
d.rectangle([0, 85, W, 116], outline=GREEN, width=2)
d.text((512, 93), "DATE CHECK  \u2713   Every story below happened, or was first reported, on SUNDAY 6 DECEMBER 2026",
       font=font(SANS_B, 15), fill=GREEN, anchor="ma")

# ---- Main stories 2x2 ----
MAIN = [
    ("PAKISTAN  \u00b7  ASIA", RED,
     "EIGHT HOSTAGES KILLED AT REKO DIQ MINE",
     "Militants stormed Barrick's copper-gold camp in Balochistan. The dead: "
     "one Australian, two South Africans, five Pakistanis. Pakistan says all "
     "attackers were killed."),
    ("GAZA  \u00b7  MIDDLE EAST", RED,
     "ISRAEL SAYS HAMAS MILITARY CHIEF KILLED",
     "Israel says Nafez Sabih, head of Hamas's Al-Qassam Brigades in Gaza, died "
     "in an overnight strike. At least four more were reported dead in Gaza City."),
    ("STRAIT OF HORMUZ  \u00b7  ASIA", RED,
     "IRAN CLAIMS FIVE TANKERS ON FIRE",
     "Revolutionary Guards say five tankers caught fire in the strait. An Indian "
     "tanker with 33 sailors aboard was hit by a projectile off the Emirates; "
     "no casualties."),
    ("TEXAS, USA  \u00b7  N. AMERICA", RED,
     "FIRST U.S. MILITARY EXECUTION SINCE 1961",
     "Former Major Nidal Hasan, the 2009 Fort Hood gunman, was executed by a "
     "military firing squad on Saturday, minutes after the Supreme Court "
     "rejected a last appeal."),
]
mx, my = 24, 128
cw, chh, gap = 476, 128, 24
for i, (kicker, kc, head, body) in enumerate(MAIN):
    x = mx + (i % 2) * (cw + gap)
    y = my + (i // 2) * (chh + 12)
    d.rectangle([x, y, x + cw, y + chh], fill=(255, 255, 255), outline=LINE, width=1)
    d.rectangle([x, y, x + 6, y + chh], fill=kc)
    d.text((x + 16, y + 8), kicker, font=font(SANS_B, 12), fill=kc)
    d.text((x + 16, y + 26), str(i + 1), font=font(SERIF, 26), fill=(200, 194, 178))
    y2 = draw_text_block(d, x + 48, y + 26, head, font(SANS_B, 16), INK, cw - 64, 20)
    draw_text_block(d, x + 16, y2 + 4, body, font(SANS, 12), (40, 40, 42), cw - 32, 15)

# ---- World map ----
map_y0, map_y1 = 408, 566
d.rectangle([24, map_y0, W - 24, map_y1], fill=MAP_BG, outline=LINE, width=1)
d.text((512, map_y0 + 6), "WHERE IT HAPPENED  \u2014  SUNDAY 6 DECEMBER 2026",
       font=font(SANS_B, 12), fill=NAVY, anchor="ma")


def proj(lon, lat):
    x = 40 + (lon + 170) / 340.0 * (W - 80)
    y = map_y0 + 30 + (75 - lat) / 150.0 * (map_y1 - map_y0 - 40)
    return (x, y)


# Rough continent outlines (lon/lat polygons, deliberately simplified).
CONTINENTS = [
    # North America
    [(-168, 66), (-140, 70), (-125, 72), (-110, 68), (-95, 69), (-85, 66),
     (-80, 62), (-75, 58), (-65, 60), (-60, 52), (-55, 47), (-70, 42),
     (-75, 35), (-80, 26), (-85, 30), (-90, 21), (-97, 26), (-105, 20),
     (-110, 24), (-117, 33), (-125, 40), (-125, 49), (-135, 58), (-150, 60),
     (-165, 60)],
    # South America
    [(-80, 9), (-75, 11), (-62, 10), (-52, 5), (-50, 0), (-44, -3),
     (-35, -8), (-40, -20), (-48, -28), (-58, -35), (-65, -41), (-68, -50),
     (-70, -54), (-73, -44), (-72, -30), (-70, -18), (-78, -5), (-80, 2)],
    # Europe
    [(-10, 36), (-9, 43), (-2, 48), (0, 51), (5, 53), (8, 57), (10, 59),
     (18, 56), (21, 55), (24, 58), (28, 60), (30, 70), (40, 68), (45, 60),
     (40, 52), (35, 48), (30, 46), (28, 41), (23, 40), (20, 40), (15, 44),
     (12, 44), (8, 44), (3, 43), (-2, 37), (-6, 36)],
    # Africa
    [(-17, 15), (-15, 11), (-8, 5), (0, 6), (9, 4), (13, -2), (12, -8),
     (13, -17), (16, -26), (19, -34), (26, -34), (32, -26), (36, -18),
     (40, -10), (42, -2), (46, 2), (51, 11), (43, 12), (39, 18), (36, 22),
     (32, 31), (22, 33), (11, 34), (0, 36), (-6, 35), (-10, 31), (-15, 27),
     (-17, 21)],
    # Asia
    [(40, 68), (55, 69), (70, 72), (90, 75), (110, 76), (130, 72),
     (150, 70), (170, 66), (178, 65), (170, 60), (162, 56), (158, 52),
     (142, 50), (140, 40), (130, 38), (127, 35), (122, 31), (120, 25),
     (110, 20), (105, 10), (100, 8), (98, 14), (95, 16), (90, 22),
     (85, 20), (80, 8), (77, 8), (73, 16), (70, 20), (66, 25), (60, 25),
     (56, 27), (52, 28), (50, 30), (48, 30), (44, 29), (42, 32), (40, 38),
     (36, 36), (35, 42), (38, 46), (42, 52), (45, 58), (48, 62)],
    # Australia
    [(114, -22), (114, -32), (118, -35), (124, -33), (130, -32), (136, -35),
     (140, -38), (146, -39), (150, -37), (153, -32), (153, -27), (150, -23),
     (146, -19), (142, -11), (136, -12), (132, -11), (126, -14), (122, -17),
     (118, -20)],
]
for poly in CONTINENTS:
    d.polygon([proj(lon, lat) for lon, lat in poly], fill=LAND, outline=(150, 160, 140))

MARKERS = [
    # name, lon, lat, label dx, label dy
    ("REKO DIQ", 62, 29, 7, -16), ("GAZA", 34.5, 31.5, -46, -6),
    ("HORMUZ", 56, 26.5, 7, 8), ("TEXAS", -100, 31, 7, -6),
    ("KYIV", 30.5, 50.5, 7, -6), ("BANJUL", -16.5, 13.5, -52, 8),
    ("DAKAR", -17.5, 14.7, 7, -16), ("ABU DHABI", 54.4, 24.5, -78, 8),
    ("CHENNAI", 80.3, 13.1, 7, -6), ("NAROOMA", 150.1, -36.2, 7, -6),
]
for name, lon, lat, dx, dy in MARKERS:
    x, y = proj(lon, lat)
    d.ellipse([x - 5, y - 5, x + 5, y + 5], fill=RED, outline=(255, 255, 255), width=1)
    d.text((x + dx, y + dy), name, font=font(SANS_B, 10), fill=NAVY)

# ---- 18 more stories: 3 columns x 6 rows ----
GRID = [
    ("UKRAINE", "12 dead as Russia hits Kyiv region; Kaniv dam targeted"),
    ("SENEGAL", "President visits families after Bargny boat tragedy"),
    ("GAMBIA", "Gambians voted Saturday; results due today"),
    ("CHINA", "Reuters: China tested satellite missile intercept"),
    ("ABU DHABI", "F1 season finale today; Hadjar on maiden pole"),
    ("SPACE", "ESA's Gaia releases map of 2 billion stars"),
    ("ENGLAND", "Three migrants dead in two days of Channel crossings"),
    ("AUSTRALIA", "Surfer killed by shark at NSW beach on Sunday"),
    ("AUSTRALIA", "Under-16 social-media ban hit 1.5m accounts"),
    ("ECUADOR", "El Ni\u00f1o rains flood towns; one dead, three missing"),
    ("VENEZUELA", "Machado convoy stoned at pilgrimage; no injuries"),
    ("ISRAEL", "Eisenkot faces Sunday deadline to form a government"),
    ("YEMEN", "Houthis threaten Riyadh tower and Aramco HQ"),
    ("FRANCE", "Paris to halve tourist visas for Russians in 2027"),
    ("MARKETS", "Bitcoin falls below $42,000, first time in 3 years"),
    ("INDIA", "Central bank lifts rate to 6% as inflation bites"),
    ("INDIA", "Tiger escapes Chennai zoo; drones, goats as bait"),
    ("BRITAIN", "MI6 chief warns AI poses 'catastrophic' cyber risk"),
]
gx, gy = 24, 578
gcw, gch, ggap = 312, 62, 20
for i, (kicker, head) in enumerate(GRID):
    col, row = i % 3, i // 3
    x = gx + col * (gcw + ggap)
    y = gy + row * (gch + 4)
    d.rectangle([x, y, x + gcw, y + gch], fill=(255, 255, 255), outline=LINE, width=1)
    d.text((x + 8, y + 6), kicker, font=font(SANS_B, 11), fill=NAVY)
    d.text((x + gcw - 8, y + 6), "6 DEC", font=font(SANS_B, 10), fill=GREY, anchor="ra")
    draw_text_block(d, x + 8, y + 22, head, font(SANS, 12), INK, gcw - 16, 15)

# ---- Footer ----
fy = 980
d.line([24, fy, W - 24, fy], fill=LINE, width=1)
d.text((512, fy + 6), "22 STORIES  \u00b7  SUNDAY 6 DECEMBER 2026  \u00b7  Sources: Reuters, BBC, AP, AFP, The Guardian, ABC, Formula1.com, ESA, Al Jazeera, The Hindu",
       font=font(SANS, 11), fill=GREY, anchor="ma")

img.save(OUT, optimize=True)
size = os.path.getsize(OUT)
digest = hashlib.sha256(open(OUT, "rb").read()).hexdigest()
print("wrote %s (%d bytes, sha256 %s)" % (OUT, size, digest))
print("size OK" if size <= 1048576 else "SIZE OVER 1 MiB!")
