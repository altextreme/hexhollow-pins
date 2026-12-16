# Hex & Hollow TEST pin (Dec 16 2026): Iceland's 13 Yule Lads.
# Edutainment, product pin, tall by design (1000 x 2100): the content is a 13-night timeline,
# which needs the length; the hook sits in the top third so it reads before the feed crops or scrolls.
# Product: Black Cat Christmas Sweatshirt, Merry-ish. Still here. (listing 4625430736), shown as a
# clean cutout from its white-background mockup on a cream band at the foot.
# Palette from the product: cream print (235,220,206), hat and gift red (182,64,64), black shirt;
# field is a deep wine built from that red.
# Facts (National Museum of Iceland, "The Yule Lads"; Visit Reykjavik): 13 Yule Lads, sons of the
# ogres Gryla and Leppaludi, arrive one a night from Dec 12 to Dec 24 in this order: Sheep-Cote Clod,
# Gully Gawk, Stubby, Spoon Licker, Pot Licker, Bowl Licker, Door Slammer, Skyr Gobbler,
# Sausage Swiper, Window Peeper, Door Sniffer, Meat Hook, Candle Beggar. Children leave a shoe on
# the windowsill; each Lad leaves a small gift in it.
import os

import numpy as np
from PIL import Image, ImageDraw, ImageFont

W, H, M = 1000, 2100, 72
S = 2
FIELD = (58, 20, 25)        # deep wine from the print's red
CREAM = (235, 220, 206)     # print cream
DIM = (205, 178, 170)       # small text on wine
RED = (182, 64, 64)         # print red, used on cream only
INK = (34, 22, 24)          # text on cream

LADS = [
    (12, 'Sheep-Cote Clod'), (13, 'Gully Gawk'), (14, 'Stubby'), (15, 'Spoon Licker'),
    (16, 'Pot Licker'), (17, 'Bowl Licker'), (18, 'Door Slammer'), (19, 'Skyr Gobbler'),
    (20, 'Sausage Swiper'), (21, 'Window Peeper'), (22, 'Door Sniffer'), (23, 'Meat Hook'),
    (24, 'Candle Beggar'),
]


def font(fam, wt, size):
    return ImageFont.truetype(f'assets/fonts/{fam}-latin-{wt}-normal.woff', round(size * S))


def P(x, y):
    return (round(x * S), round(y * S))


big = Image.new('RGB', (W * S, H * S), FIELD)
d = ImageDraw.Draw(big)


def text(x, y, s, f, fill, anchor='la'):
    d.text(P(x, y), s, font=f, fill=fill, anchor=anchor)


# ------------------------------------------------------------------ hook (top third)
EY = font('archivo', 600, 30)
text(M, 76, 'ICELAND, DECEMBER 12 TO 24', EY, DIM)

HF = font('gloock', 400, 126)
lines = ['Iceland has', '13 Santas.', 'All of them', 'are trolls.']
y = 124
for ln in lines:
    text(M, y, ln, HF, CREAM)
    y += 130

SF = font('archivo', 400, 34)
text(M, y + 34, 'One Yule Lad arrives each night to steal and', SF, DIM)
text(M, y + 80, 'play tricks. Each leaves a gift in your shoe.', SF, DIM)

# ------------------------------------------------------------------ timeline
TOP = 836
ROW = 56
NUMF = font('gloock', 400, 44)
NAMEF = font('archivo', 600, 44)
NOTEF = font('archivo', 600, 34)
LINE_X = M + 118          # vertical rule between date and name
d.line([P(LINE_X, TOP - 10), P(LINE_X, TOP + ROW * 12 + 20)], fill=(118, 62, 66), width=2 * S)

for i, (day, name) in enumerate(LADS):
    cy = TOP + i * ROW + 20          # optical center of the row
    hl = name == 'Door Slammer'
    if hl:
        d.rectangle([P(0, cy - 27), P(W, cy + 27)], fill=CREAM)
    numc = INK if hl else CREAM
    namec = INK if hl else CREAM
    text(LINE_X - 30, cy, str(day), NUMF, numc, anchor='rm')
    r = 7
    d.ellipse([P(LINE_X - r, cy - r), P(LINE_X + r, cy + r)], fill=RED if hl else CREAM)
    text(LINE_X + 34, cy, name, NAMEF, namec, anchor='lm')
    if hl:
        text(W - M, cy, 'THE EMO ONE', NOTEF, RED, anchor='rm')

# ------------------------------------------------------------------ product band (cream, hard edge)
BAND = 1600
d.rectangle([P(0, BAND), P(W, H)], fill=CREAM)

# cutout: flood the white mockup background from the corners, keep the shirt
src = Image.open('photos/4625430736-1.jpg').convert('RGB')
a = np.array(src).astype(np.int16)
white = (a.min(axis=2) > 200)      # loose cutoff so the light anti-aliased rim joins the background
from collections import deque
h, w = white.shape
bg = np.zeros_like(white)
q = deque([(0, 0), (0, w - 1), (h - 1, 0), (h - 1, w - 1)])
for p in q:
    bg[p] = True
while q:
    yy, xx = q.popleft()
    for ny, nx in ((yy + 1, xx), (yy - 1, xx), (yy, xx + 1), (yy, xx - 1)):
        if 0 <= ny < h and 0 <= nx < w and white[ny, nx] and not bg[ny, nx]:
            bg[ny, nx] = True
            q.append((ny, nx))
from PIL import ImageFilter
alpha = Image.fromarray(np.where(bg, 0, 255).astype(np.uint8))
shirt = src.copy()
shirt.putalpha(alpha)
shirt = shirt.crop(alpha.getbbox())
SH = H - BAND - 2 * 70                       # whole shirt inside the band, 70 px clear top and bottom
SW = round(shirt.width * SH / shirt.height)
shirt = shirt.resize((SW * S, SH * S), Image.LANCZOS)
sa = shirt.getchannel('A').filter(ImageFilter.MinFilter(5))   # choke 2 px at render size
sa = sa.point(lambda v: 255 if v > 128 else 0).filter(ImageFilter.GaussianBlur(0.6))
shirt.putalpha(sa)
sx = W - M - SW
sy = BAND + 70
big.paste(shirt, P(sx, sy), shirt)

PF = font('gloock', 400, 60)
text(M, BAND + 59, 'Survived', PF, INK)
text(M, BAND + 125, 'all 13?', PF, INK)
BF = font('archivo', 600, 34)
text(M, BAND + 221, 'Merry-ish.', BF, RED)
text(M, BAND + 263, 'Still here.', BF, RED)

# footer
logo = Image.open('assets/hh-monogram-white-140.png').convert('RGBA')
lh = 38
logo = logo.resize((round(logo.width * lh / logo.height) * S, lh * S), Image.LANCZOS)
tint = Image.new('RGBA', logo.size, INK + (255,))
tint.putalpha(logo.getchannel('A'))
big.paste(tint, P(M, H - 70 - lh), tint)
FF = font('archivo', 600, 32)
text(M + logo.width / S + 14, H - 70 - lh / 2, 'Hex & Hollow', FF, INK, anchor='lm')

out = big.resize((W, H), Image.LANCZOS)
out.save(os.environ.get('PIN_OUT', 'pins/2026-12-16-yule-lads-13-break-ins-v3.jpg'), 'JPEG', quality=82,
         optimize=True, progressive=True)
