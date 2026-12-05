#!/usr/bin/env python3
"""Render the 4 December 2026 world-news front page (1024x1024 PNG).
Local authoring tool only; the submitted main.py copies entry.png verbatim.
Requires Pillow and DejaVu fonts (authoring machine only, no network)."""
from PIL import Image, ImageDraw, ImageFont
import textwrap, os

W = H = 1024
PAPER = (247, 242, 231); INK = (20, 20, 20); MUTED = (85, 80, 72)
RED = (176, 42, 32); NAVY = (23, 54, 93); TEAL = (0, 105, 100)
OCHRE = (176, 116, 0); PLUM = (105, 45, 110); GREEN = (45, 110, 55)
F = "/usr/share/fonts/truetype/dejavu/"
def font(name, size): return ImageFont.truetype(F + name, size)
SERIF_B = lambda s: font("DejaVuSerif-Bold.ttf", s)
SANS = lambda s: font("DejaVuSans.ttf", s)
SANS_B = lambda s: font("DejaVuSans-Bold.ttf", s)

img = Image.new("RGB", (W, H), PAPER)
d = ImageDraw.Draw(img)

def wrap(text, fnt, width):
    words, lines, cur = text.split(), [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if d.textlength(t, font=fnt) <= width: cur = t
        else: lines.append(cur); cur = w
    if cur: lines.append(cur)
    return lines

def block(x, y, text, fnt, width, fill=INK, leading=1.12, max_lines=None):
    lines = wrap(text, fnt, width)
    if max_lines: lines = lines[:max_lines]
    lh = int(fnt.size * leading)
    for ln in lines:
        d.text((x, y), ln, font=fnt, fill=fill); y += lh
    return y

# Masthead
d.rectangle([0, 0, W, 112], fill=INK)
d.text((28, 14), "THE WORLD IN ONE DAY", font=SERIF_B(52), fill=(255, 252, 244))
d.text((30, 76), "FRIDAY  4  DECEMBER  2026", font=SANS_B(21), fill=(255, 205, 90))
right = "18 stories  ·  7 regions"
d.text((W - 28 - d.textlength(right, font=SANS_B(17)), 80), right,
       font=SANS_B(17), fill=(230, 225, 215))
d.rectangle([0, 112, W, 118], fill=RED)

# Lead row
def lead(x, w, color, tag, big, head, body):
    y0, y1 = 130, 322
    d.rounded_rectangle([x, y0, x + w, y1], 10, fill=color)
    d.text((x + 16, y0 + 12), tag, font=SANS_B(13), fill=(255, 220, 160))
    bf = 44
    while d.textlength(big, font=SERIF_B(bf)) > w - 32 and bf > 20: bf -= 2
    d.text((x + 16, y0 + 30), big, font=SERIF_B(bf), fill=(255, 255, 255))
    yy = block(x + 16, y0 + 86, head, SANS_B(19), w - 32, (255, 255, 255), 1.1, 2)
    block(x + 16, yy + 4, body, SANS(14), w - 32, (238, 235, 228), 1.15, 3)

lead(20, 372, RED, "ASIA-PACIFIC · LEAD STORY", "62 dead in Papua",
     "Indonesia unrest toll rises; 11,111 displaced",
     "Police said 69 were injured in riots linked to the independence anniversary and a dormitory attack. Wamena alone lost 39.")
lead(404, 316, NAVY, "MIDDLE EAST · GAZA", "30–60 days",
     "International force could enter Gaza soon",
     "Mladenov told AP up to 500 troops may deploy first to Rafah; Palestinian police training in Egypt is due soon.")
lead(732, 272, (70, 55, 45), "EUROPE · RUSSIA", "5 killed",
     "Blast at Sarov nuclear research centre",
     "A powder charge detonated at a non-nuclear site; officials said radiation was normal, no leak.")

# Story grid: (region, colour, headline, body)
cards = [
 ("EUROPE", RED, "‘Crude fake’ transcript sparks Moscow–Europe row",
  "Russia summoned UK and French ambassadors over an alleged Macron–Burnham call on prolonging the Ukraine war. Both capitals denied it."),
 ("MIDDLE EAST", NAVY, "Eisenkot nears Israeli government as deadline looms",
  "Gadi Eisenkot pledged a broad coalition — or a national-emergency government — before Sunday’s mandate expires, rejecting Netanyahu’s unity offer."),
 ("MIDDLE EAST", NAVY, "Syrian navy chief killed at Saudi base; cause disputed",
  "Four Syrian officers died. Officials told AP/Reuters a Houthi strike hit the base; Damascus and Riyadh called it a training-exercise accident."),
 ("ASIA-PACIFIC", RED, "Philippines VP testifies in impeachment trial",
  "Sara Duterte disputed an alleged ₱817.87m in unexplained wealth, calling the forensic estimate baseless as prosecutors pressed her on assets and deposits."),
 ("GLOBAL · CLIMATE", TEAL, "Strongest El Niño on record to persist into 2027",
  "The UN weather agency warned of extreme heat, floods and drought, with 49 million more people at risk of acute food insecurity by late 2027."),
 ("AMERICAS", GREEN, "Venezuela’s González returns from exile",
  "Edmundo González, widely recognised as the 2024 election winner, came home after two years in Spain to crowds chanting for freedom."),
 ("AMERICAS", GREEN, "Haitian and Salvadoran forces retake gang-held sites",
  "Troops seized a power plant and coast-guard HQ in Carrefour, near Port-au-Prince, in an early test of Bukele’s exported anti-gang campaign."),
 ("AMERICAS", GREEN, "Canada concedes it will miss climate target",
  "PM Mark Carney put 2030 cuts at about 25% from 2005, short of the 40–45% pledge, and shifted to investment over bans and regulations."),
 ("AFRICA", OCHRE, "Congo fighting rages a year after ‘peace’ deal",
  "Rwanda-backed rebels seized Luvungi and advanced on Uvira, sending at least 6,000 people fleeing to Burundi despite the US-led accord."),
 ("EUROPE", PLUM, "France returns ‘human zoo’ remains after 134 years",
  "Six Kali’na and Arawak people who died exhibited in 1892 Paris were handed over for return to French Guiana — an “act of truth,” Macron said."),
 ("EUROPE · TECH", PLUM, "EU accuses Meta of failing to curb scam ads",
  "Brussels preliminarily found a Digital Services Act breach over AI impersonation ads; a fine could reach 6% of global turnover. Meta rejects it."),
 ("UNITED STATES", NAVY, "Nvidia’s Huang admits chips are being smuggled",
  "After a bruising Senate grilling over China diversion, Jensen Huang said computers with Nvidia chips are smuggled; Trump defended him on Friday."),
 ("UNITED STATES", NAVY, "Ex-adviser Bolton jailed six months",
  "John Bolton was sentenced for mishandling classified material in diary notes shared with family, plus a $2.25m fine and loss of pension."),
 ("GLOBAL · MONEY", OCHRE, "Billionaires pass 3,000; wealth nears $20 trillion",
  "UBS counted 3,302 billionaires holding a record $19.7tn, up nearly a quarter in a year — the fastest rise in five years."),
 ("GLOBAL · SECURITY", TEAL, "UN: keep humans in control of nuclear weapons",
  "75 countries at the nuclear-ban treaty review urged nuclear states to ensure human control, warning AI could elevate nuclear risks."),
]
cols, gap, x0, y0 = 3, 12, 20, 334
cw = (W - 40 - gap * (cols - 1)) // cols
ch = 115
for i, (region, color, head, body) in enumerate(cards):
    x = x0 + (i % cols) * (cw + gap); y = y0 + (i // cols) * (ch + 5)
    d.rounded_rectangle([x, y, x + cw, y + ch], 8, fill=(255, 253, 248),
                        outline=(205, 196, 178), width=1)
    d.rectangle([x, y, x + 6, y + ch], fill=color)
    d.text((x + 14, y + 7), region, font=SANS_B(11), fill=color)
    yy = block(x + 14, y + 23, head, SANS_B(16), cw - 26, INK, 1.08, 2)
    block(x + 14, yy + 3, body, SANS(12.5), cw - 26, (55, 52, 48), 1.12, 4)

# Day in numbers
ny = y0 + 5 * (ch + 5) + 4
d.rounded_rectangle([20, ny, W - 20, ny + 52], 8, fill=INK)
nums = [("62", "dead in Papua"), ("500", "troops first to Gaza"),
        ("$19.7tn", "3,302 billionaires"), ("134 yrs", "remains go home"),
        ("25%", "Canada cut; pledge 40–45%")]
nx = 36
for big, small in nums:
    d.text((nx, ny + 7), big, font=SERIF_B(24), fill=(255, 205, 90))
    d.text((nx, ny + 34), small, font=SANS(11), fill=(235, 230, 220))
    nx += 190
d.text((22, H - 22),
       "4 Dec 2026 reporting checked against AP · Reuters · AFP · Al Jazeera · CNN · Philstar. Full source links in README.",
       font=SANS(11), fill=MUTED)

out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")
img.save(out, "PNG", optimize=True)
print(out, img.size, os.path.getsize(out))
