#!/usr/bin/env python3
"""Draws the 28 November 2026 front page: one 1024px broadsheet."""

from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parent
OUT = ROOT / "out"

W = H = 1024
M = 30
PAPER = (247, 244, 235)
BAND = (238, 233, 221)
INK = (25, 22, 19)
RED = (146, 30, 22)
GREY = (104, 97, 87)
FAINT = (196, 188, 174)
LAND = (176, 168, 153)

_fonts = {}


def fnt(size):
    if size not in _fonts:
        _fonts[size] = ImageFont.load_default(size=size)
    return _fonts[size]


def tw(draw, s, size, tracking=0.0):
    f = fnt(size)
    if not tracking:
        return draw.textlength(s, font=f)
    return sum(draw.textlength(c, font=f) for c in s) + tracking * (len(s) - 1)


def text(draw, x, baseline, s, size, fill=INK, tracking=0.0, bold=False, align="left"):
    """Letter-spaced text on a baseline; returns the advance width."""
    total = tw(draw, s, size, tracking)
    if align == "center":
        x -= total / 2
    elif align == "right":
        x -= total
    stroke = 1 if bold and size >= 12 else 0
    for ch in s:
        draw.text((x, baseline), ch, font=fnt(size), fill=fill, anchor="ls",
                  stroke_width=stroke, stroke_fill=fill)
        x += draw.textlength(ch, font=fnt(size)) + tracking
    return total


def wrap(draw, s, size, width, tracking=0.0):
    words = s.split()
    lines, cur = [], ""
    for word in words:
        cand = f"{cur} {word}".strip()
        if tw(draw, cand, size, tracking) <= width or not cur:
            cur = cand
        else:
            lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def para(draw, x, baseline, s, size, width, leading, fill=INK):
    for line in wrap(draw, s, size, width):
        text(draw, x, baseline, line, size, fill)
        baseline += leading
    return baseline


def rule(draw, y, x0=M, x1=W - M, color=INK, weight=1):
    draw.rectangle([x0, y, x1, y + weight - 1], fill=color)


def section(draw, x, y, w, title):
    text(draw, x, y, title, 11.5, INK, 1.4, bold=True)
    rule(draw, y + 6, x, x + w, RED, 2)
    return y + 24


def item(draw, x, y, w, head, deck, hs=16, ds=10.4, gap=8):
    for line in wrap(draw, head, hs, w - 1):
        text(draw, x, y, line, hs, INK, 0, bold=True)
        y += hs + 2.5
    if deck:
        for line in wrap(draw, deck, ds, w - 1):
            text(draw, x, y + 1, line, ds, GREY)
            y += ds + 2.2
    return y + gap


def brief(draw, x, y, w, label, body, size=10.1, leading=12.0):
    tag = label.upper() + ": "
    lw = tw(draw, tag, size, 0.6)
    text(draw, x, y, tag, size, RED, 0.6, bold=True)
    line, lines, avail = "", [], w - lw
    for word in body.split():
        cand = f"{line} {word}".strip()
        if tw(draw, cand, size) <= avail or not line:
            line = cand
        else:
            lines.append(line)
            line = word
            avail = w
    if line:
        lines.append(line)
    text(draw, x + lw, y, lines[0], size, GREY)
    yy = y + leading
    for extra in lines[1:]:
        text(draw, x, yy, extra, size, GREY)
        yy += leading
    return yy + 4


# Coarse land mask for the strip map: 72 columns of 5 degrees, rows from
# 82N down to 50S. Each row is a list of half-open column ranges.
LAND_ROWS = [
    [(10, 19), (33, 37), (40, 42)],
    [(8, 22), (32, 37), (52, 69)],
    [(6, 23), (32, 36), (36, 41), (41, 71)],
    [(6, 24), (33, 36), (35, 41), (41, 72)],
    [(6, 25), (33, 43), (42, 72)],
    [(7, 26), (32, 44), (43, 70)],
    [(8, 25), (32, 43), (42, 68)],
    [(10, 24), (32, 46), (44, 53), (52, 66)],
    [(12, 23), (32, 47), (45, 53), (50, 55), (55, 63)],
    [(16, 23), (32, 48), (45, 52), (50, 54), (56, 62)],
    [(17, 24), (22, 29), (33, 48), (50, 54), (56, 62)],
    [(20, 29), (34, 47), (56, 64)],
    [(20, 30), (34, 46), (57, 65), (63, 68)],
    [(20, 30), (34, 45), (57, 66), (61, 69)],
    [(20, 30), (34, 44), (60, 69)],
    [(21, 30), (35, 43), (60, 68)],
    [(21, 29), (35, 42), (61, 67)],
    [(22, 28), (36, 41), (62, 68)],
    [(22, 27), (64, 66), (69, 71)],
    [(23, 26), (69, 71)],
]


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)

    # Masthead
    text(d, M, 22, "THE SATURDAY EDITION", 9.5, RED, 1.8, bold=True)
    text(d, W - M, 22, "A ONE-PAGE BROADSHEET", 9.5, GREY, 1.4, align="right")

    mast = "THE WORLD IN ONE DAY"
    size = 80
    while tw(d, mast, size, 1.6) > 952:
        size -= 2
    text(d, W / 2, 112, mast, size, INK, 1.6, bold=True, align="center")

    rule(d, 126, weight=4)
    text(d, M, 144, "SATURDAY'S NEWS FROM FIVE CONTINENTS, ON ONE PAGE",
         10, GREY, 1.2)
    text(d, W - M, 144, "ONE PAGE · ONE DAY", 10, GREY, 1.2, align="right")

    # Date block
    d.rectangle([M, 158, W - M, 218], fill=INK)
    text(d, M + 14, 203, "Saturday, 28 November 2026", 36, PAPER, 0, bold=True)
    text(d, W - M - 14, 203, "THE DAY'S EDITION", 8.5, BAND, 1.8,
         align="right")

    d.rectangle([M, 231, M + 5, 236], fill=RED)
    label = "DATE CHECK"
    text(d, M + 13, 239, label, 13.2, RED, 1.2, bold=True)
    lx = M + 13 + tw(d, label, 13.2, 1.2) + 8
    text(d, lx, 239,
         ": every dispatch below was reported on Saturday, 28 November 2026.",
         13.2, INK)

    # Lead story
    text(d, M, 268, "AFGHANISTAN  ·  KUNAR PROVINCE", 11, RED, 1.5, bold=True)
    b = 316
    for line in ["Blast beside Afghan school", "kills seven students"]:
        text(d, M, b, line, 45, INK, 0, bold=True)
        b += 50
    para(d, M, 398,
         "An explosion at a depot storing mining explosives beside a middle "
         "school in Asadabad killed seven students on Saturday morning and "
         "injured up to 99, officials said. The blast appears to have been "
         "caused by negligence; the toll may rise.",
         15, 606, 19.5)
    text(d, M, 474, "7 KILLED   ·   UP TO 99 INJURED   ·   TOLL MAY RISE",
         14, RED, 0.8, bold=True)

    # Right rail of the hero band
    d.rectangle([642, 258, 642, 480], fill=FAINT)
    text(d, 662, 268, "UKRAINE  ·  RUSSIA", 10.5, RED, 1.4, bold=True)
    b = 294
    for line in ["Russia claims 1,246", "drones downed"]:
        text(d, 662, b, line, 26, INK, 0, bold=True)
        b += 29
    para(d, 662, 340,
         "Moscow says 400-plus headed for the capital; the claim is "
         "unverified. Ukraine counts 162 launched, 141 stopped.",
         11.8, 334, 14)

    rule(d, 390, 662, 996, FAINT, 1)
    text(d, 662, 404, "SAUDI ARABIA  ·  RIYADH", 10.5, RED, 1.4, bold=True)
    b = 432
    for line in ["Houthi missile downed", "over Riyadh"]:
        text(d, 662, b, line, 26, INK, 0, bold=True)
        b += 29
    para(d, 662, 478,
         "Saudi defences intercepted a Houthi cruise missile, the coalition "
         "says: the third weapon type in 72 hours.",
         11.8, 334, 14)

    # Atlas band
    d.rectangle([M, 502, W - M, 686], fill=BAND)
    text(d, M, 494, "WHERE THE NEWS HAPPENED", 11, INK, 1.5, bold=True)

    map_x, map_y, map_w, map_h = M, 514, 630, 158
    cell_w, cell_h = map_w / 72, map_h / 20
    for r, spans in enumerate(LAND_ROWS):
        for start, end in spans:
            for c in range(start, end):
                cx = map_x + (c + 0.5) * cell_w
                cy = map_y + (r + 0.5) * cell_h
                d.ellipse([cx - 1.9, cy - 1.9, cx + 1.9, cy + 1.9], fill=LAND)

    def mark(lon, lat, label, lx, ly):
        x = map_x + (lon + 180) / 360 * map_w
        y = map_y + (82 - lat) / 132 * map_h
        lw = tw(d, label, 11.5, 0.7)
        d.rectangle([lx - 3, ly - 11, lx + lw + 3, ly + 4], fill=BAND)
        d.line([x, y, min(max(x, lx), lx + lw), min(max(y, ly - 10), ly + 3)],
               fill=RED, width=1)
        d.ellipse([x - 5, y - 5, x + 5, y + 5], fill=BAND)
        d.ellipse([x - 3.5, y - 3.5, x + 3.5, y + 3.5], outline=RED, width=2)
        d.ellipse([x - 1.2, y - 1.2, x + 1.2, y + 1.2], fill=INK)
        text(d, lx, ly, label, 11.5, INK, 0.7, bold=True)

    mark(71, 34.5, "KUNAR", 445, 561)
    mark(37.6, 55.8, "MOSCOW", 371, 537)
    mark(46.7, 24.7, "RIYADH", 435, 584)
    mark(34.5, 31.5, "GAZA", 359, 587)
    mark(39.7, -4.0, "MOMBASA", 424, 619)
    mark(-74, -12.5, "PERU", 187, 611)
    mark(121, 24, "TAIWAN", 533, 573)
    mark(145, -37, "VICTORIA", 566, 647)

    text(d, M + 2, 677, "Datelines only. Map not to scale.", 8, GREY)
    text(d, W - M, 677, "8 DATELINES  ·  FIVE CONTINENTS", 8, GREY, 1.2,
         align="right")

    # Vertical timeline
    d.rectangle([667, 514, 667, 676], fill=FAINT)
    text(d, 682, 532, "THE DAY IN ORDER", 11, INK, 1.5, bold=True)
    d.rectangle([682, 548, 682, 668], fill=FAINT)
    timeline = [
        ("OVERNIGHT", "Russia reports 1,246 drones downed; Kyiv offers a "
                      "Black Sea truce."),
        ("MORNING", "Kunar depot blast kills seven students."),
        ("DAY", "Taiwan votes; Labor concedes Victoria; Kenya cult verdict."),
        ("TOMORROW", "Spain votes in a snap general election."),
    ]
    y = 544
    for phase, body in timeline:
        d.ellipse([678, y - 3.5, 685, y + 3.5], fill=RED)
        text(d, 694, y, phase, 8.4, RED, 1.2, bold=True)
        yy = y + 11
        for line in wrap(d, body, 10.6, 294):
            text(d, 694, yy, line, 10.6, INK)
            yy += 11.6
        y = yy + 4

    # Lower deck: four columns, uneven widths
    xs = [M, 276, 522, 768]
    ws = [232, 232, 232, 220]
    for x, w, title in zip(xs, ws, ["ASIA-PACIFIC", "EUROPE",
                                    "MIDDLE EAST & AFRICA", "AMERICAS & BRIEFS"]):
        section(d, x, 706, w, title)

    y = 738
    x, w = xs[0], ws[0]
    y = item(d, x, y, w, "Labor loses Victoria",
             "A conservative landslide ends 12 years of Labor; the Liberal "
             "leader becomes the state's first popularly elected female premier.")
    y = item(d, x, y, w, "China sends 33 warplanes",
             "Eight warships also circled the island on election day.")
    y = item(d, x, y, w, "Nuclear ban put to a vote",
             "A referendum asks voters whether to reverse the nuclear-free "
             "energy policy.")
    y = item(d, x, y, w, "Taiwan holds local elections",
             "Voting took place in 22 cities and counties on Saturday.")
    y = brief(d, x, y, w, "Kunar", "Toll may rise, officials warn.", size=10.1)

    y = 738
    x, w = xs[1], ws[1]
    y = item(d, x, y, w, "Germany approves 556bn euro budget",
             "The Bundestag approved the record 2027 budget 317-260, with EUR 210.4bn "
             "in new borrowing, the second-highest since WWII.")
    y = item(d, x, y, w, "Spain votes tomorrow",
             "Final polls put the People's Party ahead of the ruling "
             "Socialists; Vox is third.")
    y = item(d, x, y, w, "Kyiv offers Black Sea truce",
             "A truce at sea to let food exports flow; Moscow has not replied.")
    y = item(d, x, y, w, "S&P cuts France's outlook",
             "The wire roundup reported the move; no new rating figure was given.")

    y = 738
    x, w = xs[2], ws[2]
    y = item(d, x, y, w, "Strike kills two MSF staff",
             "Late Friday outside a Gaza City clinic; the army confirmed the "
             "strike. MSF has lost 17 staff.")
    y = item(d, x, y, w, "US disables ship off Oman",
             "The Palau-flagged Pacific Archer. US forces say it tried to "
             "breach the Iran blockade.")
    y = item(d, x, y, w, "Kenya cult leader guilty",
             "A Mombasa court found him guilty of manslaughter over 123 "
             "followers told to fast to death in Shakahola forest.")
    y = item(d, x, y, w, "Uganda starts Ebola trial",
             "Africa's first mRNA Ebola vaccine trial, against the "
             "Bundibugyo strain.")
    y = brief(d, x, y, w, "Libya",
              "Ukraine says its drones sank the Russian warship Merkury in Benghazi.", size=10.1)

    y = 738
    x, w = xs[3], ws[3]
    y = item(d, x, y, w, "Peru helicopter crash kills 8",
             "The Air Force aircraft went down in the VRAEM valley on a rescue "
             "mission; the pilot was the sole survivor.")
    y = item(d, x, y, w, "Argentina bars money printing",
             "Congress voted on Thursday to stop the central bank paying government bills, "
             "a pillar of the anti-inflation drive.")
    text(d, x, y + 2, "IN BRIEF", 9.5, RED, 1.4, bold=True)
    y += 20
    y = brief(d, x, y, w, "South Sudan",
              "Voter registration closes before elections on 11 February 2027.")
    y = brief(d, x, y, w, "Gaza", "MSF says 17 of its staff have now been killed.")
    y = brief(d, x, y, w, "Moscow",
              "No reply yet to Kyiv's Black Sea ceasefire offer.")
    y = brief(d, x, y, w, "Riyadh", "Third weapon type in 72 hours.")

    rule(d, 980, color=FAINT, weight=1)
    text(d, M, 1000, "THE WORLD IN ONE DAY  ·  SATURDAY 28 NOVEMBER 2026",
         8, GREY, 1.4)
    text(d, W - M, 1000, "PAGE 1 OF 1", 8, GREY, 1.4, align="right")

    OUT.mkdir(parents=True, exist_ok=True)
    img.save(OUT / "entry.png", format="PNG", optimize=True)
    img.save(ROOT / "entry.png", format="PNG", optimize=True)
    print(f"wrote out/entry.png ({(OUT / 'entry.png').stat().st_size} bytes)")


if __name__ == "__main__":
    main()
