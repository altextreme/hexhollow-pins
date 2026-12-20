# Hex & Hollow pin, 2026-12-20: how to wassail an apple tree, for Old Twelfth Night (January 17).
# Topic: English orchard wassailing. On Twelfth Night or Old Twelfth Night ("Old Twelvey", 17 January), people make a
# racket, banging pots and firing shotguns into the branches to scare off evil spirits that would spoil the apple
# crop, put wassail-soaked toast in the branches (for the robins) and pour cider over the roots. "Wassail" comes from
# the Old English "was hal", meaning "be well".
# Sources: English Folk Dance and Song Society, Wassailing Apple Trees; Historic UK, Wassailing; Wikipedia, Apple Wassail
# (Whimple, Devon and Carhampton, Somerset both wassail on 17 January).
# Product: listing 4587785543, The Botanist's Last Bloom luna moth and dahlia mug (clean cutout of the white mockup,
# photos/4587785543-2.jpg). Link pin. No icons from the bank: the tree, bursts and markers are drawn.
import os
import random
import math
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter

W, H = 1000, 1500
M = 64
F = 'assets/fonts/'


def font(name, size):
    return ImageFont.truetype(F + name + '-normal.woff', size)


# ---- product cutout and palette from the mug print ----
src = Image.open('photos/4587785543-2.jpg').convert('RGB')
a = np.asarray(src).astype(int)
r, g, b = a[..., 0], a[..., 1], a[..., 2]
lum = a.mean(2)


def med(m, fb):
    return tuple(int(v) for v in np.median(a[m], axis=0)) if m.sum() > 500 else fb


LEAF = med((g > r + 4) & (g >= b) & (lum < 120) & (lum > 30), (52, 62, 46))
WINE = med((r > g + 40) & (r > b + 20) & (lum < 120), (99, 47, 50))
GOLD = med((r > 140) & (g > 100) & (b < 90) & (r - b > 70), (155, 118, 77))
MUGW = med((lum > 228) & (lum < 247) & (abs(r - b) < 6), (236, 234, 230))

# leaf green from the print, kept clearly green: raise its own green lead over red and blue
FIELD = (int(LEAF[0] * 0.95), int(LEAF[1] * 1.32), int(LEAF[2] * 1.08))
INK = tuple(min(255, int(v * 0.97)) for v in MUGW)            # the mug's warm white
MUTED = tuple(int(INK[i] * 0.78 + FIELD[i] * 0.22) for i in range(3))
GOLDL = tuple(min(255, int(v * 1.32)) for v in GOLD)          # urn gold, lifted for type on the dark field
BARK = tuple(int(GOLD[i] * 0.62 + FIELD[i] * 0.38) for i in range(3))
REDL = tuple(min(255, int(v * 1.55)) for v in WINE)            # dahlia red, lifted for markers
print('palette', LEAF, FIELD, WINE, REDL, GOLD, GOLDL, MUGW)

im = Image.new('RGBA', (W, H), FIELD + (255,))
d = ImageDraw.Draw(im)

# ---- hook (top third) ----
eb = font('dm-sans-latin-700', 30)
x = M
for ch in 'OLD TWELFTH NIGHT, JANUARY 17':
    d.text((x, 64), ch, font=eb, fill=GOLDL)
    x += d.textlength(ch, font=eb) + 3
hf = font('gloock-latin-400', 132)
y = 108
for t in ['How to wake', 'an apple tree']:
    d.text((M - 4, y), t, font=hf, fill=INK)
    y += 140
sf = font('dm-sans-latin-400', 34)
y += 14
for t in ['An English orchard ritual for a good crop,', 'still kept in Devon and Somerset.']:
    d.text((M, y), t, font=sf, fill=MUTED)
    y += 46
HOOK_END = y

# ---- the tree (drawn, bare for January), built on its own canvas then fitted to its column ----
rnd = random.Random(17)
TX, GROUND = 770, 1092
layer = Image.new('RGBA', (1400, 1200), (0, 0, 0, 0))
ld = ImageDraw.Draw(layer)


def seg(x0, y0, x1, y1, w0, w1, col):
    n = max(2, int(math.hypot(x1 - x0, y1 - y0) / 3))
    for i in range(n + 1):
        t = i / n
        xx, yy = x0 + (x1 - x0) * t, y0 + (y1 - y0) * t
        rr = (w0 + (w1 - w0) * t) / 2
        ld.ellipse([xx - rr, yy - rr, xx + rr, yy + rr], fill=col)


def branch(x0, y0, ang, length, w, depth):
    x1 = x0 + math.cos(ang) * length
    y1 = y0 - math.sin(ang) * length
    seg(x0, y0, x1, y1, w, w * 0.7, BARK)
    if depth == 0:
        return
    for k in range(2):
        da = rnd.uniform(0.16, 0.32) * (1 if k == 0 else -1)
        branch(x1, y1, ang + da + rnd.uniform(-0.08, 0.08), length * rnd.uniform(0.66, 0.8), w * 0.7, depth - 1)


BX, BY = 700, 1150
seg(BX, BY, BX - 10, 900, 66, 52, BARK)
seg(BX, BY - 40, BX - 10, 880, 50, 46, BARK)
for ang, ln in [(-30, 70), (210, 70)]:
    seg(BX - 4, BY - 10, BX - 4 + math.cos(math.radians(ang)) * ln, BY - 10 - math.sin(math.radians(ang)) * ln * 0.3, 34, 8, BARK)
branch(BX - 10, 900, math.radians(104), 240, 44, 5)
branch(BX - 10, 900, math.radians(76), 240, 44, 5)
branch(BX - 8, 905, math.radians(92), 200, 34, 4)
layer = layer.crop(layer.getbbox())
TW, THH = 380, 440
sc = min(TW / layer.width, THH / layer.height)
layer = layer.resize((int(layer.width * sc), int(layer.height * sc)), Image.LANCZOS)
tree_x = TX - layer.width // 2
tree_y = GROUND - layer.height + 4
im.alpha_composite(layer, (tree_x, tree_y))
d = ImageDraw.Draw(im)
d.line([(560, GROUND + 6), (W - M, GROUND + 6)], fill=BARK, width=3)
bb = (tree_x, tree_y, tree_x + layer.width, tree_y + layer.height)
print('tree bbox', bb, 'scale', round(sc, 3))

# ---- steps, each marker on the part of the tree it acts on ----
nf = font('gloock-latin-400', 40)
tf = font('dm-sans-latin-700', 38)
bf = font('dm-sans-latin-400', 32)


def marker(cx, cy, n):
    R = 30
    d.ellipse([cx - R, cy - R, cx + R, cy + R], fill=REDL)
    w = d.textlength(n, font=nf)
    d.text((cx - w / 2, cy - 27), n, font=nf, fill=INK)


def step(n, title, lines, ty, target):
    tx = M
    d.text((tx, ty), title, font=tf, fill=GOLDL)
    yy = ty + 52
    for t in lines:
        d.text((tx, yy), t, font=bf, fill=INK)
        yy += 42
    # leader from the end of the title to the marker
    tw = d.textlength(title, font=tf)
    ly = ty + 24
    d.line([(tx + tw + 22, ly), (target[0] - 34, ly)], fill=GOLDL, width=3)
    marker(target[0], ly, n)
    return yy


crown_top = bb[1]
# 1: the racket goes above the crown: marker and two bursts sit over the top branches
s1y = 548
step('1', 'Make a racket', ['Bang pots and fire', 'shotguns into the', 'branches to scare off', 'evil spirits.'], s1y, (TX - 40, 0))
for bx in (TX - 40 + 86, TX - 40 + 158):
    cy = s1y + 24
    for k in range(8):
        an = k * math.pi / 4 + math.pi / 8
        d.line([(bx + math.cos(an) * 12, cy + math.sin(an) * 12), (bx + math.cos(an) * 27, cy + math.sin(an) * 27)], fill=GOLDL, width=5)
# 2: toast in the branches, marker on the crown where the limbs fork
s2y = 806
step('2', 'Feed the robins', ['Wedge wassail-soaked', 'toast in the branches.'], s2y, (TX, 0))
# 3: cider at the roots
s3y = GROUND - 30
step('3', 'Water the roots', ['Pour cider over them.'], s3y, (TX, 0))

# ---- payoff: the cup ----
RULE = 1176
d.line([(M, RULE), (W - M, RULE)], fill=BARK, width=2)
mug = src.convert('RGBA')
yy_, xx_ = np.mgrid[0:a.shape[0], 0:a.shape[1]]
L = 526 + (yy_ - 600) * 0.026
Rr = 1518 - (yy_ - 600) * 0.011
u = np.clip((xx_ - 1022) / 496, -1, 1)
mask = (xx_ >= L) & (xx_ <= Rr) & (yy_ >= 441 - 109.5 * np.sqrt(1 - u * u)) & (yy_ <= 1531 + 219 * np.sqrt(1 - u * u))
alpha = Image.fromarray((mask * 255).astype(np.uint8), 'L').filter(ImageFilter.MinFilter(5)).filter(ImageFilter.GaussianBlur(1.0))
mug.putalpha(alpha)
mug = mug.crop(mug.getbbox())
mh = 262
mw = int(mug.width * mh / mug.height)
mug = mug.resize((mw, mh), Image.LANCZOS)
my = RULE + 34
im.alpha_composite(mug, (M, my))
d = ImageDraw.Draw(im)
px = M + mw + 44
marker(px + 30, my + 32, '4')
d.text((px + 80, my + 2), 'Drink to', font=font('gloock-latin-400', 58), fill=INK)
d.text((px, my + 74), 'its health', font=font('gloock-latin-400', 58), fill=INK)
qy = my + 154
for t in ['Wassail is Old English', 'for \u201cbe well.\u201d']:
    d.text((px, qy), t, font=bf, fill=MUTED)
    qy += 42

# logo, bottom right
logo = Image.open('assets/hh-monogram-white-140.png').convert('RGBA')
lh = 44
logo = logo.resize((int(logo.width * lh / logo.height), lh), Image.LANCZOS)
la = np.asarray(logo).copy()
la[..., 0], la[..., 1], la[..., 2] = MUTED
logo = Image.fromarray(la, 'RGBA')
lf = font('dm-sans-latin-500', 30)
ww = d.textlength('Hex & Hollow', font=lf)
lx = W - M - ww - 12 - logo.width
ly = H - M - lh + 6
im.alpha_composite(logo, (int(lx), ly))
d = ImageDraw.Draw(im)
d.text((lx + logo.width + 12, ly + 6), 'Hex & Hollow', font=lf, fill=MUTED)

out = os.environ.get('PIN_OUT', 'pins/2026-12-20-wake-an-apple-tree.jpg')
os.makedirs(os.path.dirname(out) or '.', exist_ok=True)
im.convert('RGB').save(out, 'JPEG', quality=82, optimize=True)
