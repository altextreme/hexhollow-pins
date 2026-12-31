"""Vinegar valentines: by the mid-1800s, insult cards were about half of U.S. valentine sales (Ruth Webb Lee, cited by
Smithsonian Magazine; Atlas Obscura: an 1847 New York publisher's sales split evenly). The heart is the chart: one half
lace, one half studs. Palette sampled from the frog print on the mug (frog green, crown pink, label bone, mug black)."""
import os
import numpy as np
from PIL import Image, ImageDraw, ImageFont

W, H, M, S = 1000, 1500, 64, 3
F = 'assets/fonts/'
def disp(s): return ImageFont.truetype(F + 'zilla-slab-latin-700-normal.woff', s)
def body(s, w=600): return ImageFont.truetype(F + f'archivo-narrow-latin-{w}-normal.woff', s)

# ---------- palette, from the print ----------
src = Image.open('photos/4611527807-1.jpg').convert('RGB')
p = np.asarray(src).astype(int)[480:840, 520:820].reshape(-1, 3); r, g, b = p.T
green = np.median(p[(g > r + 8) & (g > 130) & (b < 80)], axis=0)
pink = np.median(p[(r > 160) & (g < 110) & (b > 90) & (r > b + 20)], axis=0)
bone = np.median(p[(r > 200) & (g > 190) & (b > 170)], axis=0)
mul = lambda c, k: tuple(int(np.clip(v * k, 0, 255)) for v in c)
GREEN, PINK, BONE, INK = mul(green, 1.04), mul(pink, 1.12), mul(bone, 1.04), (20, 14, 12)
print('used', *('#%02x%02x%02x' % c for c in (GREEN, PINK, BONE, INK)))

# ---------- heart, right half as beziers; left half mirrors it ----------
CX = 500
def bez(p0, p1, p2, p3, n=400):
    t = np.linspace(0, 1, n)[:, None]
    p0, p1, p2, p3 = map(np.array, (p0, p1, p2, p3))
    return (1-t)**3*p0 + 3*(1-t)**2*t*p1 + 3*(1-t)*t*t*p2 + t**3*p3
right = np.vstack([bez((500, 158), (552, 84), (640, 66), (722, 66)),
                   bez((722, 66), (850, 66), (908, 172), (908, 300)),
                   bez((908, 300), (908, 500), (690, 640), (500, 836))])
left = right * [-1, 1] + [2 * CX, 0]

big = Image.new('RGB', (W * S, H * S), GREEN); d = ImageDraw.Draw(big)
def poly(pts, fill): d.polygon([(x * S, y * S) for x, y in pts], fill=fill)
def dot(x, y, rad, fill): d.ellipse([(x-rad)*S, (y-rad)*S, (x+rad)*S, (y+rad)*S], fill=fill)
def along(pts, n, a, z):
    seg = np.hypot(*np.diff(pts, axis=0).T); s = np.r_[0, seg.cumsum()]; L = s[-1]
    for q in np.linspace(L * a, L * z, n):
        i = min(np.searchsorted(s, q), len(pts) - 2); i = max(i, 1)
        t = pts[i + 1] - pts[i - 1]; t = t / np.hypot(*t)
        yield pts[i], t
# lace on the sweet half
for c, t in along(left, 31, .02, .965): dot(*c, 25, BONE)
for c, t in along(left, 31, .02, .965):
    n = np.array([-t[1], t[0]]); n = n if (n @ (c - [330, 330])) > 0 else -n
    dot(*(c + n * 11), 6, GREEN)
# studs on the vinegar half
for c, t in along(right, 23, .035, .955):
    n = np.array([-t[1], t[0]]); n = n if (n @ (c - [670, 330])) > 0 else -n
    poly([c - t * 15 - n * 4, c + n * 27, c + t * 15 - n * 4], BONE)
    poly([c + t * 1 - n * 4, c + n * 27, c + t * 15 - n * 4], tuple(int(v * .72) for v in BONE))
poly(left, PINK); poly(right, INK)
im = big.resize((W, H), Image.LANCZOS)

# ---------- headline: every line breaks cleanly at the split, ink on the sweet half, bone on the vinegar half ----------
def text(x, y, s, f, fill, anchor='ls'): ImageDraw.Draw(im).text((x, y), s, font=f, fill=fill, anchor=anchor)

hf = disp(102)
for y, l, r_, gap in [(282, 'Half', 'of all', 9), (380, 'valentin', 'es were', 4), (478, 'hate', 'mail', 9)]:
    lb = hf.getbbox(l, anchor='ls')[2]; rb = hf.getbbox(r_, anchor='ls')[0]
    text(CX - gap - lb, y, l, hf, INK); text(CX + gap - rb, y, r_, hf, BONE)
text(CX - 26, 584, 'Sweet', body(44, 700), INK, 'rs')
text(CX + 26, 584, 'Vinegar', body(44, 700), BONE)

# ---------- captions in the two corners beside the tip ----------
for i, l in enumerate(['By the mid-1800s,', 'anonymous insults', 'were about half of', 'U.S. valentine sales.']):
    text(M, 730 + i * 40, l, body(34, 700), INK)
for i, l in enumerate(['A real one:', '“Everyone', 'thinks you an', 'ignorant lout.”']):
    text(704, 730 + i * 40, l, body(34, 700), INK)

# ---------- photo, full bleed across the foot ----------
PY = 904; ph = H - PY
sw = 1130; x0, y0 = 124, 330
im.paste(src.crop((x0, y0, x0 + sw, y0 + round(sw * ph / W))).resize((W, ph), Image.LANCZOS), (0, PY))

# ---------- logo ----------
lg = Image.open('assets/hh-monogram-white-140.png').convert('RGBA'); k = 40 / lg.height
lg = lg.resize((round(lg.width * k), 40), Image.LANCZOS)
f = body(32, 700); ly = 1440; lx = W - M - 12 - lg.width - round(f.getlength('Hex & Hollow'))
# calm the candle glare on the tabletop behind the wordmark: only highlights are pulled down, so no box or fade shows
a = np.asarray(im).astype(float); yy, xx = np.mgrid[0:H, 0:W]
q = np.hypot(np.maximum(np.abs(xx - 836) - 110, 0) / 90, np.maximum(np.abs(yy - 1430) - 30, 0) / 60)
m = np.clip(1 - q, 0, 1); m = (m * m * (3 - 2 * m)) * (yy >= PY) * (xx > 672)
lum = a @ [.2126, .7152, .0722]; cap = 72
new = np.where(lum > 24, 24 + (cap - 24) * (1 - np.exp(-(lum - 24) / (cap - 24))), lum)
a *= (1 + m * (new / np.maximum(lum, 1) - 1))[..., None]
im = Image.fromarray(a.clip(0, 255).astype('uint8'))
im.paste(Image.new('RGB', lg.size, BONE), (lx, ly - 32), lg.getchannel('A'))
text(lx + lg.width + 12, ly, 'Hex & Hollow', f, BONE)

im.save(os.environ['PIN_OUT'], quality=84, optimize=True)
