#!/usr/bin/env python3
"""Render the 1024x1024 newspaper front page for 6 December 2026.
Deterministic: fixed fonts, fixed layout, no randomness, no network.
All facts sourced 2026-12-06 (see SOURCES.md)."""
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
PAPER = (247, 242, 231)
INK = (18, 18, 18)
RED = (158, 28, 28)
NAVY = (18, 42, 78)
GREY = (90, 86, 78)
LIGHT = (232, 226, 212)

SERIF = "/usr/share/fonts/truetype/liberation/LiberationSerif-Bold.ttf"
SERIF_R = "/usr/share/fonts/truetype/liberation/LiberationSerif-Regular.ttf"
SERIF_I = "/usr/share/fonts/truetype/liberation/LiberationSerif-Italic.ttf"
SANS = "/usr/share/fonts/truetype/liberation/LiberationSans-Regular.ttf"
SANS_B = "/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf"

def font(path, size):
    return ImageFont.truetype(path, size)

img = Image.new("RGB", (W, H), PAPER)
d = ImageDraw.Draw(img)

def rule(y, x0=36, x1=988, w=2, color=INK):
    d.line([(x0, y), (x1, y)], fill=color, width=w)

def wrap(text, fnt, max_w):
    words, lines, cur = text.split(), [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if d.textlength(t, font=fnt) <= max_w:
            cur = t
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines

def para(text, fnt, x, y, max_w, leading, color=INK):
    for line in wrap(text, fnt, max_w):
        d.text((x, y), line, font=fnt, fill=color)
        y += leading
    return y

def kicker(text, x, y, color=RED, size=16):
    d.text((x, y), text, font=font(SANS_B, size), fill=color)
    return y + 22

# ---- Masthead ----
d.text((36, 16), "THE WORLD IN ONE PAGE", font=font(SERIF, 60), fill=INK)
d.text((36, 88), "One day. One page. The world, summed up.", font=font(SERIF_I, 21), fill=GREY)
d.text((700, 96), "No. 340  •  Price: free", font=font(SANS, 15), fill=GREY)
rule(126, w=4)
d.rectangle([36, 134, 988, 168], fill=INK)
d.text((48, 141), "SUNDAY 6 DECEMBER 2026", font=font(SANS_B, 20), fill=(255, 255, 255))
d.text((560, 142), "6 STORIES  •  WORLD  •  SCIENCE  •  SPORT", font=font(SANS_B, 15), fill=(220, 220, 220))

# ---- LEAD: Gaza (y 180-478) ----
kicker("LEAD  •  GAZA  •  ISRAEL", 36, 182)
d.text((36, 206), "HAMAS MILITARY", font=font(SERIF, 44), fill=INK)
d.text((36, 252), "CHIEF KILLED", font=font(SERIF, 44), fill=INK)
d.text((36, 298), "IN GAZA", font=font(SERIF, 44), fill=RED)
y = para("Israel says Nafez Sabih, chief of Hamas's military branch "
         "in Gaza, was killed in an Israeli strike overnight from "
         "Saturday to Sunday.",
         font(SERIF_R, 18), 36, 352, 590, 23)
y = para("In Israel, Gadi Eisenkot has until midnight tonight to "
         "announce a new government — or ask for a 14-day extension.",
         font(SERIF_R, 18), 36, y + 4, 590, 23)
# lead visual panel
d.rectangle([660, 182, 988, 430], fill=NAVY)
d.text((678, 194), "GAZA — OVERNIGHT", font=font(SANS_B, 15), fill=(255, 210, 120))
d.ellipse([730, 232, 800, 302], outline=(140, 180, 220), width=3)
d.ellipse([752, 254, 778, 280], fill=RED, outline=(255, 255, 255), width=2)
d.text((812, 260), "GAZA", font=font(SANS_B, 17), fill=(255, 255, 255))
d.text((678, 330), "Strike reported", font=font(SANS, 14), fill=(200, 210, 230))
d.text((678, 352), "Sat. night – Sun.", font=font(SANS, 14), fill=(200, 210, 230))
d.text((678, 388), "Deadline: midnight Sun.", font=font(SANS_B, 14), fill=(255, 210, 120))
rule(478, w=2)

# ---- Row 2: Pakistan | USA (y 492-660) ----
kicker("PAKISTAN  •  BALOCHISTAN", 36, 492)
d.text((36, 514), "8 HOSTAGES KILLED", font=font(SERIF, 28), fill=INK)
d.text((36, 546), "AT REKO DIQ MINE", font=font(SERIF, 28), fill=INK)
para("Attackers struck the Reko Diq copper-and-gold mine. The "
     "eight killed were one Australian, two South Africans and "
     "five Pakistanis. All attackers are dead, the government says.",
     font(SERIF_R, 16), 36, 584, 450, 20)
kicker("UNITED STATES  •  TEXAS", 524, 492)
d.text((524, 514), "FIRST U.S. MILITARY", font=font(SERIF, 28), fill=INK)
d.text((524, 546), "EXECUTION SINCE 1961", font=font(SERIF, 28), fill=RED)
para("Former Maj. Nidal Hasan, the 2009 Fort Hood shooter, was "
     "executed by firing squad on Saturday. Pronounced dead at "
     "1:17 p.m. Central. About 55 relatives and survivors saw it.",
     font(SERIF_R, 16), 524, 584, 464, 20)
rule(660, w=2)

# ---- Row 3: China | Schumer (y 674-822) ----
kicker("CHINA  •  FUJIAN", 36, 674)
d.text((36, 696), "26 DEAD IN TUNNEL FIRE", font=font(SERIF, 27), fill=INK)
para("A truck caught fire around midnight in the Jikeng Tunnel, "
     "Ningde, trapping a bus behind it. All 26 killed were bus "
     "passengers; 10 more were injured.", font(SERIF_R, 16), 36, 730, 450, 20)
kicker("UNITED STATES  •  POLITICS", 524, 674)
d.text((524, 696), "SCHUMER TO RETIRE", font=font(SERIF, 27), fill=INK)
d.text((524, 726), "IN 2028", font=font(SERIF, 27), fill=INK)
para("Sen. Chuck Schumer, the Senate's top Democrat, will not "
     "seek another term in 2028, ending a career in Congress of "
     "nearly 50 years.", font(SERIF_R, 16), 524, 762, 464, 20)
rule(826, w=2)

# ---- Bottom strip: Science + Sport + Markets (y 840-946) ----
d.rectangle([36, 840, 988, 946], fill=LIGHT)
d.rectangle([48, 852, 210, 934], fill=(10, 16, 32))
stars = [(70, 872), (100, 862), (130, 884), (160, 864), (190, 880),
         (85, 902), (120, 912), (155, 904), (185, 922), (70, 926),
         (110, 928), (150, 926), (95, 884), (175, 894)]
for (sx, sy) in stars:
    d.ellipse([sx-2, sy-2, sx+2, sy+2], fill=(255, 255, 255))
d.text((58, 858), "GAIA", font=font(SANS_B, 12), fill=(255, 210, 120))
d.text((220, 850), "SCIENCE  •  2 BILLION STARS MAPPED", font=font(SANS_B, 15), fill=INK)
para("ESA's Gaia released its biggest map yet — 1.5 trillion "
     "observations of about 2 billion stars (2 Dec).",
     font(SERIF_R, 15), 220, 872, 380, 19)
d.text((620, 850), "SPORT  •  F1, ABU DHABI", font=font(SANS_B, 15), fill=INK)
para("Isack Hadjar took his first F1 pole, 1:23.956 — ahead of "
     "Kimi Antonelli; Max Verstappen 4th. Race: Sunday.",
     font(SERIF_R, 15), 620, 872, 360, 19)
d.text((220, 922), "MARKETS (Fri. close): Nasdaq −2.37%  •  Nikkei −2.70%  •  Brent $91.63",
       font=font(SANS_B, 13), fill=GREY)

# ---- Footer ----
d.text((36, 958), "Sources, all reported 6 Dec 2026: Horizon; The New York Times; AP / Reuters; Xinhua / CCTV; ESA (2 Dec); Formula 1 (5 Dec).",
       font=font(SANS, 12), fill=GREY)
d.text((36, 978), "THE WORLD IN ONE PAGE — Sunday 6 December 2026  •  One image, six stories, no invented quotes.",
       font=font(SANS_B, 12), fill=GREY)

img.save("entry.png", format="PNG", optimize=True)
print("saved entry.png", img.size)
