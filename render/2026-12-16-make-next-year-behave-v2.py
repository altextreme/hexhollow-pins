# v2: payoff line loses its period (one-sentence display line), Japan label back to ink.
# Hex & Hollow pin (Dec 16 2026): 8 New Year's Eve rituals, in the order midnight reaches them.
# Edutainment, link pin, tall by design (1000 x 2100): eight stops on a route that loses its
# meaning when cut. Hook (headline + first stop) in the top third; product and payoff at the foot.
# Product: Elder Emo sweatshirt, Emotionally at the Show, Physically in Bed by 9 (listing 4618209079),
# clean cutout from its white-background mockup (photos/4618209079-3.jpg) on the cream field.
# Palette sampled from the print: cream outline (field), shirt black (ink), print red (route + accents).
# Facts: Japan, joya no kane, 108 strikes for the 108 earthly desires (Osaka Metro NiNE; Japan Insides).
# Germany, Bleigiessen; EU limits stopped sales of lead kits in 2018, now wax or tin (berlintourism.org;
# Natuerlich German). Denmark, old plates thrown at friends' doors, jumping off chairs at midnight
# (AAA; Golden Tours). Spain, 12 grapes, one per chime (AAA). Scotland, first-footing: first visitor
# after midnight, ideally tall and dark-haired, bringing coal (Historic UK; scotland.org).
# Brazil, wear white, jump seven waves with a wish each (Wild Hunt; BR77). Colombia, empty suitcase
# round the block for travel (theplacetobe.lat; Medellin Guru). Ecuador, ano viejo effigies burned at
# midnight (Atlas Obscura; Laylita's Travels).
# Order = when midnight arrives: Japan UTC+9; Germany, Denmark, Spain UTC+1; Scotland UTC+0;
# Rio UTC-3; Colombia and mainland Ecuador UTC-5.
import os

import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont

from lib.icons import icon

W, H = 1000, 2100
S = 2
M = 72


def font(fam, wt, size):
    return ImageFont.truetype(f'assets/fonts/{fam}-latin-{wt}-normal.woff', round(size * S))


# ---- product cutout and palette -------------------------------------------------------------
src = Image.open('photos/4618209079-3.jpg').convert('RGB')
a = np.asarray(src).astype(np.int16)
gray = a.mean(axis=2)
# print colors: cream = bright warm pixels inside the print box; red = strong red pixels there
box = a[560:1260, 560:1500]
bb = box.reshape(-1, 3)
cream_px = bb[(bb.mean(axis=1) > 200) & (bb[:, 0] - bb[:, 2] > 12)]
red_px = bb[(bb[:, 0] > 120) & (bb[:, 1] < 70) & (bb[:, 2] < 70)]
shirt_px = a[1350:1500, 500:1500].reshape(-1, 3)
CREAM = tuple(int(v) for v in np.median(cream_px, axis=0))
RED = tuple(int(v) for v in np.median(red_px, axis=0))
SHIRT = tuple(int(v) for v in np.median(shirt_px, axis=0))
# field: the print cream, lifted a touch so the black shirt and ink sit on it cleanly
FIELD = tuple(min(255, round(c + (255 - c) * 0.35)) for c in CREAM)
INK = tuple(max(0, c - 4) for c in SHIRT)
INK = (max(INK[0], 26), max(INK[1], 22), max(INK[2], 22))
SOFT = tuple(round(INK[i] * 0.72 + FIELD[i] * 0.28) for i in range(3))
RED_D = tuple(round(c * 0.86) for c in RED)

# matte: background = bright pixels connected to the border; holes (the cream print) stay in
binm = Image.fromarray(((gray > 205) * 255).astype(np.uint8)).copy()  # copy: floodfill needs a writable image
for seed in [(0, 0), (2047, 0), (0, 2047), (2047, 2047), (1024, 5), (1024, 2040), (5, 1024), (2040, 1024)]:
    if binm.getpixel(seed) == 255:
        ImageDraw.floodfill(binm, seed, 128)
bg = np.asarray(binm) == 128
mask = Image.fromarray(((~bg) * 255).astype(np.uint8))
mask = mask.filter(ImageFilter.MinFilter(7))          # choke so no white rim survives
mask = mask.filter(ImageFilter.GaussianBlur(1.2))
ys, xs = np.where(np.asarray(mask) > 10)
crop = (xs.min(), ys.min(), xs.max() + 1, ys.max() + 1)
shirt = src.crop(crop).convert('RGBA')
shirt.putalpha(mask.crop(crop))

# ---- canvas ---------------------------------------------------------------------------------
im = Image.new('RGBA', (W * S, H * S), FIELD + (255,))
d = ImageDraw.Draw(im)


def P(x, y):
    return (round(x * S), round(y * S))


def text(xy, s, f, fill, anchor='la'):
    d.text(P(*xy), s, font=f, fill=fill, anchor=anchor)


# eyebrow
EY = font('manrope', 800, 30)
text((M, 70), 'NEW YEAR’S EVE, IN THE ORDER MIDNIGHT ARRIVES', EY, RED_D)

# headline (one sentence, no period)
HF = font('fraunces', 900, 108)
lines = ['8 ways to make', 'next year', 'behave']
y = 118
for ln in lines:
    text((M - 4, y), ln, HF, INK)
    y += 112
HEAD_BOTTOM = y + 6

# ---- route ----------------------------------------------------------------------------------
STOPS = [
    ('ringing-bell', 'Japan', ['Temples ring a bell 108 times,', 'one for each earthly desire']),
    ('melting-metal', 'Germany', ['Pour hot wax in water, read the', 'blob. It was lead until a 2018 ban']),
    ('broken-pottery', 'Denmark', ['Smash old plates on friends’', 'doors. Then jump off a chair']),
    ('grapes', 'Spain', ['Eat 12 grapes, one for', 'each chime of midnight']),
    ('coal-pile', 'Scotland', ['First guest after midnight: tall,', 'dark-haired, carrying coal']),
    ('big-wave', 'Brazil', ['Wear white and jump seven', 'waves, one wish per wave']),
    ('suitcase', 'Colombia', ['Run around the block with an', 'empty suitcase to travel more']),
    ('scarecrow', 'Ecuador', ['Burn a life-size dummy of', 'the old year in the street']),
]
NF = font('manrope', 800, 40)
BF = font('manrope', 600, 32)
R = 58                       # marker radius
CX = M + R                   # spine x
TOP = HEAD_BOTTOM + 44       # first marker top
STEP = 148
centres = [(CX, TOP + R + i * STEP) for i in range(len(STOPS))]

# the route: one dashed red spine from the first marker to the last, behind the markers
y0, y1 = centres[0][1], centres[-1][1]
yy = y0
while yy < y1:
    d.line([P(CX, yy), P(CX, min(yy + 20, y1))], fill=RED, width=round(6 * S))
    yy += 32

for i, ((name, country, body), (cx, cy)) in enumerate(zip(STOPS, centres)):
    d.ellipse([P(cx - R, cy - R), P(cx + R, cy + R)], fill=INK)
    ic = icon(f'gi:{name}', round(96 * S), FIELD)
    im.alpha_composite(ic, P(cx - 48, cy - 48))
    tx = cx + R + 36
    ty = cy - 64
    text((tx, ty), country, NF, INK)
    for k, ln in enumerate(body):
        text((tx, ty + 50 + k * 40), ln, BF, SOFT)

ROUTE_BOTTOM = centres[-1][1] + R

# ---- payoff and product -------------------------------------------------------------------
PY = ROUTE_BOTTOM + 52
d.line([P(M, PY), P(W - M, PY)], fill=SOFT, width=round(2 * S))
sh_h = H - PY - 96
sh_w = round(shirt.width * sh_h / shirt.height)
shirt_s = shirt.resize((round(sh_w * S), round(sh_h * S)), Image.LANCZOS)
sx = M - 14
sy = PY + 40
im.alpha_composite(shirt_s, P(sx, sy))

PF = font('fraunces', 900, 64)
QF = font('manrope', 600, 34)
px = sx + sh_w + 36
text((px, PY + 30), 'Or skip', PF, INK)
text((px, PY + 100), 'midnight', PF, INK)
text((px, PY + 186), 'Elder emo ritual:', QF, RED_D)
text((px, PY + 226), 'asleep by 9.', QF, RED_D)

# logo + wordmark, foot right under the payoff
logo = Image.open('assets/hh-monogram-white-140.png').convert('RGBA')
lg = logo.resize((round(46 * S), round(46 * S)), Image.LANCZOS)
la = np.asarray(lg).copy()
la[..., 0], la[..., 1], la[..., 2] = INK
lg = Image.fromarray(la)
LYc = H - 56
im.alpha_composite(lg, P(px, LYc - 23))
text((px + 58, LYc), 'Hex & Hollow', font('manrope', 800, 32), INK, anchor='lm')

out = im.resize((W, H), Image.LANCZOS).convert('RGB')
out.save(os.environ.get('PIN_OUT', 'pins/2026-12-16-make-next-year-behave-v2.jpg'), quality=82, optimize=True)
print('FIELD', FIELD, 'CREAM', CREAM, 'RED', RED, 'SHIRT', SHIRT, 'route bottom', ROUTE_BOTTOM, 'PY', PY)
