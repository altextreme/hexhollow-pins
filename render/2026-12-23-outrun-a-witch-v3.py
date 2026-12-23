# Hex & Hollow pin, 2026-12-23 (v3: subline claim softened, bridge bleeds off the left edge, tumbler on the margin, larger payoff): Outrun a witch? Find a river.
# Topic: the escape in Robert Burns' Tam o' Shanter (written 1790, published 1791), a Burns Night
# favourite (Burns Night is January 25, Burns' birthday). Tam rides home from Ayr on market night on
# his grey mare Meg (Maggie); at Alloway's auld haunted kirk he sees witches dancing while auld Nick,
# "in shape o' beast; A towzie tyke, black, grim, and large", plays the pipes; he roars "Weel done,
# Cutty-sark!" at Nannie in her short shift and "in an instant all was dark"; Meg makes "the key-stane
# of the brig" because "A running stream they dare na cross", but Nannie "claught her by the rump, And
# left poor Maggie scarce a stump." Sources: the poem text (Scottish Poetry Library); Royal Museums
# Greenwich, What does 'Cutty Sark' mean? and Cutty Sark's figurehead Nannie.
# Product: 4587517884 Witchy Black Cat tumbler 22oz (clean cutout of the white mockup,
# photos/4587517884-5.jpg). Skeleton: type-led headline top on an ochre field sampled from the print's
# gold, drawn route map down the left (dashed road, 4 numbered stops, labels right of it), tumbler
# cutout standing right, full-width drawn river with a bridge arch where the road ends, payoff below
# the river, logo bottom right. 1000 x 1500, no link.
import os
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter

W, H, M = 1000, 1500, 64
SS = 2


def font(name, size):
    return ImageFont.truetype(f'assets/fonts/{name}-normal.woff', size)


def mix(a, b, t):
    return tuple(int(a[i] * (1 - t) + b[i] * t) for i in range(3))


src = Image.open('photos/4587517884-5.jpg').convert('RGB')
pa = np.asarray(src).astype(int)
art = pa[720:1450, 760:1300].reshape(-1, 3)
sat = art.max(1) - art.min(1)
val = art.max(1)
GOLD = tuple(int(v) for v in np.median(art[(sat > 70) & (val > 150)], 0))      # the print's gold
grn = art[(art[:, 1] > art[:, 0] + 3) & (art[:, 1] > art[:, 2] + 8) & (val < 150) & (val > 40)]
GREEN = tuple(int(v) for v in np.median(grn, 0))                                 # the print's night green
BODY = tuple(int(v) for v in np.median(pa[900:1000, 740:770].reshape(-1, 3), 0)) # tumbler black

FIELD = mix(GOLD, (150, 100, 40), 0.12)        # the gold, a touch deeper so the black and cream hold
INK = mix(BODY, (20, 16, 10), 0.3) if max(BODY) < 80 else (26, 23, 18)
DEEP = mix(GREEN, (0, 0, 0), 0.05)
LIGHT = mix(FIELD, (255, 246, 226), 0.55)      # pale gold for the river ripples

# ---- product cutout: flood the white background from the edges, choke the matte ----
mask = (pa.min(2) < 236).astype(np.uint8) * 255
m = Image.fromarray(mask, 'L')
# fill interior holes (light rim highlights) by flood-filling the background from a corner
bg = m.copy()
ImageDraw.floodfill(bg, (0, 0), 128, thresh=10)
bga = np.asarray(bg)
solid = np.where(bga == 128, 0, 255).astype(np.uint8)
m = Image.fromarray(solid, 'L').filter(ImageFilter.MinFilter(7)).filter(ImageFilter.GaussianBlur(1.2))
dark = np.where(pa.max(2) < 90)
y_bot = int(dark[0].max()) + 2
x_l, x_r = int(dark[1].min()) - 2, int(dark[1].max()) + 3
solid[y_bot:, :] = 0
solid[:, :x_l] = 0
solid[:, x_r:] = 0
# the mockup's floor shadow hugs the base: below the body's straight sides keep only the black body
base0 = y_bot - 150
low = solid[base0:y_bot]
solid[base0:y_bot] = np.where(pa[base0:y_bot].max(2) < 140, low, 0).astype(np.uint8)
m = Image.fromarray(solid, 'L').filter(ImageFilter.MinFilter(7)).filter(ImageFilter.GaussianBlur(1.2))
box = Image.fromarray(solid).getbbox()
cut = src.copy()
cut.putalpha(m)
cut = cut.crop(box)

im = Image.new('RGB', (W * SS, H * SS), FIELD)
d = ImageDraw.Draw(im)


def S(v):
    return int(round(v * SS))


def text(xy, s, f, fill, anchor='la'):
    d.text((S(xy[0]), S(xy[1])), s, font=f, fill=fill, anchor=anchor)


# ---- headline: two sentences, both keep their marks ----
hf = font('pirata-one-latin-400', 156 * SS)
text((M - 4, 40), 'Outrun a witch?', hf, INK)
text((M - 4, 200), 'Find a river.', hf, DEEP)

sf = font('archivo-latin-400', 34 * SS)
y = 400
for line in ['The getaway in Robert Burns’ poem Tam o’ Shanter,',
             'a Burns Night favorite. Burns Night is January 25.']:
    text((M, y), line, sf, INK)
    y += 46

# ---- route map ----
stops = [
    ('Ayr, market night', ['Tam rides home late and', 'drunk on Meg, his grey mare.']),
    ('Alloway’s haunted kirk', ['Witches dance. The Devil, as', 'a big black dog, plays pipes.']),
    ('“Weel done, Cutty-sark!”', ['Tam cheers Nannie, a witch in', 'a short shift. Lights out. Run.']),
    ('The Brig o’ Doon', ['Witches dare not cross running', 'water. Meg makes the keystone.']),
]
RX = 96                      # road centre x
top, step = 566, 150
ys = [top + i * step for i in range(4)]
RIVER_Y = 1158                # river band top
# winding dashed road from above stop 1 down to the bridge
pts = []
for t in np.linspace(0, 1, 600):
    yy = (ys[0] - 20) + t * (RIVER_Y - 22 - (ys[0] - 20))
    xx = RX + 26 * np.sin((yy - ys[0]) / step * np.pi)
    pts.append((xx, yy))
dash, cur, acc, on = [], [pts[0]], 0.0, True
for (x0, y0), (x1, y1) in zip(pts, pts[1:]):
    acc += ((x1 - x0) ** 2 + (y1 - y0) ** 2) ** 0.5
    if on:
        cur.append((x1, y1))
    if acc > (16 if on else 11):
        acc = 0.0
        if on:
            dash.append(cur)
        on = not on
        cur = [(x1, y1)]
if on and len(cur) > 1:
    dash.append(cur)
for dsh in dash:
    d.line([(S(x), S(y)) for x, y in dsh], fill=DEEP, width=S(6), joint='curve')

nf = font('archivo-latin-800', 32 * SS)
tf = font('archivo-latin-800', 34 * SS)
bf = font('archivo-latin-400', 30 * SS)
for i, (yy, (title, body)) in enumerate(zip(ys, stops)):
    cx = RX + 26 * np.sin((yy - ys[0]) / step * np.pi)
    r = 30
    d.ellipse([S(cx - r), S(yy - r), S(cx + r), S(yy + r)], fill=INK if i < 3 else DEEP)
    text((cx, yy + 1), str(i + 1), nf, FIELD, 'mm')
    tx = 176
    text((tx, yy - 26), title, tf, INK)
    by = yy + 18
    for ln in body:
        text((tx, by), ln, bf, INK)
        by += 38

# ---- river, full width, with the bridge where the road ends ----
RIVER_H = 80
d.rectangle([0, S(RIVER_Y), W * SS, S(RIVER_Y + RIVER_H)], fill=DEEP)
for k, wy in enumerate([RIVER_Y + 24, RIVER_Y + 52]):
    wave = []
    for x in range(-20, W + 20, 4):
        wave.append((S(x), S(wy + 7 * np.sin((x + k * 40) / 34))))
    d.line(wave, fill=LIGHT, width=S(4))
# bridge: a single stone arch in elevation where the road meets the river
bx0, bx1 = RX - 100, RX + 100
crown = RIVER_Y - 34
hump = [(S(bx0), S(RIVER_Y + RIVER_H))]
for t in np.linspace(0, 1, 60):
    x = bx0 + t * (bx1 - bx0)
    yv = RIVER_Y + 4 - (RIVER_Y + 4 - crown) * np.sin(t * np.pi) ** 0.8
    hump.append((S(x), S(yv)))
hump.append((S(bx1), S(RIVER_Y + RIVER_H)))
d.polygon(hump, fill=INK)
oy0 = RIVER_Y + 8
oh = RIVER_H - 8
ox0, ox1 = bx0 + 34, bx1 - 34
d.chord([S(ox0), S(oy0), S(ox1), S(oy0 + 2 * oh)], 180, 360, fill=DEEP)
wave = []
for x in range(ox0 + 4, ox1 - 2, 4):
    wave.append((S(x), S(RIVER_Y + 54 + 6 * np.sin(x / 34))))
d.line(wave, fill=LIGHT, width=S(4))
# keystone at the crown, picked out in the print's gold
kx, ky = RX, oy0 + 2
d.polygon([(S(kx - 12), S(crown + 8)), (S(kx + 12), S(crown + 8)), (S(kx + 9), S(ky + 2)), (S(kx - 9), S(ky + 2))],
          fill=GOLD)

# ---- product: tumbler stands right, on the safe side ----
TH = 560
tw = int(cut.width * TH / cut.height)
tc = cut.resize((tw * SS, TH * SS), Image.LANCZOS)
tx0 = W - M - tw
ty0 = RIVER_Y - 30 - TH
im.paste(tc, (S(tx0), S(ty0)), tc)

# ---- payoff under the river ----
py = RIVER_Y + RIVER_H + 30
pf = font('pirata-one-latin-400', 92 * SS)
text((M, py), 'Meg made it. Her tail didn’t.', pf, INK)
cf = font('archivo-latin-400', 32 * SS)
text((M, H - M - 34), 'Nannie grabbed it at the keystone.', cf, INK)

# ---- logo bottom right ----
logo = Image.open('assets/hh-monogram-white-140.png').convert('RGBA')
lh = 46
lw = int(logo.width * lh / logo.height)
lg = logo.resize((lw * SS, lh * SS), Image.LANCZOS)
tint = Image.new('RGBA', lg.size, INK + (255,))
tint.putalpha(lg.getchannel('A'))
wf = font('archivo-latin-600', 30 * SS)
word = 'Hex & Hollow'
ww = d.textlength(word, font=wf) / SS
lx = W - M - ww - 12 - lw
ly = H - M - lh + 4
im.paste(tint, (S(lx), S(ly)), tint)
text((lx + lw + 12, ly + lh / 2), word, wf, INK, 'lm')

out = im.resize((W, H), Image.LANCZOS)
out.save(os.environ.get('PIN_OUT', 'out.jpg'), 'JPEG', quality=84, optimize=True, progressive=True)
