#!/usr/bin/env python3
"""Render the 'EARTH ON THURSDAY' front page for news-image-20261126.

Draws a 2048x2048 newspaper front page with PIL and downscales it to
1024x1024 for a crisp result. Every story below was verified as first
reported on Thursday 26 November 2026 (Reuters, BBC, AP, AAP, RNZ).
"""
from PIL import Image, ImageDraw, ImageFont

S = 2  # supersample factor
W = H = 1024 * S

PAPER = (247, 242, 231)
INK = (20, 22, 26)
MUTE = (96, 92, 84)
RED = (179, 35, 27)
RULE = (20, 22, 26)
PANEL = (238, 231, 214)
PANEL2 = (232, 222, 196)

SERIF_B = "/usr/share/fonts/truetype/liberation/LiberationSerif-Bold.ttf"
SERIF = "/usr/share/fonts/truetype/liberation/LiberationSerif-Regular.ttf"
SERIF_I = "/usr/share/fonts/truetype/liberation/LiberationSerif-Italic.ttf"
SANS_B = "/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf"
SANS = "/usr/share/fonts/truetype/liberation/LiberationSans-Regular.ttf"


def F(path, size):
    return ImageFont.truetype(path, size * S)


img = Image.new("RGB", (W, H), PAPER)
d = ImageDraw.Draw(img)


def text(x, y, s, font, fill=INK, anchor="la"):
    d.text((x * S, y * S), s, font=font, fill=fill, anchor=anchor)


def line(x0, y0, x1, y1, fill=RULE, wdt=1):
    d.line([x0 * S, y0 * S, x1 * S, y1 * S], fill=fill, width=int(wdt * S))


def rect(x0, y0, x1, y1, fill=None, outline=None, wdt=1):
    d.rectangle([x0 * S, y0 * S, x1 * S, y1 * S], fill=fill, outline=outline,
                width=int(wdt * S))


def wrap(s, font, maxw):
    words, lines, cur = s.split(), [], ""
    for w_ in words:
        t = (cur + " " + w_).strip()
        if d.textlength(t, font=font) <= maxw * S:
            cur = t
        else:
            lines.append(cur)
            cur = w_
    if cur:
        lines.append(cur)
    return lines


def block(x, y, s, font, maxw, leading, fill=INK, max_lines=None):
    ls = wrap(s, font, maxw)
    if max_lines:
        ls = ls[:max_lines]
    for i, l in enumerate(ls):
        text(x, y + i * leading, l, font, fill)
    return y + len(ls) * leading


M = 44  # page margin

# ---------------------------------------------------------------- masthead
text(512, 18, "EARTH ON THURSDAY", F(SERIF_B, 66), anchor="ma")
line(M, 100, 1024 - M, 100, wdt=3)
line(M, 106, 1024 - M, 106, wdt=1)
text(512, 113,
     "Thursday 26 November 2026  ·  Vol. I, No. 26  ·  32 stories · 7 regions · one page",
     F(SANS_B, 14.5), anchor="ma")
text(512, 135,
     "Compiled from Thursday's reporting by Reuters, BBC, AP, AAP and RNZ — every story dated 26 Nov 2026",
     F(SERIF_I, 13.5), MUTE, anchor="ma")
line(M, 158, 1024 - M, 158, wdt=1)

# ---------------------------------------------------------------- hero
HY = 170
rect(M, HY, 1024 - M, HY + 148, fill=PANEL)
rect(M, HY, M + 10, HY + 148, fill=RED)
text(M + 28, HY + 10, "THE DAY'S LEAD · TRADE", F(SANS_B, 12.5), RED)
block(M + 28, HY + 30,
      "Trump's new tariffs hit 14 trading partners; China faces 20 points more",
      F(SERIF_B, 30), 640, 35)
block(M + 28, HY + 104,
      "Imposed Wednesday after an eight-month probe, the round lifts second-term "
      "China levies toward 40% if the truce lapses on 10 January. Japan faces up "
      "to 15%; India is proposed at 25%, cuttable to 17% in a deal. — Reuters",
      F(SERIF, 14), 640, 18.5, max_lines=2)
cx = 724
for i, (big, small) in enumerate([("14", "economies hit"),
                                  ("+20 pts", "on China"),
                                  ("$550bn", "Japan's US pledge")]):
    yy = HY + 12 + i * 44
    rect(cx, yy, 1024 - M - 14, yy + 38, fill=PANEL2)
    text(cx + 10, yy + 4, big, F(SERIF_B, 20), RED)
    text(cx + 10, yy + 25, small, F(SANS, 10.5), MUTE)
line(M, HY + 158, 1024 - M, HY + 158, wdt=1)

# ------------------------------------------------------- secondary heroes
SY = HY + 170
colw = (1024 - 2 * M - 20) // 2
for i, (kick, head, dek) in enumerate([
    ("AFRICA · HEALTH EMERGENCY",
     "Congo's Ebola cases pass 12,000 — second-largest outbreak on record",
     "12,021 confirmed cases and 5,904 deaths as the Bundibugyo outbreak, declared "
     "in Ituri in mid-May, spread to 8 of 26 provinces. — Reuters"),
    ("ASIA · DISASTER",
     "Thirteen dead, 13 still trapped in flooded illegal gold mine in Java",
     "Rescuers in Bogor resumed the search for 13 miners trapped 100 m down after "
     "rain flooded the shaft on Monday; 26 had gone below. — Reuters"),
]):
    x = M + i * (colw + 20)
    rect(x, SY, x + colw, SY + 104, fill=None, outline=RULE, wdt=1)
    text(x + 13, SY + 8, kick, F(SANS_B, 11.5), RED)
    block(x + 13, SY + 26, head, F(SERIF_B, 18.5), colw - 26, 22, max_lines=2)
    block(x + 13, SY + 72, dek, F(SERIF, 12.5), colw - 26, 16, max_lines=2)
line(M, SY + 116, 1024 - M, SY + 116, wdt=1)

# ------------------------------------------------------------- dot map
MAP = [
    "                                                                                                ",
    "          oooooo          o                              oooooo                                     ",
    "       oooooooooooo    ooooo         oooooooooo       ooooooooooooooo    ooo                          ",
    "     ooooooooooooooo oooooooo      ooooooooooooooooo oooooooooooooooooooooooo                       ",
    "      ooooooooooooo  ooooooo        oooooooooooooooooooooooooooooooooooooooo  ooooo                   ",
    "       oooooooooo     ooooo          oooooooooooooooooooooooooooooooooooo      oooooo                 ",
    "         oooooo        ooo            ooooooooooooooooooooooooooooooooo          oooo    o           ",
    "          oooo          o              ooooooooooooooooooooooooooooo              oo    ooooooo       ",
    "           oo                            ooooooooooooooooooooooo                        ooooo       ",
    "            o                             ooooooooooooooooooo                            ooo        ",
    "                                             ooooooooooooo                              o         ",
    "                                              ooooooooo                                                                 ",
    "                                               oooooo                                                                  ",
    "                                                oooo                                                                   ",
]
MY = SY + 128
text(M, MY, "THE DAY AROUND THE WORLD", F(SANS_B, 11.5), MUTE)
mw = 1024 - 2 * M
cell = mw / 96.0
for r, row in enumerate(MAP):
    for c, ch in enumerate(row[:96]):
        if ch == "o":
            x = M + c * cell + cell / 2
            y = MY + 18 + r * 4.6
            d.ellipse([(x - 2.1) * S, (y - 2.1) * S, (x + 2.1) * S, (y + 2.1) * S],
                      fill=(150, 142, 124))
for (mx, my) in [(120, 16), (205, 34), (468, 14), (520, 26), (596, 22),
                 (668, 30), (772, 40), (872, 52), (478, 44), (560, 46)]:
    x, y = M + mx * mw / 1024.0, MY + 18 + my * 0.62
    d.ellipse([(x - 3.6) * S, (y - 3.6) * S, (x + 3.6) * S, (y + 3.6) * S], fill=RED)
line(M, MY + 88, 1024 - M, MY + 88, wdt=1)

# ---------------------------------------------------------- region grid
REGIONS_C1 = [
    ("EUROPE", RED, [
        ("EU leaders wrestle with €1.58tn budget and €45bn Ukraine loan",
         "Brussels clash over 2028–34 spending. — Reuters"),
        ("Russia hits two grain ships near Odesa, Kyiv says",
         "Foreign carriers with 100,000+ tonnes of grain struck. — Reuters"),
        ("Germany arrests two Iraqis over Cologne synagogue plot",
         "Suspects scouted the synagogue; 17 raids carried out. — Reuters"),
        ("UK net migration falls to 77,000, lowest since 1997",
         "ONS year-to-June figure, down from 204,000. — Reuters"),
        ("Tanker sinks off Ibiza; one crew member dies",
         "Med Emre went down with up to 7,000 t of diesel. — Reuters"),
        ("Spain's snap election: PP ahead, may need Vox",
         "Sunday's vote is a harbinger for Europe's 2027 polls. — Reuters"),
    ]),
    ("AFRICA", (122, 44, 96), [
        ("Cheaper HIV prevention jab reaches Africa",
         "Hetero ships lenacapavir for Zambia, Uganda, Zimbabwe. — Reuters"),
        ("Rwanda hikes rates 75 points as inflation hits 19.5%",
         "Benchmark 9.5% vs a 5% medium-term target. — Reuters"),
        ("Kenya court: Ebola quarantine site broke constitution",
         "Works on the US-backed facility halted. — Reuters"),
    ]),
]
REGIONS_C2 = [
    ("ASIA-PACIFIC", (24, 92, 110), [
        ("Myanmar rejects ICJ genocide orders",
         "Min Aung Hlaing: will not fully comply. — Reuters"),
        ("Pakistan, Saudi Arabia, Turkey to meet in Islamabad",
         "Foreign ministers meet Fri–Sat, Mecca pact. — Reuters"),
        ("ASEAN+3 launch cross-border digital payments talks",
         "Kyoto deputies agree a payments working group. — Reuters"),
        ("Tear gas at Bangladesh garment-worker protests",
         "Gazipur unrest after a 36% wage rise was approved. — Reuters"),
        ("Bangchak shuts Bangkok refinery after fire",
         "All units closed at the 120,000 bpd plant; 7 hurt. — Reuters"),
        ("China tells Japan: stop stirring up the South China Sea",
         "Beijing objects to radars and drones for Manila. — Reuters"),
        ("Nvidia halts server shipments to four SE Asian states",
         "Malaysia, Singapore, Thailand, Indonesia — FT. — via Reuters"),
    ]),
    ("OCEANIA · GLOBAL", (70, 70, 130), [
        ("Australia to pass LNG home-reserve law",
         "Up to 20% reserved for home use from 2028. — Reuters"),
        ("NZ recount of 2.8m votes could take weeks",
         "Pollster warns ahead of Friday's official result. — RNZ"),
    ]),
]
REGIONS_C3 = [
    ("MIDDLE EAST", (146, 84, 20), [
        ("Israeli strikes kill nine in Gaza",
         "Third night of attacks despite the ceasefire. — Reuters"),
        ("Two tankers hit mines near Khasab — IRGC",
         "Supertanker with 2m barrels ablaze off Hormuz. — Reuters"),
        ("OPEC+ may roll over output targets Sunday",
         "No change expected as the Iran war disrupts exports. — Reuters"),
        ("Eisenkot resumes coalition talks in Israel",
         "48 seats to Netanyahu's 53; deadline 6 December. — Reuters"),
        ("Turkey probes ex-watchdog chief Kavcioglu",
         "Kavcioglu probed as 131 funds face liquidation. — Reuters"),
    ]),
    ("AMERICAS", (38, 102, 52), [
        ("US split over Nvidia-linked spy claims",
         "White House, FBI, CIA divided over an ex-executive. — Reuters"),
        ("King tides threaten California coast",
         "Water over 8 ft; 81.5m Americans travelling. — BBC"),
        ("FedEx jet overruns Miami runway",
         "Departures grounded ~90 minutes; no injuries. — BBC"),
        ("Colombia frees 76 supermarket hostages",
         "Cartagena standoff ends after 17 hours. — BBC"),
        ("FCC approves SpaceX million-satellite plan",
         "Starmind orbital data centres, deploying by 2033. — BBC"),
        ("Thanksgiving turkeys airdropped in Alaska",
         "Airdropped birds reach snowbound communities. — BBC"),
    ]),
]

GY = MY + 100
col_w = (1024 - 2 * M - 2 * 18) // 3
for ci, regs in enumerate([REGIONS_C1, REGIONS_C2, REGIONS_C3]):
    x = M + ci * (col_w + 18)
    y = GY
    for name, color, stories in regs:
        rect(x, y, x + col_w, y + 16, fill=color)
        text(x + 7, y + 2, name, F(SANS_B, 11), PAPER)
        y += 22
        for head, dek in stories:
            y = block(x, y, head, F(SERIF_B, 12.5), col_w, 14.5, max_lines=2)
            text(x, y, dek, F(SERIF, 10), MUTE)
            y += 15.5
            y += 3
        y += 3

# ---------------------------------------------------------------- footer
line(M, 972, 1024 - M, 972, wdt=2)
text(512, 980,
     "DATE CHECK — every story above was first reported on Thursday 26 November 2026; figures are as reported that day.",
     F(SANS_B, 11.5), anchor="ma")
text(512, 997,
     "EARTH ON THURSDAY is an independent one-page summary. No wires were harmed; several deadlines were.",
     F(SERIF_I, 11), MUTE, anchor="ma")

img = img.resize((1024, 1024), Image.LANCZOS)
img.save("entry.png", optimize=True)
print("saved entry.png")
