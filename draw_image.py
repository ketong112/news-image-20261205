"""Build the 5 December 2026 world-news image (1024x1024 PNG, deterministic).

Layout: newspaper front page. Masthead, lead story on the Gulf escalation,
a numbers band with the day's key figures, then 35 stories in 9 region
groups across three columns, and a sources footer. Pure PIL, no network,
no randomness, no timestamps: two runs produce byte-identical output.
"""

import os
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
PAPER = (246, 241, 227)      # warm newsprint
INK = (28, 28, 28)
MUTED = (96, 90, 78)
RULE = (180, 172, 152)
RED = (163, 22, 33)
WHITE = (255, 255, 255)

FONT_DIR = "/usr/share/fonts/truetype/dejavu"
SERIF_B = os.path.join(FONT_DIR, "DejaVuSerif-Bold.ttf")
SERIF = os.path.join(FONT_DIR, "DejaVuSerif.ttf")
SANS_B = os.path.join(FONT_DIR, "DejaVuSans-Bold.ttf")
SANS = os.path.join(FONT_DIR, "DejaVuSans.ttf")

# (region, colour, headline, deck)
STORIES = [
    ("MIDDLE EAST & GULF", (163, 22, 33),
     "Saudi strikes back at Houthis",
     "Riyadh escalates its response to Houthi attacks"),
    ("MIDDLE EAST & GULF", (163, 22, 33),
     "US F-16 down near Hormuz",
     "Jet crashes; pilot rescued by uncrewed drone boat"),
    ("MIDDLE EAST & GULF", (163, 22, 33),
     "Tanker hit off Fujairah",
     "Red Sea shipping faces renewed uncertainty"),
    ("MIDDLE EAST & GULF", (163, 22, 33),
     "Iran hit 15 escorted ships",
     "NYT: two weeks of Hormuz attacks on US convoys"),
    ("MIDDLE EAST & GULF", (163, 22, 33),
     "Hezbollah rallies in Beirut",
     "Protests over explosives-case referral continue"),
    ("UKRAINE & RUSSIA", (47, 102, 144),
     "12 killed in Kyiv strikes",
     "Missiles hit the capital and a Dnipro dam"),
    ("UKRAINE & RUSSIA", (47, 102, 144),
     "Kyiv presses for talks date",
     "EU and NATO urge Russia to set a date"),
    ("UKRAINE & RUSSIA", (47, 102, 144),
     "1.6m casualties in Ukraine war",
     "MI6: 600,000 Russian troops killed since 2022"),
    ("UNITED STATES", (14, 107, 107),
     "Waltz named press secretary",
     "Trump picks UN envoy; starts 1 January"),
    ("UNITED STATES", (14, 107, 107),
     "Fort Hood shooter executed",
     "Nidal Hasan dies by firing squad in Texas"),
    ("UNITED STATES", (14, 107, 107),
     "Bolton jailed for six months",
     "Ex-adviser sentenced over memoir secrets"),
    ("UNITED STATES", (14, 107, 107),
     "US jobs flat, jobless 4.0%",
     "Payrolls fall 6,000 in November, BLS says"),
    ("UNITED STATES", (14, 107, 107),
     "Judge blocks refugee detention",
     "Boston ruling strikes down Trump policy"),
    ("UNITED STATES", (14, 107, 107),
     "Chef killed in subway attack",
     "Chinese immigrant dies; boy, 12, charged"),
    ("UNITED STATES", (14, 107, 107),
     "Trump seeks $1.5tn defence",
     "President renews call for record budget"),
    ("CHINA & EAST ASIA", (194, 94, 30),
     "China samples an asteroid",
     "Tianwen-2 grabs rock from Kamo'oalewa"),
    ("CHINA & EAST ASIA", (194, 94, 30),
     "Tunnel fire kills 26",
     "Blaze traps drivers in Fujian expressway"),
    ("CHINA & EAST ASIA", (194, 94, 30),
     "Beijing graft net widens",
     "Third provincial chief probed in 20 days"),
    ("CHINA & EAST ASIA", (194, 94, 30),
     "Hackers hit CIA, FBI systems",
     "Suspected China breach used an AI tool"),
    ("EUROPE", (91, 74, 138),
     "Belgium budget talks loom",
     "PM seeks deal to avert government collapse"),
    ("EUROPE", (91, 74, 138),
     "AfD eyes first state premier",
     "Party milestone in Saxony-Anhalt"),
    ("EUROPE", (91, 74, 138),
     "France halves Russian visas",
     "Tourist visas cut through 2027"),
    ("EUROPE", (91, 74, 138),
     "MI6 warns of AI catastrophe",
     "Spy chief urges West-China cooperation"),
    ("AFRICA", (184, 134, 11),
     "23 migrants drown off Tunisia",
     "Boat sinks; four children among the dead"),
    ("AFRICA", (184, 134, 11),
     "$40 HIV drug reaches Zambia",
     "Twice-yearly shot is nearly 100% effective"),
    ("SOUTH ASIA", (142, 47, 107),
     "Gunmen hit Reko Diq mine",
     "8 killed in Pakistan; hostages include Australians"),
    ("TECHNOLOGY & MARKETS", (55, 71, 79),
     "Nvidia misses SEC deadline",
     "Huang grilled; 'I do not recall' on China chips"),
    ("TECHNOLOGY & MARKETS", (55, 71, 79),
     "Markets slide on AI fears",
     "Dow -0.8%, S&P -1.5%, Nasdaq -2.4%"),
    ("TECHNOLOGY & MARKETS", (55, 71, 79),
     "Cognition raises $3bn",
     "Devin maker valued at $78bn"),
    ("TECHNOLOGY & MARKETS", (55, 71, 79),
     "Alibaba unveils Qwen4",
     "Open model with 1m-token context window"),
    ("TECHNOLOGY & MARKETS", (55, 71, 79),
     "Solidigm scraps $45bn plant",
     "SK hynix unit drops New York NAND site"),
    ("SPORT & CULTURE", (46, 125, 50),
     "Marchand smashes medley WR",
     "French star breaks 400m world record"),
    ("SPORT & CULTURE", (46, 125, 50),
     "Douglass doubles sprint mark",
     "US swimmer lowers 50m free record twice"),
    ("SPORT & CULTURE", (46, 125, 50),
     "Inter fight back for 4-4",
     "Frosinone held after three-goal lead"),
    ("SPORT & CULTURE", (46, 125, 50),
     "Fans delay Man Utd kick-off",
     "Coventry match held 95 minutes by blockade"),
]

# Column plan: region groups dealt across three columns, balanced by count.
COLUMNS = [
    ["MIDDLE EAST & GULF", "UKRAINE & RUSSIA", "AFRICA"],
    ["UNITED STATES", "SOUTH ASIA", "SPORT & CULTURE"],
    ["CHINA & EAST ASIA", "EUROPE", "TECHNOLOGY & MARKETS"],
]

NUMBERS = [
    ("12", "killed in Kyiv strikes"),
    ("26", "dead in Fujian tunnel fire"),
    ("23", "migrants drowned off Tunisia"),
    ("15", "ships hit in Hormuz"),
    ("600k", "Russian troops killed"),
    ("-6,000", "US jobs in November"),
]

LEAD_FACTS = [
    "15 ships hit in two weeks",
    "Pilot rescued by drone boat",
    "Oil routes rattled",
]


def font(path, size):
    return ImageFont.truetype(path, size)


def fit_one_line(draw, text, fnt, max_w):
    """Truncate text with an ellipsis so it fits max_w in one line."""
    if draw.textlength(text, font=fnt) <= max_w:
        return text
    ell = "..."
    while text and draw.textlength(text + ell, font=fnt) > max_w:
        text = text[:-1]
    return text + ell


def wrap(draw, text, fnt, max_w):
    """Greedy word wrap to max_w, returns list of lines."""
    lines, cur = [], ""
    for word in text.split(" "):
        trial = (cur + " " + word).strip()
        if draw.textlength(trial, font=fnt) <= max_w:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def draw_masthead(d):
    kicker = font(SANS_B, 13)
    title = font(SERIF_B, 56)
    date_f = font(SANS, 14)
    d.text((W // 2, 30), "SATURDAY 5 DECEMBER 2026  ·  35 STORIES  ·  9 REGIONS",
           font=kicker, fill=MUTED, anchor="ma")
    d.text((W // 2, 62), "THE WORLD IN ONE DAY",
           font=title, fill=INK, anchor="ma")
    d.text((W // 2, 122), "Saturday 5 December 2026 — the day's world news, summed up in one image",
           font=date_f, fill=MUTED, anchor="ma")
    d.line([(28, 142), (996, 142)], fill=INK, width=3)
    d.line([(28, 147), (996, 147)], fill=INK, width=1)


def draw_lead(d):
    kick = font(SANS_B, 13)
    head = font(SERIF_B, 36)
    deck = font(SERIF, 15)
    fact = font(SANS_B, 12)
    d.text((28, 160), "GULF ON EDGE  —  LEAD STORY", font=kick, fill=RED)
    d.text((28, 182), "Saudi strikes back as Hormuz burns",
           font=head, fill=INK)
    deck_lines = wrap(d, "Riyadh escalates against the Houthis, a US F-16 goes down "
                      "near the strait and a tanker is hit off Fujairah — the world's "
                      "busiest oil chokepoint on a knife edge.", deck, 968)
    y = 224
    for line in deck_lines[:2]:
        d.text((28, y), line, font=deck, fill=INK)
        y += 20
    # three lead facts as chips
    x = 28
    y = 262
    for text in LEAD_FACTS:
        tw = d.textlength(text, font=fact)
        d.rounded_rectangle([x, y, x + tw + 22, y + 24], radius=4,
                            outline=RED, width=1)
        d.text((x + 11, y + 5), text, font=fact, fill=RED)
        x += tw + 22 + 12


def draw_numbers(d):
    d.line([(28, 300), (996, 300)], fill=RULE, width=1)
    num_f = font(SANS_B, 27)
    lab_f = font(SANS, 11)
    chip_w = 968 // 6
    for i, (num, lab) in enumerate(NUMBERS):
        x = 28 + i * chip_w
        d.text((x + chip_w // 2, 310), num, font=num_f, fill=RED, anchor="ma")
        lab_lines = wrap(d, lab, lab_f, chip_w - 12)
        y = 342
        for line in lab_lines[:2]:
            d.text((x + chip_w // 2, y), line, font=lab_f, fill=MUTED, anchor="ma")
            y += 13
        if i:
            d.line([(x, 308), (x, 372)], fill=RULE, width=1)
    d.line([(28, 380), (996, 380)], fill=RULE, width=1)


def draw_region_header(d, x, y, w, name, colour):
    fnt = font(SANS_B, 13)
    d.rectangle([x, y + 2, x + 11, y + 13], fill=colour)
    d.text((x + 18, y), name, font=fnt, fill=colour)
    d.line([(x, y + 20), (x + w, y + 20)], fill=colour, width=1)
    return y + 28


def draw_story(d, x, y, w, headline, deck, colour):
    head_f = font(SANS_B, 14)
    deck_f = font(SANS, 11)
    d.rectangle([x, y + 3, x + 7, y + 10], fill=colour)
    hl = fit_one_line(d, headline, head_f, w - 13)
    d.text((x + 13, y), hl, font=head_f, fill=INK)
    dk = fit_one_line(d, deck, deck_f, w - 13)
    d.text((x + 13, y + 16), dk, font=deck_f, fill=MUTED)
    return y + 36


def draw_columns(d):
    by_region = {}
    for region, colour, headline, deck in STORIES:
        by_region.setdefault(region, (colour, []))[1].append((headline, deck))
    col_w, gap, top = 304, 28, 396
    for ci, regions in enumerate(COLUMNS):
        x = 28 + ci * (col_w + gap)
        y = top
        for region in regions:
            colour, items = by_region[region]
            y = draw_region_header(d, x, y, col_w, region, colour)
            for headline, deck in items:
                y = draw_story(d, x, y, col_w, headline, deck, colour)
            y += 6
        # column divider
        if ci:
            d.line([(x - gap // 2, top), (x - gap // 2, 962)], fill=RULE, width=1)


def draw_footer(d):
    fnt = font(SANS, 11)
    d.line([(28, 976), (996, 976)], fill=INK, width=2)
    d.text((W // 2, 986),
           "Sources: Reuters · AP · NYT · BBC · The Star   —   35 stories · Saturday 5 December 2026",
           font=fnt, fill=MUTED, anchor="ma")


def render(out_path):
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    draw_masthead(d)
    draw_lead(d)
    draw_numbers(d)
    draw_columns(d)
    draw_footer(d)
    img.save(out_path, format="PNG")
    return out_path


if __name__ == "__main__":
    import sys
    target = sys.argv[1] if len(sys.argv) > 1 else "entry.png"
    render(target)
    print("wrote", target)
