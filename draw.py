# Draws entry.png: a one-page newspaper front page summing up the world news
# of Saturday 28 November 2026. Every fact is hardcoded (no network, no clock,
# no randomness), so the output is byte-for-byte deterministic.
# Run: python3 draw.py  -> writes entry.png next to this file.

from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
PAPER = (251, 248, 241)
INK = (26, 26, 26)
NAVY = (20, 33, 61)
GOLD = (185, 138, 31)
GREY = (96, 96, 96)
BODY = (58, 58, 58)
RULE = (203, 195, 178)

SERIF_B = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SERIF = "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"

# (region, tag colour, icon, headline, summary) — every fact verified against
# at least two independent summaries of 28 Nov 2026 (see SOURCES.md).
STORIES = [
    ("AFGHANISTAN", (178, 58, 0), "burst",
     "Blast beside Afghan school kills seven students",
     "An explosion at a depot storing mining explosives beside a middle "
     "school in Kunar kills seven students and injures nearly 100 on "
     "Saturday morning."),
    ("UKRAINE", (31, 78, 121), "drone",
     "Record drone night over Russia and Ukraine",
     "Moscow claims a record 1,246 Ukrainian drones downed overnight; "
     "Kyiv says it stopped 141 of 162 and proposes a Black Sea ceasefire."),
    ("TAIWAN", (46, 107, 52), "ballot",
     "Taiwan votes as China sends warplanes",
     "Taiwan holds local elections in 22 cities and counties, with a "
     "referendum on nuclear power, as China sends 33 warplanes and eight "
     "warships around the island."),
    ("AUSTRALIA", (91, 58, 140), "columns",
     "Victoria landslide ends 12 years of Labor",
     "Australia's conservatives win a landslide in Victoria's state "
     "election; Liberal leader Jess Wilson is set to become the state's "
     "first popularly elected female premier."),
    ("GAZA", (158, 24, 24), "cross",
     "Strike kills two MSF staff in Gaza",
     "An Israeli strike kills two M\u00e9decins Sans Fronti\u00e8res staff "
     "outside a clinic in Gaza City; the army confirms it carried out the "
     "strike, bringing MSF's staff killed in Gaza to 17."),
    ("GERMANY", (112, 84, 16), "euro",
     "Germany passes record \u20ac556bn budget",
     "The Bundestag approves a \u20ac556bn 2027 budget with record defence "
     "spending and \u20ac210bn of new borrowing \u2014 the second-highest "
     "since the Second World War."),
]

MARKETS = ("MARKETS  \u00b7  Brent $95.44, first weekly gain in Nov"
           "  \u00b7  S&P 500 +1.6%  \u00b7  Gold $3,653")


def wrap(d, text, font, max_w):
    words, lines, cur = text.split(), [], ""
    for w in words:
        trial = (cur + " " + w).strip()
        if d.textlength(trial, font=font) <= max_w:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def icon(d, kind, x, y, s, colour):
    """A small white pictogram on a solid colour square."""
    d.rectangle([x, y, x + s, y + s], fill=colour)
    w = (255, 255, 255)
    c = s // 2
    if kind == "burst":
        pts = []
        import math
        for k in range(16):
            r = s * 0.42 if k % 2 == 0 else s * 0.16
            a = math.pi * k / 8 - math.pi / 2
            pts.append((x + c + r * math.cos(a), y + c + r * math.sin(a)))
        d.polygon(pts, fill=w)
    elif kind == "drone":
        d.ellipse([x + c - 6, y + c - 6, x + c + 6, y + c + 6], fill=w)
        for dx, dy in ((-1, -1), (1, -1), (-1, 1), (1, 1)):
            px, py = x + c + dx * s * 0.32, y + c + dy * s * 0.32
            d.line([x + c, y + c, px, py], fill=w, width=3)
            d.ellipse([px - 5, py - 5, px + 5, py + 5], outline=w, width=3)
    elif kind == "ballot":
        d.rectangle([x + s * 0.22, y + s * 0.38, x + s * 0.78, y + s * 0.80],
                    outline=w, width=4)
        d.line([x + s * 0.32, y + s * 0.30, x + s * 0.68, y + s * 0.30],
               fill=w, width=4)
        d.line([x + s * 0.38, y + s * 0.58, x + s * 0.48, y + s * 0.68,
                x + s * 0.66, y + s * 0.44], fill=w, width=4)
    elif kind == "columns":
        d.rectangle([x + s * 0.18, y + s * 0.24, x + s * 0.82, y + s * 0.32],
                    fill=w)
        for fx in (0.22, 0.44, 0.66):
            d.rectangle([x + s * fx, y + s * 0.38, x + s * (fx + 0.10),
                         y + s * 0.72], fill=w)
        d.rectangle([x + s * 0.16, y + s * 0.76, x + s * 0.84, y + s * 0.82],
                    fill=w)
    elif kind == "cross":
        t = s * 0.16
        d.rectangle([x + c - t, y + s * 0.20, x + c + t, y + s * 0.80], fill=w)
        d.rectangle([x + s * 0.20, y + c - t, x + s * 0.80, y + c + t], fill=w)
    elif kind == "euro":
        f = ImageFont.truetype(SANS_B, int(s * 0.62))
        g = "\u20ac"
        gw = d.textlength(g, font=f)
        d.text((x + (s - gw) / 2, y + s * 0.16), g, font=f, fill=w)


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)

    # --- masthead ---
    d.rectangle([0, 0, W, 148], fill=NAVY)
    f_title = ImageFont.truetype(SERIF_B, 58)
    title = "THE WORLD IN ONE DAY"
    d.text(((W - d.textlength(title, font=f_title)) / 2, 22), title,
           font=f_title, fill=(255, 255, 255))
    f_date = ImageFont.truetype(SANS_B, 25)
    date = "S A T U R D A Y ,  2 8  N O V E M B E R  2 0 2 6"
    d.text(((W - d.textlength(date, font=f_date)) / 2, 96), date,
           font=f_date, fill=(201, 162, 39))
    d.line([0, 148, W, 148], fill=GOLD, width=4)

    # --- standfirst ---
    f_stand = ImageFont.truetype(SERIF, 23)
    stand = "Six stories that defined the day"
    d.text(((W - d.textlength(stand, font=f_stand)) / 2, 168), stand,
           font=f_stand, fill=GREY)

    # --- story grid: 2 columns x 3 rows ---
    mx, gap = 48, 32
    col_w = (W - 2 * mx - gap) // 2
    top, row_h = 216, 222
    f_tag = ImageFont.truetype(SANS_B, 17)
    f_head = ImageFont.truetype(SERIF_B, 26)
    f_body = ImageFont.truetype(SANS, 19)
    icon_s = 52

    for i, (region, colour, kind, head, body) in enumerate(STORIES):
        cx = mx + (i % 2) * (col_w + gap)
        cy = top + (i // 2) * row_h
        icon(d, kind, cx + col_w - icon_s, cy - 4, icon_s, colour)
        d.text((cx, cy), region, font=f_tag, fill=colour)
        d.line([cx, cy + 28, cx + 44, cy + 28], fill=colour, width=3)
        y = cy + 42
        for line in wrap(d, head, f_head, col_w):
            d.text((cx, y), line, font=f_head, fill=INK)
            y += 33
        y += 6
        for line in wrap(d, body, f_body, col_w):
            d.text((cx, y), line, font=f_body, fill=BODY)
            y += 26
        if i // 2 < 2:
            d.line([cx, top + (i // 2 + 1) * row_h - 18,
                    cx + col_w, top + (i // 2 + 1) * row_h - 18],
                   fill=RULE, width=1)

    # --- markets strip ---
    my = top + 3 * row_h + 6
    d.rectangle([0, my, W, my + 62], fill=NAVY)
    f_mkt = ImageFont.truetype(SANS_B, 20)
    d.text(((W - d.textlength(MARKETS, font=f_mkt)) / 2, my + 19), MARKETS,
           font=f_mkt, fill=(255, 255, 255))

    # --- footer ---
    f_foot = ImageFont.truetype(SANS, 15)
    foot = "Compiled from wire reports  \u00b7  28 November 2026"
    d.text(((W - d.textlength(foot, font=f_foot)) / 2, my + 74), foot,
           font=f_foot, fill=GREY)

    img.save("entry.png", optimize=True)
    print("wrote entry.png", img.size)


if __name__ == "__main__":
    main()
