#!/usr/bin/env python3
"""Render news-26-b111-numbers entry.png (1024x1024, deterministic, PIL build-time).
Layout V107: masthead -> 3 hero columns -> DATE CHECK -> 10 cards 5x2 ->
map (left) + timeline (right) -> ALSO 3 columns -> footer sources.
All text is English. All assertions must pass or the script exits non-zero.
"""
import os
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")

FD = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
FDB = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"


def F(size, bold=False):
    return ImageFont.truetype(FDB if bold else FD, size)


PAPER = (247, 243, 232)
INK = (20, 20, 20)
NAVY = (14, 42, 71)
NAVY2 = (24, 68, 110)
RED = (179, 38, 30)
TEAL = (14, 107, 92)
GOLD = (176, 124, 0)
GREY = (90, 90, 86)
LINE = (200, 192, 175)
CARD = (255, 255, 255)
SEA = (198, 222, 235)
LAND = (214, 226, 196)
LANDB = (150, 168, 130)

# ---------------- content ----------------
HEROES = [
    {
        "kick": "UNITED STATES  |  THANKSGIVING  [C]",
        "head": "Macy's 100th parade postponed by storm",
        "deck": ("100th parade postponed over an East Coast storm; gusts to "
                 "60 mph, wind warning from 10:00 Thu. Rescheduled Sat "
                 "28 Nov, 08:30 ET. Philadelphia's parade also cancelled."),
        "why": ("WHY IT MATTERS: The centenary parade, halted by weather "
                "for the first time ever."),
        "num": "100TH",
        "art": "balloon",
    },
    {
        "kick": "STRAIT OF HORMUZ  |  IRAN WAR  [CL]",
        "head": "IRGC claims 2 tankers hit by mines",
        "deck": ("IRGC claims 2 tankers hit by mines near Khasab; one "
                 "supertanker carried 2M barrels. Unverified; UKMTO "
                 "confirms a blast 50 nm west of Dubai. "
                 "Brent $93.8, +0.9% Thu."),
        "why": ("WHY IT MATTERS: The Iran war reaches the key oil "
                "chokepoint - shipping, oil, Gulf security."),
        "num": "2M BBL",
        "art": "tanker",
    },
    {
        "kick": "GLOBAL ECONOMY  |  TRADE  [C]",
        "head": "Trump tariffs: markets rebound",
        "deck": ("Markets rebound as Trump's new tariffs look milder than "
                 "feared: STOXX +1.6%, MSCI +0.4%. 14 partners hit, China "
                 "20%, EU 15%; levies will not stack on July rates. "
                 "Gold $3,572."),
        "why": ("WHY IT MATTERS: The tariff salvo lands softer than "
                "feared - relief from Frankfurt to Asia."),
        "num": "+1.6%",
        "art": "chart",
    },
]

CARDS = [
    ("GAZA", "[C]", "Strike kills Hamas education official",
     "Khaled Abu Nada and his wife die in Deir al-Balah; 9 killed "
     "overnight, 3rd night of strikes."),
    ("KYIV", "[C]", "Ballistic missiles hit Kyiv mall",
     "7 hurt as Russia fires missiles and 113 drones; 18 hurt in "
     "Kryvyi Rih; 5 jets damaged at Savasleyka."),
    ("BOGOR", "[C]", "Flooded gold mine: 13 dead, 13 missing",
     "Illegal mine floods ~100 m underground after heavy rain; rescue "
     "teams search for the missing."),
    ("NETANYAHU", "[R]", "Judge urges bribery charge dropped",
     "Judge recommends prosecutors drop Case 4000, the only bribery "
     "count in Netanyahu's trial."),
    ("N. KOREA", "[R]", "Kim tours nuclear plant",
     "Kim Jong Un visits a nuclear-materials factory and urges wider "
     "use of tactical nuclear weapons."),
    ("SPACEX", "[C]", "FCC clears 1M space data satellites",
     "FCC authorises SpaceX to launch up to 1M orbital compute modules. "
     "Approved 25 Nov."),
    ("UNITED KINGDOM", "[C]", "Net migration falls to 77,000",
     "Lowest since 1997 outside the pandemic, in the year to June "
     "2026, ONS figures show."),
    ("RUSSIA", "[C]", "Record post-Soviet military budget",
     "Moscow approves its biggest military budget since the Soviet "
     "era as the war grinds on."),
    ("BANGKOK", "[C]", "Oil depot blast hurts 7",
     "Explosion and fire at a Bangkok oil depot; evacuation warnings "
     "issued, blaze out in ~30 minutes."),
    ("GERMANY", "[C]", "2 held over synagogue plot",
     "Two Iraqi suspects arrested in Cologne and Heidelberg over an "
     "alleged synagogue attack plot."),
]

ALSO = [
    ("[C]", "Eisenkot seals first Israeli coalition deal"),
    ("[C]", "Merz warns Russia's ambitions go beyond Ukraine"),
    ("[C]", "UK on alert over drone threat to airbases"),
    ("[C]", "Norse Atlantic halts all flights, warns of bankruptcy"),
    ("[C]", "Poundland enters administration; 11,000 jobs at risk"),
    ("[C]", "Malaysia sues Google for $146m over harmful content"),
    ("[C]", "Kenya court halts US-backed Ebola facility"),
    ("[C]", "Belarus offers to fly Zelensky to Moscow; he refuses"),
    ("[C]", 'Kushner calls Putin a "grandmaster of politics"'),
    ("[C]", "Estonia decides to close its border"),
    ("[C]", "Copernicus: longest stretch ever above 2C warming"),
    ("[R]", "Nvidia halts AI server shipments to 4 countries"),
    ("[C]", "US Bitcoin funds hit record $4.94bn"),
    ("[C]", "ECB picks de Cos as next president, succeeding Lagarde"),
    ("[C]", "Bears beat Lions 39-35 on a last-second TD"),
    ("[C]", "Eagles stun Cowboys 39-38 with a 59-yard field goal"),
    ("[C]", "Bills edge Chiefs 13-10 on a 57-yard kick"),
    ("[CL]", "Duran Duran's Andy Taylor dies, 65 - announced 25 Nov"),
    ("[C]", "Two Italians killed in Iranian drone attack in Kuwait"),
    ("[C]", "Iraq closes two Kurdistan crossings with Syria, Iran"),
    ("[C]", "Guinea-Bissau delays elections to November 2028"),
    ("[C]", "DR Congo Ebola toll passes 12,021 cases, 5,904 deaths"),
    ("[R]", "Myanmar says it will defy ICJ genocide orders"),
    ("[C]", "US urges its citizens to leave Iran"),
    ("[C]", "Dangote refinery shares to list on 1 December"),
    ("[C]", "India marks its 77th Constitution Day"),
    ("[CL]", "S. Africa court blocks Ramaphosa impeachment report - 25 Nov"),
    ("[C]", "Thai court throws out EC petition on Senate vote"),
    ("[C]", "M5.5 quake strikes south of Taliwang, Indonesia"),
    ("[CL]", "Musk pledges two SpaceX shares for every US child"),
    ("[C]", "NY court upholds Mayor Mamdani's rent freeze"),
    ("[C]", "Bangladesh wage hike sparks fresh garment protests"),
    ("[C]", "China factory profits grow at fastest pace in 5 months"),
    ("[C]", "Canary Islands migrant arrivals break daily record"),
    ("[C]", "Trump says he asked Putin to pull back in Europe"),
    ("[C]", "Thanksgiving storm cuts power, disrupts East Coast flights"),
    ("[R]", "US chip curbs threaten China's AI model work"),
]

TIMELINE = [
    ("OVERNIGHT", "Russian missiles and 113 drones hit Kyiv; mall struck, 7 hurt."),
    ("10:00 ET", "High-wind warning begins in New York City; gusts to 60 mph."),
    ("MIDDAY", "Eurozone leaders pick de Cos to lead the ECB from February."),
    ("AFTERNOON", "European stocks rebound; STOXX +1.6% as tariff fears ease."),
    ("EVENING", "NFL Thanksgiving thrillers: Bears, Eagles and Bills all win late."),
    ("NIGHT", "Two Italians killed in an Iranian drone attack in Kuwait."),
]

DATE_L1 = ("DATE CHECK - LEFT OUT (not 26 Nov): COP31 fails, no deal - 22 Nov "
           "\u00b7 Shenzhou-24 - 25 Nov \u00b7 Cairo tanker, 31 killed - 25 Nov "
           "\u00b7 Cartagena hostages freed - 25 Nov")
DATE_L2 = ("Australia-Solomon pact - 25 Nov \u00b7 UK energy +26% - 25 Nov "
           "\u00b7 Huawei convicted - 24 Nov. None of these is today's news.")

# map: coarse continent polygons in (lon, lat); verified point-in-polygon
NA = [(-168, 66), (-150, 70), (-130, 71), (-110, 72), (-95, 80), (-85, 76),
      (-80, 73), (-70, 62), (-60, 60), (-55, 52), (-60, 46), (-65, 44),
      (-70, 42), (-76, 37), (-80, 32), (-81, 26), (-84, 30), (-90, 21),
      (-94, 17), (-97, 16), (-92, 15), (-83, 9), (-79, 9), (-86, 13),
      (-92, 15), (-97, 16), (-105, 20), (-110, 23), (-114, 29), (-120, 34),
      (-124, 42), (-124, 48), (-130, 55), (-145, 60), (-155, 58),
      (-160, 55), (-165, 60)]
SA = [(-79, 9), (-77, 4), (-80, -3), (-81, -6), (-77, -12), (-70, -18),
      (-70, -23), (-65, -30), (-62, -38), (-65, -45), (-68, -50),
      (-66, -55), (-70, -54), (-73, -50), (-73, -44), (-72, -37),
      (-71, -30), (-70, -20), (-60, -10), (-50, -5), (-44, -3),
      (-40, -5), (-35, -8), (-40, -15), (-40, -22), (-48, -28),
      (-52, -32), (-58, -34), (-62, -38), (-65, -40), (-68, -45),
      (-70, -50), (-68, -54), (-65, -55), (-60, -52), (-55, -45),
      (-50, -35), (-45, -25), (-40, -20), (-35, -10), (-34, -7),
      (-40, -3), (-45, -2), (-50, -1), (-55, 2), (-60, 5), (-65, 8),
      (-70, 10), (-75, 11)]
AF = [(-6, 35), (-10, 31), (-15, 27), (-17, 21), (-17, 15), (-15, 11),
      (-12, 8), (-8, 5), (-4, 5), (0, 6), (6, 4), (9, 4), (9, 0),
      (12, -2), (12, -6), (13, -10), (12, -15), (13, -18), (12, -25),
      (14, -30), (17, -33), (20, -35), (26, -34), (30, -30), (33, -26),
      (35, -22), (36, -18), (40, -15), (40, -10), (42, -5), (46, -1),
      (51, 2), (51, 11), (48, 11), (44, 13), (40, 15), (38, 18),
      (37, 22), (35, 28), (32, 31), (30, 32), (25, 32), (20, 32),
      (15, 32), (11, 34), (10, 37), (5, 37), (0, 36)]
EU = [(-10, 36), (-9, 38), (-9, 43), (-2, 44), (-1, 46), (-4, 48),
      (-2, 49), (0, 50), (2, 51), (5, 53), (8, 55), (8, 57), (10, 58),
      (12, 56), (18, 56), (21, 55), (24, 58), (21, 60), (25, 60),
      (30, 60), (30, 65), (35, 66), (40, 68), (45, 68), (50, 69),
      (55, 68), (60, 69), (65, 70), (70, 72), (75, 73), (80, 73),
      (90, 75), (100, 76), (110, 74), (120, 73), (130, 72), (140, 72),
      (150, 70), (160, 70), (170, 67), (178, 65), (178, 62), (170, 60),
      (162, 56), (158, 52), (150, 59), (142, 55), (140, 50), (135, 45),
      (130, 42), (127, 40), (122, 38), (120, 35), (122, 31), (120, 28),
      (115, 23), (110, 20), (108, 18), (105, 10), (103, 8), (100, 7),
      (98, 10), (95, 15), (92, 21), (90, 22), (88, 22), (86, 20),
      (84, 18), (80, 15), (77, 8), (75, 10), (72, 20), (70, 23),
      (66, 25), (62, 25), (58, 26), (56, 25), (54, 25), (52, 26),
      (50, 29), (48, 30), (48, 24), (44, 20), (42, 18), (40, 15),
      (38, 18), (35, 28), (34, 29), (34, 31), (36, 36), (30, 36),
      (27, 37), (23, 36), (22, 38), (19, 40), (15, 38), (12, 42),
      (8, 44), (3, 43), (0, 40), (-2, 37), (-6, 36), (-9, 37)]
UK = [(-5, 50), (-3, 53), (-5, 56), (-3, 58), (-1, 57), (0, 53),
      (1, 51), (-2, 51)]
IDN = [(95, 5), (98, 8), (100, 7), (103, 2), (104, -3), (105, -7),
       (108, -7.8), (112, -7.5), (116, -8.5), (120, -10), (120, -8),
       (115, -5), (110, -3), (108, 0), (105, 3), (102, 5), (98, 6)]
AU = [(113, -22), (114, -30), (115, -34), (118, -35), (124, -33),
      (129, -32), (132, -32), (135, -35), (138, -35), (140, -38),
      (145, -38), (150, -37), (153, -32), (153, -27), (150, -22),
      (146, -19), (142, -15), (142, -11), (137, -12), (135, -15),
      (132, -12), (130, -13), (126, -14), (122, -17), (118, -20)]
POLYS = [NA, SA, AF, EU, UK, IDN, AU]
# (name, lon, lat, label dx, label dy) - label offset in px from dot
DOTS = [
    ("NEW YORK", -74, 40.7, 8, -14),
    ("HORMUZ", 56, 26.5, 8, 8),
    ("LONDON", -0.1, 51.5, -52, -14),
    ("KYIV", 30.5, 50.4, 8, -14),
    ("GAZA", 34.5, 31.5, -46, 10),
    ("BEIJING", 116, 39.9, -62, -14),
    ("BOGOR", 106.8, -6.6, 8, 6),
    ("BANGKOK", 100.5, 13.7, 8, -14),
    ("BERLIN", 13.4, 52.5, -52, 8),
]

# ---------------- helpers ----------------
BOXES = []  # (x0, y0, x1, y1, what) every text bbox drawn


def wrap(font, text, width):
    """Greedy wrap; asserts no word is lost."""
    words = text.split()
    lines, cur = [], ""
    for wd in words:
        trial = (cur + " " + wd).strip()
        if font.getlength(trial) <= width or not cur:
            cur = trial
        else:
            lines.append(cur)
            cur = wd
    if cur:
        lines.append(cur)
    assert " ".join(lines).split() == words, "wrap lost words: %r" % text
    return lines


def text(d, xy, s, font, fill, box):
    """Draw text, assert its bbox stays inside box (x0,y0,x1,y1)."""
    d.text(xy, s, font=font, fill=fill)
    b = d.textbbox(xy, s, font=font)
    BOXES.append((b[0], b[1], b[2], b[3], s[:24]))
    assert b[0] >= box[0] and b[1] >= box[1] and b[2] <= box[2] and b[3] <= box[3], \
        "text %r bbox %s outside box %s" % (s[:30], b, box)
    return b


def para(d, x, y, max_w, lines, font, fill, box, lh=None):
    """Draw wrapped lines starting at (x, y); return y after last line."""
    if lh is None:
        lh = font.size + 3
    for ln in lines:
        text(d, (x, y), ln, font, fill, box)
        y += lh
    return y


def pip(lon, lat, poly):
    inside = False
    n = len(poly)
    for i in range(n):
        x1, y1 = poly[i]
        x2, y2 = poly[(i + 1) % n]
        if (y1 > lat) != (y2 > lat):
            xin = (x2 - x1) * (lat - y1) / (y2 - y1) + x1
            if lon < xin:
                inside = not inside
    return inside


# ---------------- render ----------------
def draw_masthead(d):
    d.rectangle([0, 0, W, 76], fill=NAVY)
    d.rectangle([0, 76, W, 80], fill=GOLD)
    box = (0, 0, W, 76)
    text(d, (14, 8), "THE WORLD IN ONE DAY", F(34, True), (255, 255, 255), box)
    text(d, (14, 48), "THURSDAY 26 NOVEMBER 2026  \u00b7  50 STORIES  \u00b7  10 REGIONS",
         F(15, True), (255, 214, 90), box)
    text(d, (W - 14 - F(13, True).getlength("ALL EVENTS 26 NOV UNLESS MARKED"),
             52), "ALL EVENTS 26 NOV UNLESS MARKED", F(13, True),
         (200, 220, 240), box)


def draw_art(d, kind, x, y, w, h, num):
    """Mini scene per hero; headline zone stays above this band."""
    d.rectangle([x, y, x + w, y + h], fill=SEA, outline=LINE)
    if kind == "balloon":
        d.rectangle([x, y + h - 16, x + w, y + h], fill=(60, 60, 60))
        for i, bx in enumerate(range(x + 8, x + w - 20, 26)):
            d.rectangle([bx, y + h - 34, bx + 18, y + h - 16],
                        fill=(90, 90, 95) if i % 2 else (120, 120, 125))
        d.ellipse([x + w // 2 - 52, y + 2, x + w // 2 + 52, y + 30],
                  fill=RED, outline=(120, 20, 16))
        d.ellipse([x + w // 2 - 30, y + 6, x + w // 2 + 30, y + 26],
                  fill=(255, 255, 255))
        d.rectangle([x + w // 2 - 6, y + 30, x + w // 2 + 6, y + 38],
                    fill=(90, 60, 30))
    elif kind == "tanker":
        for wy in range(y + h - 14, y + h - 2, 4):
            d.line([x + 4, wy, x + w - 4, wy], fill=(90, 140, 180), width=2)
        d.rectangle([x + 30, y + 12, x + w - 30, y + h - 16],
                    fill=(40, 40, 44))
        d.rectangle([x + w - 58, y + 2, x + w - 38, y + 14], fill=(40, 40, 44))
        d.polygon([(x + w - 52, y + 2), (x + w - 44, y + 2),
                   (x + w - 36, y + 2)], fill=(255, 170, 0))
        d.ellipse([x + 44, y - 2, x + 62, y + 14], fill=(255, 170, 0))
        d.ellipse([x + 50, y + 2, x + 58, y + 12], fill=(255, 220, 80))
    else:  # chart
        d.rectangle([x, y, x + w, y + h], fill=(235, 240, 235))
        bars = [10, 14, 12, 18, 16, 24, 30]
        bw = (w - 40) // len(bars)
        for i, bh in enumerate(bars):
            bx = x + 20 + i * bw
            d.rectangle([bx, y + h - 6 - bh, bx + bw - 4, y + h - 6],
                        fill=TEAL if i < len(bars) - 1 else GOLD)
        d.line([x + 16, y + h - 6 - 32, x + w - 16, y + h - 6 - 4],
               fill=RED, width=3)
    fnum = F(20, True)
    nw = fnum.getlength(num)
    d.rectangle([x + w - nw - 16, y + 2, x + w - 4, y + 26], fill=NAVY)
    text(d, (x + w - nw - 10, y + 4), num, fnum, (255, 255, 255),
         (x, y, x + w, y + h))


def draw_heroes(d):
    ys, ye, hw = 86, 288, 330
    xs = [8, 346, 684]
    for xi, hero in zip(xs, HEROES):
        box = (xi, ys, xi + hw, ye)
        d.rectangle([xi, ys, xi + hw, ye], fill=CARD, outline=LINE)
        y = ys + 8
        y = para(d, xi + 10, y, hw - 20,
                 wrap(F(11, True), hero["kick"], hw - 20),
                 F(11, True), RED, box, lh=14) + 2
        head_lines = wrap(F(19, True), hero["head"], hw - 20)
        assert len(head_lines) <= 3, "hero headline too long: %r" % hero["head"]
        y = para(d, xi + 10, y, hw - 20, head_lines, F(19, True), INK,
                 box, lh=23) + 4
        art_y = y
        draw_art(d, hero["art"], xi + 10, art_y, hw - 20, 40, hero["num"])
        assert art_y + 40 <= ys + 150, "hero art too low"
        y = art_y + 40 + 6
        deck_lines = wrap(F(10), hero["deck"], hw - 20)
        assert len(deck_lines) <= 3, "hero deck too long"
        y = para(d, xi + 10, y, hw - 20, deck_lines, F(10), INK, box,
                 lh=13) + 4
        why_lines = wrap(F(10, True), hero["why"], hw - 20)
        assert len(why_lines) <= 2, "hero WHY too long"
        d.rectangle([xi + 6, y, xi + hw - 6, y + len(why_lines) * 13 + 6],
                    fill=(255, 246, 220), outline=GOLD)
        para(d, xi + 12, y + 3, hw - 24, why_lines, F(10, True), (90, 60, 0),
             box, lh=13)
        assert y + len(why_lines) * 13 + 6 <= ye - 4, "hero overflows box"


def draw_datecheck(d):
    y0, y1 = 294, 330
    box = (8, y0, 1016, y1)
    d.rectangle([8, y0, 1016, y1], fill=(255, 232, 228), outline=RED)
    text(d, (16, y0 + 4), DATE_L1, F(10, True), (140, 20, 16), box)
    text(d, (16, y0 + 21), DATE_L2, F(10), (140, 20, 16), box)


def draw_cards(d):
    cw, chh = 193, 84
    xs = [8, 209, 410, 611, 812]
    ys = [336, 428]
    for idx, (region, tag, head, deck) in enumerate(CARDS):
        xi = xs[idx % 5]
        yi = ys[idx // 5]
        box = (xi, yi, xi + cw, yi + chh)
        d.rectangle([xi, yi, xi + cw, yi + chh], fill=CARD, outline=LINE)
        d.rectangle([xi, yi, xi + cw, yi + 3], fill=NAVY2)
        ftag = F(11, True)
        tw = ftag.getlength(tag)
        text(d, (xi + 7, yi + 7), region, F(10, True), TEAL, box)
        text(d, (xi + cw - 7 - tw, yi + 7), tag, ftag, RED, box)
        hl = wrap(F(12, True), head, cw - 14)
        assert len(hl) <= 2, "card headline too long: %r" % head
        y = para(d, xi + 7, yi + 20, cw - 14, hl, F(12, True), INK, box,
                 lh=14)
        dl = wrap(F(9), deck, cw - 14)
        assert len(dl) <= 3, "card deck too long: %r" % deck
        y = para(d, xi + 7, y + 1, cw - 14, dl, F(9), (50, 50, 50), box,
                 lh=11)
        assert y <= yi + chh - 2, "card overflows"


def draw_map(d, img):
    mx, my, mw, mh = 8, 518, 490, 128
    box = (mx, my, mx + mw, my + mh)
    d.rectangle([mx, my, mx + mw, my + mh], fill=CARD, outline=LINE)
    text(d, (mx + 8, my + 5), "WHERE IT HAPPENED", F(11, True), NAVY, box)
    px, py, pw, ph = mx, my + 20, mw, mh - 20
    mmap = Image.new("RGB", (pw, ph), SEA)
    md = ImageDraw.Draw(mmap)
    lon0, lon1, lat0, lat1 = -125, 135, -45, 75

    def proj(lon, lat):
        return ((lon - lon0) / (lon1 - lon0) * pw,
                (lat1 - lat) / (lat1 - lat0) * ph)

    for poly in POLYS:
        md.polygon([proj(lo, la) for lo, la in poly], fill=LAND,
                   outline=LANDB)
    # header drawn AFTER polygons (map header is on the main canvas, above)
    pts = []
    for name, lon, lat, ldx, ldy in DOTS:
        assert any(pip(lon, lat, p) for p in POLYS), \
            "dot %s not on land" % name
        x, y = proj(lon, lat)
        pts.append((name, x, y, ldx, ldy))
    for i in range(len(pts)):
        for j in range(i + 1, len(pts)):
            dx = pts[i][1] - pts[j][1]
            dy = pts[i][2] - pts[j][2]
            assert (dx * dx + dy * dy) ** 0.5 >= 18, \
                "dots %s/%s too close" % (pts[i][0], pts[j][0])
    flab = F(9, True)
    lab_boxes = []
    leaders = []
    for name, x, y, ldx, ldy in pts:
        md.ellipse([x - 4, y - 4, x + 4, y + 4], fill=RED,
                   outline=(255, 255, 255))
        lx, ly = x + ldx, y + ldy
        wlab = flab.getlength(name)
        assert 0 <= lx and lx + wlab <= pw and 0 <= ly and ly + 11 <= ph, \
            "label %s outside map" % name
        ex = lx + (wlab if ldx < 0 else 0)
        leaders.append(((x, y), (ex, ly + 5), name))
        md.line([x, y, ex, ly + 5], fill=(60, 60, 60), width=1)
        md.text((lx, ly), name, font=flab, fill=INK)
        lb = (lx, ly, lx + wlab, ly + 11)
        for ob in lab_boxes:
            assert not (lb[0] < ob[2] and lb[2] > ob[0] and
                        lb[1] < ob[3] and lb[3] > ob[1]), \
                "map labels overlap: %s" % name
        lab_boxes.append(lb)
    # leader lines must not touch any label but their own
    def seg_hits_rect(p1, p2, r):
        # sample the segment; exact enough for short leaders
        for t in [i / 40.0 for i in range(41)]:
            sx = p1[0] + (p2[0] - p1[0]) * t
            sy = p1[1] + (p2[1] - p1[1]) * t
            if r[0] <= sx <= r[2] and r[1] <= sy <= r[3]:
                return True
        return False
    for (p1, p2, nm), lb in zip(leaders, lab_boxes):
        for ob, (onm, _, _, _, _) in zip(lab_boxes, pts):
            if onm == nm:
                continue
            assert not seg_hits_rect(p1, p2, ob), \
                "leader of %s touches label %s" % (nm, onm)
    img.paste(mmap, (px, py))
    return box


def draw_timeline(d):
    tx, ty, tw, th = 506, 518, 510, 128
    box = (tx, ty, tx + tw, ty + th)
    d.rectangle([tx, ty, tx + tw, ty + th], fill=CARD, outline=LINE)
    text(d, (tx + 8, ty + 5), "THE DAY IN ORDER", F(11, True), NAVY, box)
    y = ty + 20
    for t, s in TIMELINE:
        text(d, (tx + 8, y), t, F(11, True), RED, box)
        lines = wrap(F(10), s, tw - 100)
        assert len(lines) <= 2, "timeline item too long: %r" % s
        yy = y
        for ln in lines:
            text(d, (tx + 92, yy), ln, F(10), INK, box)
            yy += 12
        y += 17
        assert y <= ty + th - 2, "timeline overflows"
    return box


def draw_also(d):
    ay = 652
    box = (8, ay, 1016, 956)
    text(d, (8, ay), "ALSO ON 26 NOV", F(12, True), NAVY, box)
    d.line([8, ay + 18, 1016, ay + 18], fill=NAVY, width=2)
    cols = [ALSO[i::3] for i in range(3)]
    # distribute 37 items as 13/12/12 preserving order in columns
    cols = [ALSO[0:13], ALSO[13:25], ALSO[25:37]]
    xs = [8, 346, 684]
    fnt = F(9)
    for xi, items in zip(xs, cols):
        y = ay + 24
        for tag, s in items:
            full = "\u2022 " + tag + " " + s
            lines = wrap(fnt, full, 330)
            assert len(lines) <= 2, "ALSO item too long: %r" % s
            for ln in lines:
                text(d, (xi, y), ln, fnt, INK, box)
                y += 12
            y += 2
        assert y <= 956, "ALSO column overflows"


def draw_footer(d):
    y0 = 962
    box = (8, y0, 1016, 1020)
    d.line([8, y0, 1016, y0], fill=NAVY, width=2)
    text(d, (8, y0 + 6),
         "SOURCES: REUTERS \u00b7 AP \u00b7 BBC \u00b7 CNN \u00b7 XINHUA \u00b7 NPR \u00b7 "
         "UKMTO \u00b7 ONS \u00b7 FCC \u00b7 KCNA \u00b7 FIELD LEVEL MEDIA",
         F(9), GREY, box)
    text(d, (8, y0 + 20),
         "10 REGIONS: NORTH AMERICA \u00b7 EUROPE \u00b7 MIDDLE EAST \u00b7 EAST ASIA "
         "\u00b7 SOUTHEAST ASIA \u00b7 SOUTH ASIA \u00b7 AFRICA \u00b7 RUSSIA "
         "\u00b7 UKRAINE \u00b7 PACIFIC  |  50 STORIES  |  [C] CONFIRMED  "
         "[R] REPORTED  [CL] CLAIM",
         F(9), GREY, box)
    text(d, (8, y0 + 34),
         "NEWS-IMAGE-20261126 \u00b7 NEWS-26-B111-NUMBERS",
         F(9, True), GREY, box)


def content_asserts():
    all_text = " ".join(
        [h["kick"] + " " + h["head"] + " " + h["deck"] + " " + h["why"]
         for h in HEROES] +
        [" ".join(c) for c in CARDS] +
        [t + " " + s for t, s in ALSO] +
        [t + " " + s for t, s in TIMELINE] + [DATE_L1, DATE_L2])
    for bad in ["186", "161", "720", "Bangchak",
                "third senior Hamas official", "Kyiv's Rih"]:
        assert bad not in all_text, "banned token present: %s" % bad
    assert all_text.count("Ras Tanura") <= 1, "Ras Tanura more than once"
    assert all_text.count("Philadelphia") <= 1, "Philadelphia more than once"
    assert 'grandmaster of politics' in all_text, "Kushner quote missing"
    assert len(ALSO) == 37, "ALSO must be 37 items"
    assert len(CARDS) == 10 and len(HEROES) == 3, "3+10+37 must be 50"
    assert len(TIMELINE) == 6
    # every ALSO item dated 25 Nov must be [CL] and say "25 Nov"
    for tag, s in ALSO:
        if "25 Nov" in s:
            assert tag == "[CL]", "25 Nov ALSO item not [CL]: %r" % s
    # no story twice in ALSO (first 6 words as key)
    keys = [" ".join(s.split()[:6]).lower() for _, s in ALSO]
    assert len(set(keys)) == len(keys), "duplicate ALSO story"
    for region, tag, _, _ in CARDS:
        assert tag in ("[C]", "[R]", "[CL]"), "card missing literal tag"
    for tag, _ in ALSO:
        assert tag in ("[C]", "[R]", "[CL]"), "ALSO missing literal tag"
    for h in HEROES:
        assert "[C]" in h["kick"] or "[CL]" in h["kick"], "hero missing tag"


def main():
    content_asserts()
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    draw_masthead(d)
    draw_heroes(d)
    draw_datecheck(d)
    draw_cards(d)
    draw_map(d, img)
    draw_timeline(d)
    draw_also(d)
    draw_footer(d)
    assert img.size == (1024, 1024)
    img.save(OUT, optimize=True)
    print("wrote", OUT)


if __name__ == "__main__":
    main()
