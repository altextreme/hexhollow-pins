"""One goblin per leaf. Robert Herrick, "Ceremony upon Candlemas Eve" (Hesperides, 1648): any greenery left in the hall
after Candlemas Eve, February 1, brings as many goblins as there are leaves (also English Heritage, Dr Michael Carter).
Drawn holly leaves wake up as goblins and crowd-surf the Sloth tarot tee. Palette sampled from the print: opossum pink
field, card navy, moon gold, mug red, whisker cream."""
import io, math, os
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter
import resvg_py

W, H, M = 1000, 1500, 64
F = 'assets/fonts/'
def disp(s): return ImageFont.truetype(F + 'pirata-one-latin-400-normal.woff', s)
def body(s, w=600): return ImageFont.truetype(F + f'manrope-latin-{w}-normal.woff', s)

# ---------- palette, from the print ----------
src = Image.open('photos/4638918901-1.jpg').convert('RGB'); a = np.asarray(src).astype(int)
p = a[660:1230, 838:1218].reshape(-1, 3); r, g, b = p.T
pink = np.median(p[(r > 200) & (g > 110) & (g < 175) & (b > 100) & (b < 170)], axis=0)
gold = np.median(p[(r > 170) & (g > 125) & (g < 185) & (b < 100)], axis=0)
navy = np.median(p[(b > r + 12) & (b > 25) & (b < 70)], axis=0)
red = np.median(p[(r > 120) & (g < 50) & (b < 65)], axis=0)
cream = np.median(p[(r > 225) & (g > 210) & (b > 185)], axis=0)
mul = lambda c, k: tuple(int(np.clip(v * k, 0, 255)) for v in c)
mix = lambda c, d, t: tuple(int(x * (1 - t) + y * t) for x, y in zip(c, d))
hx = lambda c: '#%02x%02x%02x' % tuple(c)
PINK, NAVY, GOLD, RED, CREAM = mul(pink, 1.05), mul(navy, 1.0), mul(gold, 1.16), mul(red, 1.05), mul(cream, 1)
VEIN = mix(NAVY, PINK, .42)
print('used', *map(hx, (PINK, NAVY, GOLD, RED, CREAM)))
pk, nv, gd, rd, cr, vn = map(hx, (PINK, NAVY, GOLD, RED, CREAM, VEIN))

im = Image.new('RGB', (W, H), PINK)
def svg(inner, S=3):
    s = f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W*S}" height="{H*S}"><g stroke-linecap="round" stroke-linejoin="round">{inner}</g></svg>'
    o = Image.open(io.BytesIO(bytes(resvg_py.svg_to_bytes(svg_string=s, width=W*S, height=H*S)))).convert('RGBA')
    o = o.reduce(S); im.paste(o, (0, 0), o)
def text(x, y, s, f, fill, anchor='ls'): ImageDraw.Draw(im).text((x, y), s, font=f, fill=fill, anchor=anchor)

# ---------- holly leaf, and the goblin it turns into (unit leaf: 200 tall, about 120 wide) ----------
def outline(ears=False):
    R = [(0, -104), (34, -66), (60, -24), (58, 24), (38, 64), (0, 100)]
    if ears: R = [(0, -104), (34, -58), (118, -42), (60, 2), (62, 34), (38, 72), (0, 104)]
    pts = R + [(-x, y) for x, y in R[-2:0:-1]]
    d = f'M{pts[0][0]} {pts[0][1]}'
    for i in range(len(pts)):
        (x0, y0), (x1, y1) = pts[i], pts[(i + 1) % len(pts)]
        mx, my = (x0 + x1) / 2, (y0 + y1) / 2
        k = .70 if not (ears and abs(x0) + abs(x1) > 140) else .74
        d += f' Q {mx*k:.1f} {my*(.94):.1f} {x1} {y1}'
    return d + ' Z'
LEAF, GOB = outline(), outline(True)
HALO = 9
GV = f'<path d="M0 -88 L 0 -52 M0 58 L 0 94 M0 74 L 24 60 M0 74 L -24 60 M52 -36 L 96 -40 M-52 -36 L -96 -40" stroke="{vn}" stroke-width="5" fill="none"/>'
def eyes(kind, y=-22):
    o = ''
    for s in (-1, 1):
        x = 21 * s
        if kind == 'peek':   # just waking: two slits
            o += f'<path d="M{x-13} {y} Q {x} {y-13} {x+13} {y} Q {x} {y+5} {x-13} {y} Z" fill="{gd}"/>'
        else:
            dx, dy = {'up': (0, -5), 'l': (-5, 0), 'r': (5, 0), 'd': (0, 5), 'mad': (0, 1)}[kind]
            o += f'<circle cx="{x}" cy="{y}" r="17" fill="{gd}"/><ellipse cx="{x+dx}" cy="{y+dy}" rx="5" ry="10" fill="{nv}"/>'
            if kind == 'mad': o += f'<path d="M{x+20*s} {y-24} L {x-18*s} {y-9} L {x-18*s} {y-24} Z" fill="{nv}"/>'
    return o
def grin(t):
    if t == 'o': return f'<ellipse cx="0" cy="27" rx="11" ry="14" fill="{pk}"/>'
    if t == 'teeth': return f'<path d="M-30 12 Q 0 24 30 12 Q 22 46 0 46 Q -22 46 -30 12 Z" fill="{cr}"/><path d="M-22 15 L -15 30 L -8 18 L 0 33 L 8 18 L 15 30 L 22 15" fill="none" stroke="{nv}" stroke-width="5"/>'
    return f'<path d="M-26 16 Q 0 42 26 16" fill="none" stroke="{cr}" stroke-width="7"/><path d="M12 24 L 15 38 L 22 20 Z" fill="{cr}"/>'
def leaf(x, y, h, rot, awake=None):
    k = h / 200
    v = f'<path d="M0 -84 L 0 92" stroke="{vn}" stroke-width="5" fill="none"/>' + ''.join(f'<path d="M0 {t+16} L {s*w} {t}" stroke="{vn}" stroke-width="4" fill="none"/>' for t, w in ((-46, 20), (-8, 36), (34, 32)) for s in (-1, 1))
    if awake: v = f'<path d="M0 20 L 0 92" stroke="{vn}" stroke-width="5"/>' + ''.join(f'<path d="M0 {50} L {s*30} {34}" stroke="{vn}" stroke-width="4"/>' for s in (-1, 1)) + eyes(awake)
    return f'<g transform="translate({x} {y}) rotate({rot}) scale({k:.3f})"><path d="{LEAF}" fill="{nv}" stroke="{pk}" stroke-width="{HALO/k:.1f}" paint-order="stroke"/>{v}</g>'
def hand(x, y, ang):
    o = ''
    for d in (-34, 0, 34):
        t = math.radians(ang + d); o += f'M{x} {y} L {x+22*math.cos(t):.1f} {y+22*math.sin(t):.1f} '
    return o
def goblin(x, y, h, rot=0, arms='up', legs=True, ey='up', mouth='grin', reach=(0, 0)):
    """arms 'up' hold something overhead, reach=(left, right) lifts each hand further."""
    k = h / 200
    if arms == 'up': L = [(-44, 20, -96, -40, -66, -134 - reach[0]), (44, 20, 96, -40, 66, -134 - reach[1])]; ha = (-90, -90)
    else: L = [(-44, 20, -84, 34, -122, -16), (44, 20, 84, 34, 122, -16)]; ha = (-120, -60)
    limbs = ''.join(f'M{x0} {y0} Q {cx} {cy} {x1} {y1} {hand(x1, y1, an)}' for (x0, y0, cx, cy, x1, y1), an in zip(L, ha))
    if legs: limbs += 'M-20 78 Q -40 110 -24 138 L -46 142 M20 78 Q 40 110 24 138 L 46 142 '
    return (f'<g transform="translate({x} {y}) rotate({rot}) scale({k:.3f})">'
            f'<path d="{limbs}" fill="none" stroke="{pk}" stroke-width="{13 + 2*HALO/k*.55:.1f}"/><path d="{GOB}" fill="{nv}" stroke="{pk}" stroke-width="{HALO/k:.1f}"/>'
            f'<path d="{limbs}" fill="none" stroke="{nv}" stroke-width="13"/><path d="{GOB}" fill="{nv}"/>{GV}{eyes(ey)}{grin(mouth)}</g>')
def berries(x, y, s=1): return ''.join(f'<circle cx="{x+dx*s}" cy="{y+dy*s}" r="{15*s}" fill="{rd}" stroke="{pk}" stroke-width="4"/>' for dx, dy in ((-15, 2), (15, 0), (1, 22)))

# ---------- garland across the top, edge to edge ----------
gy = lambda x: 26 + 46 * math.sin(math.pi * x / 1000)
g_ = f'<path d="M-10 26 Q 500 120 1010 26" fill="none" stroke="{nv}" stroke-width="12"/>'
spec = [(18, 24), (108, -30), (196, 26), (290, -24), (386, 20), (482, -18), (576, 22), (672, -22), (766, 28), (862, -26), (958, 24)]
wake = {2: 'peek', 5: 'd', 8: 'peek'}
for i, (x, t) in enumerate(spec): g_ += leaf(x, gy(x) + 34, 118, t, wake.get(i))
for x in (62, 338, 624, 910): g_ += berries(x, gy(x) + 2, .95)
svg(g_)

# ---------- headline ----------
def fit(s, w):
    k = 40
    while disp(k + 1).getlength(s) <= w: k += 1
    return disp(k), k
y = 200
for l in ['Christmas still up?', 'One goblin per leaf.']:
    f, k = fit(l, W - 2 * M); bb = f.getbbox('C', anchor='ls'); y += -bb[1]
    text(M - f.getbbox(l, anchor='ls')[0], y, l, f, NAVY); print(l, k, 'baseline', y); y += 42
y -= 42

# ---------- the rule ----------
bf = body(34, 600)
for i, l in enumerate(['So warned the poet Robert Herrick in 1648.', 'Get the greenery down by Candlemas Eve, February 1.']):
    text(M, y + 88 + i * 46, l, bf, NAVY); print(l, bf.getlength(l), y + 88 + i * 46)

# ---------- the tee, crowd-surfing ----------
TW, ANG = 610, 7
dark = Image.fromarray(((a.max(axis=2) < 100) * 255).astype('uint8')).filter(ImageFilter.MedianFilter(7))
pad = Image.new('L', (dark.width + 2, dark.height + 2), 0); pad.paste(dark, (1, 1)); ImageDraw.floodfill(pad, (0, 0), 128)
sil = np.asarray(pad)[1:-1, 1:-1] != 128
mask = Image.fromarray((sil * 255).astype('uint8')).filter(ImageFilter.MedianFilter(9)).filter(ImageFilter.MinFilter(7)).filter(ImageFilter.GaussianBlur(1.4))
bb = mask.point(lambda v: 255 if v > 128 else 0).getbbox()
tee = src.convert('RGBA'); tee.putalpha(mask); tee = tee.crop(bb)
pr = Image.merge('RGBA', [Image.composite(c, Image.new('L', c.size, 20), tee.split()[3]) for c in tee.split()[:3]] + [tee.split()[3]])
tee = pr.rotate(ANG, Image.BICUBIC, expand=True); k = TW / (bb[2] - bb[0])
tee = tee.resize((round(tee.width * k), round(tee.height * k)), Image.LANCZOS)
TX, TY = round(W / 2 - tee.width / 2), 612

im.paste(tee, (TX, TY), tee); print('tee box', TX, TY, TX + tee.width, TY + tee.height)
front = ''.join(goblin(x, yy, h, t, legs=True, ey=e, mouth=m, reach=rr) for x, yy, h, t, e, m, rr in
                [(96, 1268, 194, -4, 'r', 'grin', (0, 14)), (710, 1268, 194, 3, 'up', 'o', (0, 0)), (290, 1254, 214, 2, 'up', 'teeth', (0, 0)),
                 (896, 1254, 214, 3, 'l', 'grin', (0, 0)), (506, 1254, 214, -2, 'mad', 'teeth', (0, 0))])
# leaves on the way down: asleep, waking, awake
fall = leaf(92, 730, 128, -28) + leaf(108, 930, 132, 22, 'peek') + goblin(884, 800, 128, 14, 'flail', True, 'd', 'o')
svg(fall + front)

# ---------- floor ----------
ImageDraw.Draw(im).rectangle((0, 1404, W, H), fill=NAVY)
mono = Image.open('assets/hh-monogram-white-140.png').convert('RGBA')
mh = 30; mono = mono.resize((round(mono.width * mh / mono.height), mh), Image.LANCZOS)
tint = Image.new('RGBA', mono.size, CREAM + (255,)); tint.putalpha(mono.split()[3])
im.paste(tint, (M, 1440), tint)
text(M + mono.width + 12, 1466, 'Hex & Hollow', body(30, 600), CREAM)
text(W - M, 1466, 'Leaving it up till March? That’s sloth.', body(34, 800), GOLD, 'rs')
im.save(os.environ['PIN_OUT'], 'JPEG', quality=82, optimize=True, subsampling=0)
