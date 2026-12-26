"""Mary Shelley kept Percy's heart in her desk. Drawer seen from above, heart wrapped in Adonais, barbed wire heart tote.
Palette sampled from the tote's lifestyle photo (mauve wall shade, trunk wood, canvas, print rose). Facts: Mental Floss,
Anna Mazzola, Rosenbach."""
import io, os
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter
import resvg_py

W, H, M = 1000, 1500, 64
F = 'assets/fonts/'
def disp(s): return ImageFont.truetype(F + 'playfair-display-latin-900-normal.woff', s)
def body(s, w=400): return ImageFont.truetype(F + f'manrope-latin-{w}-normal.woff', s)

# ---------- palette ----------
ph = np.asarray(Image.open('photos/4589401466-1.jpg').convert('RGB')).astype(int)
k = ph.shape[0] / 600
def med(x0, y0, x1, y1): return np.median(ph[int(y0*k):int(y1*k), int(x0*k):int(x1*k)].reshape(-1, 3), axis=0)
wood = med(530, 330, 590, 430)
wall = med(330, 18, 370, 45)      # the wall's shadow side, a warm mauve gray
rb = ph[int(300*k):int(340*k), int(245*k):int(272*k)].reshape(-1, 3)
rose = np.median(rb[(rb[:, 0] - rb[:, 1] > 60)], axis=0)
canvas = med(290, 260, 330, 310)
print('sampled', wall, wood, rose, canvas)
def sat(c, f, scale):  # push chroma around the mean, then scale
    c = np.array(c, float); m = c.mean()
    return tuple(int(np.clip(v * scale, 0, 255)) for v in m + (c - m) * f)
FIELD = sat(wall, 4.2, 1.02)
ROSE = sat(rose, 1.15, 1.12)
DROSE = tuple(int(v * .62) for v in ROSE)
HEAD = tuple(int(v * .70) for v in ROSE)
LROSE = tuple(int(v + (255 - v) * .28) for v in ROSE)
WOOD = sat(wood, 1.0, 1.0)
WOODL = tuple(int(min(255, v * 1.38)) for v in WOOD)
INSIDE = tuple(int(v * .40) for v in WOOD)
PAPER = sat(canvas, 1.0, 1.08)
PAPER2 = tuple(int(v * .86) for v in PAPER)
INK = (38, 27, 34)
hx = lambda c: '#%02x%02x%02x' % tuple(c)
print('used', FIELD, ROSE, HEAD, WOOD, WOODL, INSIDE, PAPER)

im = Image.new('RGB', (W, H), FIELD)
def svg(inner):
    s = f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W*3}" height="{H*3}">{inner}</svg>'
    o = Image.open(io.BytesIO(bytes(resvg_py.svg_to_bytes(svg_string=s, width=W*3, height=H*3)))).convert('RGBA')
    o = o.resize((W, H), Image.LANCZOS); im.paste(o, (0, 0), o)
I, R, D, L, P, P2 = map(hx, (INK, ROSE, DROSE, LROSE, PAPER, PAPER2))

# ---------- desk edge + drawer from above ----------
T0, T1, DB = 402, 446, 896        # desk edge top/bottom, drawer front bottom
desk = f'''
<rect x="{M}" y="{T1-6}" width="{W-2*M}" height="{DB-T1}" fill="{hx(WOOD)}"/>
<rect x="{M+26}" y="{T1}" width="{W-2*M-52}" height="{DB-T1-52}" fill="{hx(INSIDE)}"/>
<rect x="{M-22}" y="{DB-46}" width="{W-2*M+44}" height="46" fill="{hx(WOODL)}"/>
<rect x="0" y="{T0}" width="{W}" height="{T1-T0}" fill="{hx(WOODL)}"/>
<rect x="0" y="{T1-10}" width="{W}" height="10" fill="{hx(WOOD)}"/>
<path d="M474 {DB} H526 V{DB+10} C540 {DB+14} 540 {DB+34} 500 {DB+34} C460 {DB+34} 460 {DB+14} 474 {DB+10}Z" fill="{I}"/>'''

# ---------- page, heart, folded flap: drawn in a 460x440 box ----------
lines = ''.join(f'<path d="M{70+ (i%2)*16} {112+i*24} H{70+(i%2)*16+w}" stroke="{hx(tuple(int(v*.55) for v in PAPER))}" stroke-width="5"/>'
                for i, w in enumerate([84, 66, 78, 60, 80, 58, 76, 64, 70]))
page = f'<path d="M24 34 L408 6 L436 372 L52 398Z" fill="{P}"/><g transform="rotate(-4.2 230 200)">{lines}</g>'
heart = f'''<g stroke="{I}" stroke-width="7" stroke-linejoin="round" stroke-linecap="round">
<path d="M168 128 L160 44 L198 40 L208 120Z" fill="{D}"/>
<path d="M214 134 C206 60 232 22 282 24 C330 26 346 62 342 96 L304 100 C306 78 300 64 282 64 C262 64 256 88 262 132Z" fill="{R}"/>
<path d="M250 30 L246 -6 L268 -8 L272 26 M290 25 L294 -10 L316 -6 L310 32" fill="{R}"/>
<path d="M238 140 C246 104 276 92 312 100 L372 84 L380 120 L326 138 C312 146 304 156 300 168Z" fill="{L}"/>
<path d="M160 122 C118 134 96 176 104 226 C112 290 176 352 262 384 C322 352 372 286 364 208 C360 160 330 134 290 136 C262 138 246 148 232 148 C208 136 186 116 160 122Z" fill="{R}"/>
<path d="M160 122 C118 134 96 176 104 226 C108 250 120 274 138 296 C132 240 146 186 196 134 C184 124 172 120 160 122Z" fill="{D}" stroke="none"/>
<path d="M160 122 C118 134 96 176 104 226 C112 290 176 352 262 384 C322 352 372 286 364 208 C360 160 330 134 290 136 C262 138 246 148 232 148 C208 136 186 116 160 122Z" fill="none"/>
<path d="M250 150 C236 200 252 262 268 340 M243 196 C214 210 196 236 190 268 M252 250 C228 262 216 284 214 306 M248 178 C284 188 314 212 322 252 M262 286 C286 278 304 286 314 300" fill="none" stroke-width="6"/></g>
<path d="M330 172 C342 186 346 206 344 224" fill="none" stroke="{L}" stroke-width="9" stroke-linecap="round"/>'''
flap = f'''<path d="M52 398 L436 372 L428 268 L250 330 L40 262Z" fill="{P2}"/>
<path d="M40 262 L250 330 L428 268" fill="none" stroke="{hx(tuple(int(v*.62) for v in PAPER))}" stroke-width="4" stroke-linejoin="round"/>'''
GX, GY, GS = 118, 484, .87
art = f'<g transform="translate({GX} {GY}) scale({GS})">{page}{heart}{flap}</g>'
# leaders
LX = 560
ax, ay = GX + 344*GS, GY + 113*GS
bx, by = GX + 393*GS, GY + 318*GS
ex, px = GX + 431*GS, GX + 416*GS
lead = f'''<g stroke="{P}" stroke-width="4" fill="{P}"><path d="M{px} {ay} H{LX-14}"/><path d="M{ex} {by} H{LX-14}"/></g>
<g stroke="{I}" stroke-width="4" fill="{I}"><circle cx="{ax}" cy="{ay}" r="8"/><path d="M{ax} {ay} H{px}"/><circle cx="{bx}" cy="{by}" r="8"/><path d="M{bx} {by} H{ex}"/></g>'''
svg(desk + art + lead)

d = ImageDraw.Draw(im)
def text(x, y, s, f, c, anchor='ls'): d.text((x, y), s, font=f, fill=c, anchor=anchor)
# title on the folded page
t = Image.new('RGBA', (420, 90), (0, 0, 0, 0)); ImageDraw.Draw(t).text((210, 60), 'Adonais', font=disp(44), fill=INK + (255,), anchor='ms')
t = t.rotate(4.0, resample=Image.BICUBIC, expand=True); im.paste(t, (GX - 2, GY + 249), t)

# ---------- headline ----------
hf = disp(103)
text(M - 4, 150, 'She kept his heart', hf, HEAD)
text(M - 4, 268, 'in her desk', hf, HEAD)
print('hl', hf.getlength('She kept his heart'))
text(M, 346, 'Mary Shelley. Yes, the Frankenstein one.', body(38, 600), INK)

# ---------- labels in the drawer ----------
text(LX, round(ay) + 13, 'Percy’s heart', body(36, 800), PAPER)
for i, l in enumerate(['It wouldn’t burn at his', '1822 cremation, so a', 'friend grabbed it.']):
    text(LX, round(ay) + 55 + i * 38, l, body(30), PAPER)
text(LX, round(by) + 13, 'The wrapper', body(36, 800), PAPER)
text(LX, round(by) + 55, 'His own poem, Adonais', body(30), PAPER)

# ---------- tote cutout ----------
src = Image.open('photos/4589401466-2.jpg').convert('RGB'); a = np.asarray(src).astype(float)
g = Image.fromarray((((255 - a[..., 2]) > 26) * 255).astype('uint8')).filter(ImageFilter.MedianFilter(7))
pad = Image.new('L', (g.width + 2, g.height + 2), 0); pad.paste(g, (1, 1)); ImageDraw.floodfill(pad, (0, 0), 128)
b = np.asarray(pad)[1:-1, 1:-1]
sil = (b == 255) | ((b == 0) & (np.arange(b.shape[0])[:, None] > 860))
# drop the mockup's own shadow: near the outline keep only warm, light canvas pixels
core = np.asarray(Image.fromarray((sil * 255).astype('uint8')).resize((512, 512)).filter(ImageFilter.MinFilter(9)).resize(src.size)) > 250
sil = core & (np.arange(b.shape[0])[:, None] > 870) | (sil & (a.min(axis=2) > 138) & (a[..., 0] - a[..., 2] > 9))
mask = Image.fromarray((sil * 255).astype('uint8')).filter(ImageFilter.MedianFilter(9)).filter(ImageFilter.MinFilter(9)).filter(ImageFilter.GaussianBlur(1.5))
bb = mask.point(lambda v: 255 if v > 128 else 0).getbbox(); print('tote bbox', bb)
tote = src.convert('RGBA'); tote.putalpha(mask); tote = tote.crop(bb)
th = 520; tw = round(tote.width * th / tote.height); tote = tote.resize((tw, th), Image.LANCZOS)
im.paste(tote, (W - M - tw, H - 44 - th), tote); print('tote', tw, th)

# ---------- foot ----------
for i, l in enumerate(['Found in 1852, a year', 'after Mary died.']):
    text(M, 1030 + i * 48, l, body(38, 600), INK)
for i, l in enumerate(['Skeptics say', 'it was his liver']):
    text(M - 2, 1192 + i * 74, l, disp(68), HEAD)
mono = Image.open('assets/hh-monogram-white-140.png').convert('RGBA')
mh = 36; mono = mono.resize((round(mono.width * mh / mono.height), mh), Image.LANCZOS)
tint = Image.new('RGBA', mono.size, INK + (255,)); tint.putalpha(mono.split()[3])
im.paste(tint, (M, 1420), tint)
text(M + mono.width + 14, 1449, 'Hex & Hollow', body(30, 800), INK)
im.save(os.environ['PIN_OUT'], 'JPEG', quality=84, optimize=True)
