# Hex & Hollow pin, 2026-12-22 (v2: molasses label clear of the arc, logo beside the headline, 32 px labels): Slow as molasses? Try 35 mph.
# Topic: the Great Molasses Flood, Boston's North End, January 15, 1919. A 50-foot Purity Distilling
# tank burst; 2.3 million gallons moved at about 35 mph; 21 killed, about 150 hurt (boston.gov,
# "100 years ago today, molasses crashes through Boston's North End"; Wikipedia, Great Molasses Flood).
# It thickened as it cooled in the January air, which made rescue harder (Popular Science, 2016
# Harvard study). Usain Bolt's top measured speed: 44.72 km/h, 27.8 mph, 2009 World Championships
# 100 m, between 60 and 80 m (Wikipedia, Footspeed).
# Product: 4611544912 Elder Emo Still Ready for the Pit mug (lifestyle photo, full bleed across the
# bottom, hard top edge, photos/4611544912-3.jpg). Skeleton: type-led top on a molasses-brown field, drawn half-dial
# speedometer (0 to 50 mph) with Bolt's tick and the molasses needle, photo bottom. 1000 x 1500.
import os
import math
import colorsys
import numpy as np
from PIL import Image, ImageDraw, ImageFont

W, H, M = 1000, 1500, 64


def font(name, size):
    return ImageFont.truetype(f'assets/fonts/{name}-normal.woff', size)


photo = Image.open('photos/4611544912-3.jpg').convert('RGB')
pa = np.asarray(photo).astype(int)


def med(x0, y0, x1, y1):
    return tuple(int(v) for v in np.median(pa[y0:y1, x0:x1].reshape(-1, 3), 0))


def mix(a, b, t):
    return tuple(int(a[i] * (1 - t) + b[i] * t) for i in range(3))


wood = med(100, 1000, 400, 1150)                   # honey tabletop
FIELD = tuple(int(c * 0.32) for c in wood)         # the same wood, cooked down to molasses
wpx = pa[950:1200, 0:1200].reshape(-1, 3)
sat = wpx.max(1) - wpx.min(1)
AMBER = tuple(int(v) for v in np.median(wpx[sat >= np.percentile(sat, 90)], 0))  # the wood's richest grain
_h, _s, _v = colorsys.rgb_to_hsv(*[c / 255 for c in AMBER])
AMBER = tuple(int(c * 255) for c in colorsys.hsv_to_rgb(_h, min(1, _s * 1.9), min(1, _v * 1.22)))
WALL = med(200, 100, 400, 300)                     # pale window wall
CREAM = mix(mix(WALL, wood, 0.30), (255, 255, 255), 0.35)
red_mask = (pa[..., 0] > 150) & (pa[..., 1] < 90) & (pa[..., 2] < 90)
RED = tuple(int(v) for v in np.median(pa[red_mask], 0))  # the print's red
RED = mix(RED, (255, 255, 255), 0.18)
MUTED = mix(CREAM, FIELD, 0.40)
TRACK = mix(CREAM, FIELD, 0.80)

im = Image.new('RGBA', (W, H), FIELD + (255,))
d = ImageDraw.Draw(im)

# ---- headline: two sentences, both keep their punctuation ----
hf = font('dm-serif-display-latin-400', 108)
y = 58
d.text((M, y), 'Slow as molasses?', font=hf, fill=CREAM)
y += 122
d.text((M, y), 'Try 35 mph.', font=hf, fill=AMBER)
y += 122

# ---- subline ----
sf = font('dm-sans-latin-400', 34)
y += 30
for line in ['Boston, January 15, 1919: a tank burst and',
             '2.3 million gallons of molasses flooded the',
             'North End. 21 people died.']:
    d.text((M, y), line, font=sf, fill=CREAM)
    y += 46
sub_bottom = y

# ---- drawn half-dial speedometer, 0 to 50 mph ----
VMAX = 50
cx, cy, r = 400, 930, 330
SS = 3
dial = Image.new('RGBA', (W * SS, H * SS), (0, 0, 0, 0))
dd = ImageDraw.Draw(dial)


def ang(v):
    return math.pi * (1 - v / VMAX)


def pt(v, rad):
    a = ang(v)
    return (cx + rad * math.cos(a), cy - rad * math.sin(a))


S = lambda p: (p[0] * SS, p[1] * SS)
bw = 32
box = [(cx - r) * SS, (cy - r) * SS, (cx + r) * SS, (cy + r) * SS]
dd.arc(box, 180, 360, fill=TRACK + (255,), width=bw * SS)
dd.arc(box, 180, 180 + round(180 * 35 / VMAX), fill=AMBER + (255,), width=bw * SS)
for v in range(10, VMAX, 10):
    dd.line([S(pt(v, r - bw - 8)), S(pt(v, r - bw - 34))], fill=MUTED + (255,), width=4 * SS)
# Bolt's tick: a cream bar across the track
dd.line([S(pt(27.8, r + 14)), S(pt(27.8, r - bw - 14))], fill=CREAM + (255,), width=8 * SS)
# needle to 35 in print red
tip = pt(35, r - bw - 44)
a = ang(35)
nx, ny = math.cos(a + math.pi / 2), -math.sin(a + math.pi / 2)
bwid = 15
dd.polygon([S(tip), S((cx + nx * bwid, cy + ny * bwid)), S((cx - nx * bwid, cy - ny * bwid))], fill=RED + (255,))
hub = 24
dd.ellipse([(cx - hub) * SS, (cy - hub) * SS, (cx + hub) * SS, (cy + hub) * SS], fill=RED + (255,))
dial = dial.resize((W, H), Image.LANCZOS)
im.alpha_composite(dial)
d = ImageDraw.Draw(im)

tf = font('dm-sans-latin-500', 32)
for v in range(0, VMAX + 1, 10):
    x, yy = pt(v, r - bw - 66)
    if v == 0:
        d.text((x - 6, cy), '0', font=tf, fill=MUTED, anchor='ls')
    elif v == VMAX:
        d.text((x + 6, cy), '50 mph', font=tf, fill=MUTED, anchor='rs')
    else:
        d.text((x, yy), str(v), font=tf, fill=MUTED, anchor='mm')

lf = font('dm-sans-latin-700', 32)
bf = font('dm-sans-latin-400', 32)
bp = pt(27.8, r + 24)
d.text((bp[0] - 42, bp[1]), 'Usain Bolt’s top speed, 27.8 mph', font=bf, fill=CREAM, anchor='md')
MX = 668
d.text((MX, 618), 'The molasses,', font=lf, fill=AMBER, anchor='ls')
d.text((MX, 660), 'about 35 mph', font=lf, fill=AMBER, anchor='ls')

# ---- logo, right margin beside the headline's second line ----
logo = Image.open('assets/hh-monogram-white-140.png').convert('RGBA')
lh = 40
logo = logo.resize((int(logo.width * lh / logo.height), lh), Image.LANCZOS)
la = np.asarray(logo).copy()
la[..., 0], la[..., 1], la[..., 2] = MUTED
logo = Image.fromarray(la, 'RGBA')
wf = font('dm-sans-latin-500', 32)
wm = 'Hex & Hollow'
tw = d.textlength(wm, font=wf)
lx = W - M - tw - 12 - logo.width
ly = 180 + 108 - 30 - lh  # sits on the right margin, level with the foot of 'Try 35 mph.'
im.alpha_composite(logo, (int(lx), ly))
d.text((lx + logo.width + 12, ly + lh // 2), wm, font=wf, fill=MUTED, anchor='lm')

# ---- photo full bleed across the bottom, hard top edge ----
src_top = 400
band_top = H - int((1010 - src_top) * W / photo.width)
scale = W / photo.width
ph = photo.resize((W, int(photo.height * scale)), Image.LANCZOS)
band = ph.crop((0, int(src_top * scale), W, int(src_top * scale) + (H - band_top)))
im.paste(band, (0, band_top))

out = os.environ.get('PIN_OUT', 'pins/2026-12-22-molasses-hit-35-mph-v2.jpg')
os.makedirs(os.path.dirname(out) or '.', exist_ok=True)
im.convert('RGB').save(out, 'JPEG', quality=82, optimize=True)
print('sub_bottom', sub_bottom, 'band_top', band_top, 'size', os.path.getsize(out), FIELD, CREAM, AMBER, RED)
