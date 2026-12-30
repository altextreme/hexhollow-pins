"""Vampires and poppy seeds. Pomeranian lore: the dead man picks up one grain a year (Lysiak, cited in "A grain against
a vampire?", Sprawozdania Archeologiczne). About 3,300 poppy seeds to a gram, about 2.8 g to a teaspoon: about 9,000.
A drawn vampire wears the Gluttony tarot tee. Palette sampled from the print (crown gold, card navy, wing red, cream)."""
import io, os
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter
import resvg_py

W, H, M = 1000, 1500, 64
F = 'assets/fonts/'
def disp(s): return ImageFont.truetype(F + 'bebas-neue-latin-400-normal.woff', s)
def body(s, w=600): return ImageFont.truetype(F + f'archivo-latin-{w}-normal.woff', s)

# ---------- palette, from the print ----------
src = Image.open('photos/4638913728-1.jpg').convert('RGB'); a = np.asarray(src).astype(int)
p = a[660:1230, 838:1218].reshape(-1, 3); r, g, b = p.T
gold = np.median(p[(r > 170) & (g > 125) & (g < 185) & (b < 100)], axis=0)
navy = np.median(p[(b > r + 12) & (b > 25) & (b < 70)], axis=0)
red = np.median(p[(r > 120) & (g < 50) & (b < 65)], axis=0)
cream = np.median(p[(r > 225) & (g > 210) & (b > 185)], axis=0)
mul = lambda c, k: tuple(int(np.clip(v * k, 0, 255)) for v in c)
mix = lambda c, d, t: tuple(int(x * (1 - t) + y * t) for x, y in zip(c, d))
hx = lambda c: '#%02x%02x%02x' % tuple(c)
GOLD, NAVY, RED, CREAM = mul(gold, 1.16), mul(navy, .95), mul(red, 1.02), mul(cream, 1.0)
INK = mul(navy, .72); SHADE = mix(CREAM, NAVY, .2)
print('used', *map(hx, (GOLD, NAVY, RED, CREAM)))

im = Image.new('RGB', (W, H), GOLD)
def svg(inner, S=3):
    s = f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W*S}" height="{H*S}">{inner}</svg>'
    o = Image.open(io.BytesIO(bytes(resvg_py.svg_to_bytes(svg_string=s, width=W*S, height=H*S)))).convert('RGBA')
    o = o.resize((W, H), Image.LANCZOS); im.paste(o, (0, 0), o)
def text(x, y, s, f, fill, anchor='ls'): ImageDraw.Draw(im).text((x, y), s, font=f, fill=fill, anchor=anchor)

# ---------- headline: two lines, each set to the full measure ----------
def fit(s, w):
    k = 40
    while True:
        bb = disp(k + 1).getbbox(s, anchor='ls')
        if bb[2] - bb[0] > w: return disp(k), k
        k += 1
y = 64
for l in ['Keep a vampire busy', 'for 9,000 years']:
    f, k = fit(l, W - 2 * M); bb = f.getbbox('H', anchor='ls'); y += -bb[1]
    x0 = f.getbbox(l, anchor='ls')[0]
    text(M - x0, y, l, f, NAVY); print(l, k, 'baseline', y); y += 24
HB = y - 24

# ---------- figure geometry ----------
CX, TW = 500, 580
TX, TY = 207, 710
c, n, k_, rd, sh = hx(CREAM), hx(NAVY), hx(INK), hx(RED), hx(SHADE)
BAND = 1366

cape = f'''<g transform="translate(0 -30)" stroke-linejoin="round" stroke-linecap="round">
<path d="M{CX} 850 L 322 855 C 318 770 316 700 300 636 C 370 640 420 670 440 730 L 560 730 C 580 670 630 640 700 636 C 684 700 682 770 678 855 Z" fill="{rd}" stroke="{k_}" stroke-width="8"/>
<path d="M350 790 C 236 820 156 990 116 1400 L 884 1400 C 844 990 764 820 650 790 Z" fill="{rd}" stroke="{k_}" stroke-width="8"/>
</g>'''
def limb(d, w): return f'<path d="{d}" fill="none" stroke="{k_}" stroke-width="{w+14}"/><path d="{d}" fill="none" stroke="{c}" stroke-width="{w}"/>'
arms = f'<g transform="translate(0 -30)" stroke-linecap="round" stroke-linejoin="round">{limb("M290 930 C 246 1040 214 1130 206 1300", 58)}{limb("M716 960 C 782 964 808 900 818 830", 58)}</g>'
svg(cape + arms)

# ---------- seeds: a drift behind and around the hem ----------
rng = np.random.default_rng(9000)
def top(x): return 1238 - 16 * np.cos((x - 90) / 1000 * 2 * np.pi) + 8 * np.sin(x / 47)
S = 3; pile = Image.new('RGBA', (W * S, H * S), (0, 0, 0, 0)); pd = ImageDraw.Draw(pile)
pd.polygon([(0, H * S)] + [(x * S, (top(x) + 7) * S) for x in range(0, W + 1, 4)] + [(W * S, H * S)], fill=INK + (255,))
tones = [mix(NAVY, CREAM, t) for t in (.12, .2, .28, .36, .46)]
def seed(x, y, rr, col):
    pd.ellipse(((x - rr) * S, (y - rr * .82) * S, (x + rr) * S, (y + rr * .82) * S), fill=col + (255,))
xs = rng.uniform(-5, W + 5, 9000); ys = top(xs) + rng.uniform(0, 1, 9000) * (BAND + 6 - top(xs))
for x, yy in sorted(zip(xs, ys), key=lambda t: t[1]): seed(x, yy, rng.uniform(2.6, 3.8), tones[rng.integers(5)])
pile = pile.resize((W, H), Image.LANCZOS); im.paste(pile, (0, 0), pile)

# ---------- the tee ----------
dark = Image.fromarray(((a.max(axis=2) < 100) * 255).astype('uint8')).filter(ImageFilter.MedianFilter(7))
pad = Image.new('L', (dark.width + 2, dark.height + 2), 0); pad.paste(dark, (1, 1)); ImageDraw.floodfill(pad, (0, 0), 128)
sil = np.asarray(pad)[1:-1, 1:-1] != 128
mask = Image.fromarray((sil * 255).astype('uint8')).filter(ImageFilter.MedianFilter(9)).filter(ImageFilter.MinFilter(7)).filter(ImageFilter.GaussianBlur(1.4))
bb = mask.point(lambda v: 255 if v > 128 else 0).getbbox()
tee = src.convert('RGBA'); tee.putalpha(mask); tee = tee.crop(bb)
th = round(tee.height * TW / tee.width); tee = tee.resize((TW, th), Image.LANCZOS)
im.paste(tee, (TX, TY), tee); print('tee', bb, TW, th, 'hem', TY + th)
q = TW / (bb[2] - bb[0]); col = lambda x, y: (TX + (x - bb[0]) * q, TY + (y - bb[1]) * q)   # mockup px to pin px

# ---------- neck, head, raised hand ----------
(lx, ly), (mx, my), (rx, ry) = col(862, 262), col(1028, 398), col(1194, 262)
neck = f'<path d="M{lx+14} {ly-2} C {lx+34} {my-6} {rx-34} {my-6} {rx-14} {ry-2} L {rx-22} 610 L {lx+22} 610 Z" fill="{sh}"/>' + f'<path d="M{lx+22} 610 L {lx+14} {ly-2} M{rx-22} 610 L {rx-14} {ry-2}" stroke="{k_}" stroke-width="8" stroke-linecap="round"/>'
HX = mx
head = f'''<g transform="translate({HX} 518)" stroke-linejoin="round" stroke-linecap="round">
<path d="M-100 0 L -150 -46 L -140 30 L -98 52 Z M100 0 L 150 -46 L 140 30 L 98 52 Z" fill="{c}" stroke="{k_}" stroke-width="8"/>
<path d="M-106 -78 L -108 40 C -104 96 -50 138 0 146 C 50 138 104 96 108 40 L 106 -78 Z" fill="{c}" stroke="{k_}" stroke-width="8"/>
<path d="M-112 14 C -128 -60 -118 -150 0 -154 C 118 -150 128 -60 112 14 C 104 -30 92 -62 66 -74 C 40 -78 18 -62 0 -34 C -18 -62 -40 -78 -66 -74 C -92 -62 -104 -30 -112 14 Z" fill="{k_}"/>
<path d="M-74 36 a 28 26 0 0 0 56 0 M18 36 a 28 26 0 0 0 56 0" fill="{sh}"/>
<ellipse cx="-46" cy="20" rx="29" ry="24" fill="#fffaf0" stroke="{k_}" stroke-width="6"/><ellipse cx="46" cy="20" rx="29" ry="24" fill="#fffaf0" stroke="{k_}" stroke-width="6"/>
<circle cx="-33" cy="27" r="13" fill="{rd}"/><circle cx="59" cy="27" r="13" fill="{rd}"/><circle cx="-31" cy="28" r="6" fill="{k_}"/><circle cx="61" cy="28" r="6" fill="{k_}"/>
<path d="M-80 14 L -12 12 L -14 -10 L -78 -14 Z M80 14 L 12 12 L 14 -10 L 78 -14 Z" fill="{c}"/>
<path d="M-77 14 L -15 12 M77 14 L 15 12" stroke="{k_}" stroke-width="7"/>
<path d="M-78 -20 L -20 -8 M78 -20 L 20 -8" stroke="{k_}" stroke-width="10"/>
<path d="M-7 62 Q 0 70 8 62" fill="none" stroke="{k_}" stroke-width="5"/>
<path d="M-24 95 L -17 116 L -10 93 Z M24 95 L 17 116 L 10 93 Z" fill="#fffaf0" stroke="{k_}" stroke-width="4"/>
<path d="M-40 100 Q 0 84 40 100" fill="none" stroke="{k_}" stroke-width="7"/>
</g>'''
SX, SY = 846, 760
def finger(d, w=22): return f'<path d="{d}" fill="none" stroke="{k_}" stroke-width="{w+13}"/><path d="{d}" fill="none" stroke="{c}" stroke-width="{w}"/>'
hand = f'''<g transform="translate(0 -100)" stroke-linecap="round" stroke-linejoin="round">
{finger("M790 850 C 776 826 778 806 790 794")}{finger("M806 846 C 794 812 798 792 812 780")}
<ellipse cx="820" cy="866" rx="38" ry="36" fill="{c}" stroke="{k_}" stroke-width="7"/>
{finger("M824 850 C 816 806 822 786 834 772")}{finger("M848 868 C 872 842 872 806 860 780")}
<path d="M806 884 C 812 894 826 898 838 892" fill="none" stroke="{sh}" stroke-width="5"/>
<circle cx="{SX}" cy="{SY}" r="15" fill="{rd}" stroke="{k_}" stroke-width="6"/></g>'''
svg(neck + head + hand)

# ---------- captions ----------
bf = body(34, 600)
for i, l in enumerate(['Bury him with', 'poppy seeds.', 'Folklore says', 'he has to pick', 'up every one.']):
    text(M, 402 + i * 42, l, bf, NAVY); print(l, bf.getlength(l))
for i, l in enumerate(['In Pomerania,', 'by the Baltic,', 'he gets just', 'one a year.']):
    text(716, 402 + i * 42, l, bf, NAVY); print(l, bf.getlength(l))
text(SX, 628, 'Year 1', body(34, 800), NAVY, 'ms')

# ---------- the math ----------
ImageDraw.Draw(im).rectangle((0, BAND, W, H), fill=NAVY)
spoon = f'''<path d="M196 1433 C 240 1426 280 1427 318 1427 a 7 7 0 0 1 0 14 C 280 1441 240 1441 196 1437 Z" fill="{c}"/><ellipse cx="134" cy="1435" rx="70" ry="37" fill="{c}"/><ellipse cx="134" cy="1435" rx="57" ry="26" fill="{hx(mix(NAVY, CREAM, .3))}"/>'''
svg(spoon)
d = ImageDraw.Draw(im)
for _ in range(420):
    t, rr = rng.uniform(0, 2 * np.pi), np.sqrt(rng.uniform(0, 1)); x, yy = 134 + 53 * rr * np.cos(t), 1435 + 23 * rr * np.sin(t)
    d.ellipse((x - 2.4, yy - 2, x + 2.4, yy + 2), fill=[INK, tones[0], tones[2], tones[4]][rng.integers(4)])
text(352, 1423, 'One teaspoon holds', body(34, 600), CREAM)
text(352, 1465, 'about 9,000 seeds', body(34, 800), GOLD)
mono = Image.open('assets/hh-monogram-white-140.png').convert('RGBA')
mh = 30; mono = mono.resize((round(mono.width * mh / mono.height), mh), Image.LANCZOS)
tint = Image.new('RGBA', mono.size, CREAM + (255,)); tint.putalpha(mono.split()[3])
lf = body(30, 600); lw = lf.getlength('Hex & Hollow')
text(W - M, 1465, 'Hex & Hollow', lf, CREAM, 'rs')
im.paste(tint, (round(W - M - lw - 12 - mono.width), 1439), tint)
im.save(os.environ['PIN_OUT'], 'JPEG', quality=86, optimize=True)
