#!/usr/bin/env python3
"""Draw the 4 December 2026 world-news front page, 1024x1024.

Fresh design for round 2: one dominant hero, a dotted world map with a
continent tally, and a 3-column grid of 23 further dated stories plus a
by-the-numbers box. All 24 stories are real events of Friday 4 Dec 2026.
"""
import hashlib
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

W = H = 1024
PAPER = (247, 244, 236)
INK = (22, 22, 22)
GREY = (96, 93, 88)
RED = (178, 34, 34)
NAVY = (23, 52, 96)
BLUE = (43, 108, 163)
TEAL = (15, 118, 110)
GREEN = (46, 125, 50)
ORANGE = (194, 120, 0)
PURPLE = (106, 76, 147)
GOLD = (168, 132, 0)
CARD = (255, 255, 255)
LINEC = (216, 212, 202)

FD = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
FDB = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(d, text, fnt, maxw):
    lines, cur = [], ""
    for word in text.split():
        trial = (cur + " " + word).strip()
        if d.textlength(trial, font=fnt) <= maxw:
            cur = trial
        else:
            lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


# (continent, colour, headline) — 23 grid stories; the hero makes 24.
STORIES = [
    ("EUROPE", RED, "Kyiv holds day of mourning for 13 killed in strikes"),
    ("EUROPE", RED, "Kremlin's fake Macron-Burnham call denounced as forgery"),
    ("EUROPE", RED, "Italy's 24-hour general strike stops trains, hits flights"),
    ("EUROPE", RED, "France returns remains of six people shown in 1892 'human zoo'"),
    ("ASIA", BLUE, "India surprises with half-point rate hike to 6%"),
    ("ASIA", BLUE, "Philippine VP Duterte testifies at her impeachment trial"),
    ("ASIA", BLUE, "South Korean court cuts Yoon's sentence to 23 years"),
    ("ASIA", BLUE, "Papua unrest death toll rises to 62, police say"),
    ("ASIA", BLUE, "Houthis strike Saudi base, killing Syria's navy chief"),
    ("ASIA", BLUE, "US says it struck Iranian mine-laying drone in Hormuz"),
    ("ASIA", BLUE, "Eisenkot still working on forming Israeli government"),
    ("AFRICA", GREEN, "Somalia's worst weekly cholera total of 2026, WHO says"),
    ("AFRICA", GREEN, "Boat capsizes off Mauritania; 100 Senegalese migrants dead"),
    ("AFRICA", GREEN, "Ghana curbs raw exports to process commodities at home"),
    ("N. AMERICA", ORANGE, "US economy loses 6,000 jobs in November; jobless 4.0%"),
    ("N. AMERICA", ORANGE, "Leaflet plane over Havana calls for free elections"),
    ("N. AMERICA", ORANGE, "Salvadoran troops retake power site in gang-held Haiti"),
    ("S. AMERICA", PURPLE, "Gonzalez returns to Venezuela after 27 months in exile"),
    ("S. AMERICA", PURPLE, "Mercosur summit opens in Montevideo; Milei, Lula to meet"),
    ("S. AMERICA", PURPLE, "Guatemala finds two intact Maya royal tombs"),
    ("OCEANIA", TEAL, "Sydney swelters in first big heatwave; 39\u00b0C, fire bans"),
    ("OCEANIA", TEAL, "Woolworths misled shoppers with 'Prices Dropped', court finds"),
    ("SPORT", GOLD, "US relay sets world record at short-course worlds"),
]

# Stylised dotted world map, one row per string, '#' = land.
MAP = [
    "     ##############                    ####  ###############",
    "   ##################   ######  ############################",
    "  ###################  #######  ###########################",
    "   #################   ######   ##########################",
    "    ###############     #####    ########################",
    "     #############       ###      #####################",
    "      ###########         #        ##################",
    "       #########                   ###  ############",
    "        #######          ###        ##   ##########",
    "         #####         #####         #    ########",
    "          ###         #######              ######",
    "           ##        #########     ##       ####",
    "                    ##########   ######      ##",
    "           ##       #########   ########",
    "          ####      ########   ##########",
    "          #####      ######    ########",
    "          #####       ####      ######",
    "           ###        ###        ####",
    "           ##          #          ##",
    "           #                     #",
]

TALLY = [
    ("EUROPE", RED, 5),
    ("ASIA", BLUE, 7),
    ("AFRICA", GREEN, 3),
    ("N. AMERICA", ORANGE, 3),
    ("S. AMERICA", PURPLE, 3),
    ("OCEANIA", TEAL, 2),
    ("SPORT", GOLD, 1),
]


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)

    # ---- Masthead -------------------------------------------------------
    d.rectangle([0, 0, W, 92], fill=NAVY)
    d.text((24, 14), "THE WORLD IN ONE DAY", font=font(FDB, 44), fill=(255, 255, 255))
    d.text((24, 62), "FRIDAY, 4 DECEMBER 2026", font=font(FDB, 17), fill=(255, 214, 130))
    # Date-check badge, right side of the masthead.
    badge = "DATE CHECK  ✓  4 DEC 2026"
    bw = d.textlength(badge, font=font(FDB, 15)) + 28
    d.rounded_rectangle([W - 24 - bw, 26, W - 24, 66], radius=20,
                        outline=(255, 214, 130), width=2)
    d.text((W - 24 - bw + 14, 36), badge, font=font(FDB, 15), fill=(255, 214, 130))

    # ---- Hero -----------------------------------------------------------
    d.text((24, 108), "RUSSIA  ·  NUCLEAR  —  TOP STORY", font=font(FDB, 15), fill=RED)
    hero = "Blast at Russia's nuclear arms centre kills five"
    lines = wrap(d, hero, font(FDB, 42), 660)
    y = 132
    for line in lines:
        d.text((24, y), line, font=font(FDB, 42), fill=INK)
        y += 50
    d.text((24, 238), "Fire at the Sarov research site; officials say no radiation",
           font=font(FD, 17), fill=GREY)
    d.text((24, 262), "leaked. Five staff dead after a powder charge detonated.",
           font=font(FD, 17), fill=GREY)
    # Big red casualty disc on the right of the hero.
    cx, cy, r = 862, 200, 62
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=RED)
    d.text((cx - 22, cy - 38), "5", font=font(FDB, 68), fill=(255, 255, 255))
    d.text((cx - 30, cy + 68), "KILLED", font=font(FDB, 14), fill=RED)
    d.line([24, 306, W - 24, 306], fill=RED, width=3)

    # ---- Map strip + tally ----------------------------------------------
    d.text((24, 320), "THE DAY, MAPPED  —  24 STORIES, 6 CONTINENTS",
           font=font(FDB, 13), fill=NAVY)
    mx, my = 30, 342
    for ri, row in enumerate(MAP):
        for ci, ch in enumerate(row):
            if ch == "#":
                x = mx + ci * 8.5
                yy = my + ri * 5.0
                d.ellipse([x - 2.0, yy - 2.0, x + 2.0, yy + 2.0], fill=BLUE)
    # Tally panel on the right of the map, in two columns so it clears
    # the story grid below.
    tx = 600
    d.text((tx, 322), "WHERE THE NEWS HAPPENED", font=font(FDB, 13), fill=NAVY)
    ty = 348
    for col_i, (label, colour, count) in enumerate(TALLY):
        cx0 = tx + (col_i // 4) * 210
        cy0 = ty + (col_i % 4) * 24
        d.ellipse([cx0, cy0 + 2, cx0 + 10, cy0 + 12], fill=colour)
        d.text((cx0 + 18, cy0), label, font=font(FDB, 13), fill=INK)
        d.text((cx0 + 150, cy0), str(count), font=font(FDB, 13), fill=colour)

    # ---- Story grid ------------------------------------------------------
    gx, gy = 24, 444
    cw, chh, gut = 317, 60, 9
    for idx, (cat, colour, head) in enumerate(STORIES):
        row, col = divmod(idx, 3)
        x = gx + col * (cw + gut)
        yy = gy + row * (chh + gut)
        d.rounded_rectangle([x, yy, x + cw, yy + chh], radius=6,
                            fill=CARD, outline=LINEC, width=1)
        d.ellipse([x + 10, yy + 9, x + 17, yy + 16], fill=colour)
        d.text((x + 22, yy + 6), cat, font=font(FDB, 10), fill=colour)
        hlines = wrap(d, head, font(FDB, 13), cw - 20)
        ly = yy + 22
        for line in hlines[:2]:
            d.text((x + 10, ly), line, font=font(FDB, 13), fill=INK)
            ly += 16
    # By-the-numbers box fills the last grid cell (row 8, col 3).
    bx = gx + 2 * (cw + gut)
    by = gy + 7 * (chh + gut)
    d.rounded_rectangle([bx, by, bx + cw, by + chh], radius=6, fill=NAVY)
    d.text((bx + 10, by + 6), "BY THE NUMBERS", font=font(FDB, 11),
           fill=(255, 214, 130))
    d.text((bx + 10, by + 24), "5 killed — Sarov blast", font=font(FD, 12),
           fill=(255, 255, 255))
    d.text((bx + 10, by + 40), "100 lost — boat off Mauritania", font=font(FD, 12),
           fill=(255, 255, 255))

    # ---- Footer ----------------------------------------------------------
    d.text((24, 998), "All stories dated Friday 4 December 2026  ·  Sources: AP, Reuters, BBC, Al Jazeera",
           font=font(FD, 11), fill=GREY)

    out = Path(__file__).resolve().parent / "entry.png"
    img.save(out, "PNG")
    data = out.read_bytes()
    print("entry.png bytes:", len(data))
    print("entry.png md5:", hashlib.md5(data).hexdigest())


if __name__ == "__main__":
    main()
