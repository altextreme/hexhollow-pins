"""Cappuccino is named for the Capuchins, whose brown robes it matched (Merriam-Webster). The Capuchin crypt in Rome holds
the bones of about 3,700 friars (AP, Dec 31 2026), worked into clocks, arches and chandeliers (Turismo Roma).
Field is the drink: a foam layer on top, coffee below. The two printed sides of the mug sit where the candles would go.
Palette sampled from the lifestyle photo and the print: chocolate wafer brown, macaron cream, mug black, moon red."""
import os
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter

W, H, M, S = 1000, 1500, 64, 3
F = 'assets/fonts/'
def disp(s): return ImageFont.truetype(F + 'gloock-latin-400-normal.woff', s)
def body(s, w=500): return ImageFont.truetype(F + f'dm-sans-latin-{w}-normal.woff', s)

# ---------- palette ----------
ph = np.asarray(Image.open('photos/4588006310-1.jpg').convert('RGB')).astype(float)
med = lambda x0, y0, x1, y1: np.median(ph[y0:y1, x0:x1].reshape(-1, 3), axis=0)
mul = lambda c, k: tuple(int(np.clip(v * k, 0, 255)) for v in c)
FOAM = mul(med(450, 1290, 600, 1380), 1.0)
COFFEE = mul(med(700, 1370, 790, 1385), 1.85)
SHADE = mul(med(700, 1370, 790, 1385), 1.3)
pr = np.asarray(Image.open('photos/4588006310-4.jpg').convert('RGB')).astype(int).reshape(-1, 3)
RED = mul(np.median(pr[(pr[:, 0] > 170) & (pr[:, 1] < 60)], axis=0), 1.0)
INK = (22, 14, 10)
print('used', *('#%02x%02x%02x' % c for c in (FOAM, COFFEE, SHADE, RED)))

big = Image.new('RGB', (W * S, H * S), COFFEE); d = ImageDraw.Draw(big)
def dot(x, y, r, f, ry=None):
    ry = ry or r; d.ellipse([(x-r)*S, (y-ry)*S, (x+r)*S, (y+ry)*S], fill=f)
def poly(p, f): d.polygon([(x*S, y*S) for x, y in p], fill=f)
def stroke(p, w, f):
    d.line([(x*S, y*S) for x, y in p], fill=f, width=int(w*S), joint='curve')
    for x, y in (p[0], p[-1]): dot(x, y, w/2, f)
def bez(a, b, c, e, n=80):
    t = np.linspace(0, 1, n)[:, None]; a, b, c, e = map(np.array, (a, b, c, e))
    return (1-t)**3*a + 3*(1-t)**2*t*b + 3*(1-t)*t*t*c + t**3*e

# ---------- foam ----------
EDGE = 496
d.rectangle([0, 0, W*S, EDGE*S], fill=FOAM)
rng = np.random.default_rng(4); x = -10
while x < W + 40:
    r = rng.uniform(24, 46); dot(x, EDGE - 8, r, FOAM, r * .78); x += r * 1.35

# ---------- bones ----------
def bone(a, b, w, f=FOAM, k=1.0):
    a, b = np.array(a, float), np.array(b, float); u = (b - a) / np.hypot(*(b - a)); n = np.array([-u[1], u[0]])
    r = w * .72 * k
    poly([a + n*w*.62, a*.5 + b*.5 + n*w*.40, b + n*w*.62, b - n*w*.62, a*.5 + b*.5 - n*w*.40, a - n*w*.62], f)
    for p, sgn in ((a, -1), (b, 1)):
        for q in (1, -1): dot(*(p + n*q*r*.72 + u*sgn*r*.25), r, f)
def vertebra(x, y, w, f=FOAM):
    d.rounded_rectangle([(x-w*.30)*S, (y-9)*S, (x+w*.30)*S, (y+9)*S], radius=6*S, fill=f)
    poly([(x-w*.5, y-5), (x+w*.5, y-5), (x+w*.34, y+6), (x-w*.34, y+6)], f)
    dot(x-w*.5, y-2, 5, f); dot(x+w*.5, y-2, 5, f)

CX, HUB = 500, 1086
for i, y in enumerate(range(528, 566, 24)): vertebra(CX, y, 50)          # spine, foam to skull
for i, y in enumerate(range(742, HUB - 50, 25)): vertebra(CX, y, 52 + i * 1.6)

# skull
sy = 636
dot(CX, sy - 14, 70, FOAM, 64)
d.rounded_rectangle([(CX-40)*S, (sy+18)*S, (CX+40)*S, (sy+84)*S], radius=14*S, fill=FOAM)
poly([(CX-62, sy+8), (CX+62, sy+8), (CX+44, sy+48), (CX-44, sy+48)], FOAM)
for s in (1, -1): dot(CX + s*28, sy + 2, 20, INK, 18)
poly([(CX, sy+22), (CX-9, sy+42), (CX+9, sy+42)], INK)
for t in range(-2, 3): stroke([(CX + t*14, sy+60), (CX + t*14, sy+76)], 4, INK)

# ---------- arms, trays, pendants ----------
BX = (286, 714); TRAY = 1046
for bx in BX:
    s = -1 if bx < CX else 1
    bone((CX + s*44, HUB + 22), (bx + s*128, TRAY + 34), 25)             # femur arm
    d.rounded_rectangle([(bx-138)*S, (TRAY-8)*S, (bx+138)*S, (TRAY+10)*S], radius=9*S, fill=FOAM)
    for j, off in enumerate((-96, -32, 32, 96)):
        L = (36, 52, 52, 36)[j]
        xx = bx + off
        # hangs from the arm
        top = np.interp(abs(xx - CX), [44, abs(bx - CX) + 128], [HUB + 22, TRAY + 34]) + 10
        stroke([(xx, top), (xx, top + 22)], 4, FOAM)
        bone((xx, top + 30), (xx, top + 30 + L), 11)
# hub: pelvis
for s in (1, -1):
    poly([(x_, y_) for x_, y_ in np.vstack([bez((CX, HUB-22), (CX+s*30, HUB-70), (CX+s*92, HUB-62), (CX+s*84, HUB-14)),
                                            bez((CX+s*84, HUB-14), (CX+s*78, HUB+30), (CX+s*40, HUB+66), (CX, HUB+58))])], FOAM)
    dot(CX + s*25, HUB + 30, 11, COFFEE, 13)
poly([(CX-20, HUB-22), (CX+20, HUB-22), (CX, HUB+26)], SHADE)
stroke([(CX, HUB+58), (CX, HUB+84)], 4, FOAM)
bone((CX, HUB+94), (CX, HUB+146), 13)

im = big.resize((W, H), Image.LANCZOS)

# ---------- mugs: the two printed sides, cut from the white mockups ----------
def cut(n):
    src = Image.open(f'photos/4588006310-{n}.jpg').convert('RGB')
    g = src.convert('L').point(lambda v: 0 if v < 185 else 255)
    SEEDS = [(2, 2), (2045, 2), (2, 2045), (2045, 2045), (1024, 100), (2, 1024), (2045, 1024), (1024, 1900)]
    SEEDS += [(430, 1000), (1560, 1000)] if n == 3 else [(1600, 1000), (480, 1000)]
    m = g.copy()
    for p in SEEDS:
        if m.getpixel(p) == 255: ImageDraw.floodfill(m, p, 128)
    a = m.point(lambda v: 0 if v == 128 else 255).filter(ImageFilter.MinFilter(7)).filter(ImageFilter.GaussianBlur(1.6))
    o = src.convert('RGBA'); o.putalpha(a); return o
K = .2625 * 1.03
for n, bx, mid in ((3, BX[0], 1172), (4, BX[1], 848)):                   # mid = body center in the mockup
    o = cut(n); o = o.resize((round(2048*K),) * 2, Image.LANCZOS)
    im.paste(o, (round(bx - mid*K), round(TRAY - 1704*K) - 2), o)

# steam, where the flames would be
st = Image.new('L', (W*S, H*S), 0); ds = ImageDraw.Draw(st)
for bx in BX:
    for off, top, sg in ((-46, 560, 1), (6, 540, -1), (56, 572, 1)):
        p = bez((bx+off, 672), (bx+off+30*sg, 640), (bx+off-34*sg, 606), (bx+off+4*sg, top))
        for i, (x_, y_) in enumerate(p):
            r = 5.5 * np.sin(np.pi * (.12 + .86 * i / len(p))) + .8
            ds.ellipse([(x_-r)*S, (y_-r)*S, (x_+r)*S, (y_+r)*S], fill=255)
im.paste(FOAM, (0, 0), st.resize((W, H), Image.LANCZOS))

# ---------- type ----------
d = ImageDraw.Draw(im)
for i, l in enumerate(['Cappuccino', 'is named after', 'the friars with', 'bone chandeliers']):
    d.text((M - 5, 146 + i * 101), l, font=disp(110), fill=INK, anchor='ls')
Y, LH = 1290, 40
for x0, head, rows in ((M, 'The name', ['Milky coffee matched the', 'Capuchins’ brown robes.']),
                       (530, 'The decor', ['Bones of about 3,700 friars', 'fill their crypt in Rome.'])):
    d.text((x0, Y), head, font=body(36, 700), fill=FOAM, anchor='ls')
    for i, r in enumerate(rows): d.text((x0, Y + LH * (i + 1) + 4), r, font=body(33), fill=FOAM, anchor='ls')
mono = Image.open('assets/hh-monogram-white-140.png').convert('RGBA')
mh = 34; mono = mono.resize((round(mono.width * mh / mono.height), mh), Image.LANCZOS)
t = Image.new('RGBA', mono.size, FOAM + (255,)); t.putalpha(mono.split()[3])
im.paste(t, (M, 1416), t)
d.text((M + mono.width + 12, 1433), 'Hex & Hollow', font=body(30), fill=FOAM, anchor='lm')
d.text((530, 1433), 'One mug, two sides', font=body(30), fill=FOAM, anchor='lm')
im.save(os.environ['PIN_OUT'], quality=84, optimize=True)
