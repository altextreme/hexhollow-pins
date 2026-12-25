"""Setsubun pin: Japan throws beans at its demons. Drawn oni, bean count band, Awake and Unafraid tee cutout.
Palette sampled from the tee print: bone cream field, print red, garment ink. Facts: nippon.com, NAOJ 2027 calendar."""
import io, os
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter
import resvg_py

W, H = 1000, 1500
F = 'assets/fonts/'
def anton(s): return ImageFont.truetype(F + 'anton-latin-400-normal.woff', s)
def body(s, w=400): return ImageFont.truetype(F + f'libre-franklin-latin-{w}-normal.woff', s)

# palette from the mockup's print
tee_src = Image.open('photos/4588003563-2.jpg').convert('RGB')
a = np.asarray(tee_src).astype(int)
k = a.shape[0] / 2048
box = a[int(560*k):int(1330*k), int(480*k):int(1420*k)].reshape(-1, 3)
r, g, b = box.T
red = tuple(int(v) for v in np.median(box[(r > 172) & (g < 60) & (b < 60)], axis=0))
bone = np.median(box[(r > 190) & (g > 175) & (b > 150) & (r - b > 12)], axis=0)
ink = tuple(int(v) for v in np.median(a[int(1500*k):int(1700*k), int(800*k):int(1200*k)].reshape(-1, 3), axis=0))
INK = (max(ink[0], 26), max(ink[1] - 2, 22), max(ink[2] - 4, 20))
FIELD = tuple(int(v + (255 - v) * .22) for v in bone)
BEAN = tuple(int(v) for v in (np.array(bone) * [.98, .86, .62]))
hx = lambda c: '#%02x%02x%02x' % tuple(c)
DARKRED = tuple(int(v * .72) for v in red)
print('palette', red, bone, ink, FIELD)

im = Image.new('RGB', (W, H), FIELD)
def paste_svg(inner):
    s = f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W*2}" height="{H*2}">{inner}</svg>'
    o = Image.open(io.BytesIO(bytes(resvg_py.svg_to_bytes(svg_string=s, width=W*2, height=H*2)))).convert('RGBA')
    o = o.resize((W, H), Image.LANCZOS)
    im.paste(o, (0, 0), o)

def bean(x, y, rot, s=1.0, sw=4.5):
    return (f'<g transform="translate({x} {y}) rotate({rot}) scale({s})">'
            f'<path d="M-22 1 C-22 -11 -12 -16 1 -16 C14 -16 22 -9 22 1 C22 11 13 16 0 16 C-13 16 -22 11 -22 1Z" '
            f'fill="{hx(BEAN)}" stroke="{hx(INK)}" stroke-width="{sw/s}"/>'
            f'<path d="M-7 -6 Q0 -2 7 -6" fill="none" stroke="{hx(INK)}" stroke-width="{4/s}" stroke-linecap="round"/></g>')

# ---------- oni, drawn in a 480 x 540 box, symmetric parts mirrored about x=240 ----------
I, R, D, B = hx(INK), hx(red), hx(DARKRED), hx(tuple(int(v) for v in bone + (255 - bone) * .55))
half = f'''
<path d="M158 150 C128 118 104 66 116 2 C140 52 176 78 214 104 L206 160Z" fill="{B}" stroke="{I}" stroke-width="9" stroke-linejoin="round"/>
<path d="M126 60 Q138 62 147 54 M143 94 Q158 94 171 82" fill="none" stroke="{I}" stroke-width="7" stroke-linecap="round"/>
<path d="M92 262 C52 236 30 250 26 262 C36 300 54 330 96 336Z" fill="{R}" stroke="{I}" stroke-width="9" stroke-linejoin="round"/>
<path d="M50 268 Q72 282 86 312" fill="none" stroke="{I}" stroke-width="6" stroke-linecap="round"/>'''
mir = lambda s: s + f'<g transform="translate(480 0) scale(-1 1)">{s}</g>'
hair = f'''<path d="M240 96 L206 74 L196 112 L150 92 L156 132 L98 128 L122 166 L58 182 L98 208 L40 238 L88 252 L70 300 L104 290
L240 330 L376 290 L410 300 L392 252 L440 238 L382 208 L422 182 L358 166 L382 128 L324 132 L330 92 L284 112 L274 74Z" fill="{I}"/>'''
face = f'''<path d="M240 146 C324 142 392 178 394 268 C396 330 386 380 356 424 C330 464 288 500 240 502
C192 500 150 464 124 424 C94 380 84 330 86 268 C88 178 156 142 240 146Z" fill="{R}" stroke="{I}" stroke-width="10"/>'''
features = mir(f'''
<path d="M102 218 C130 188 186 198 222 246 L212 270 C178 244 140 236 108 252Z" fill="{I}"/>
<path d="M112 372 Q134 352 164 358 M116 398 Q132 384 150 386" fill="none" stroke="{D}" stroke-width="8" stroke-linecap="round"/>
<path d="M232 214 Q224 196 230 176" fill="none" stroke="{D}" stroke-width="8" stroke-linecap="round"/>
''') + f'''<g transform="translate(480 0) scale(-1 1)">
<path d="M118 268 C140 250 184 256 208 284 C196 316 144 322 122 296 C116 288 114 276 118 268Z" fill="{B}" stroke="{I}" stroke-width="8"/>
<circle cx="170" cy="287" r="13" fill="{I}"/>
<path d="M362 270 Q322 276 284 294 Q322 300 360 314" fill="none" stroke="{I}" stroke-width="13" stroke-linecap="round" stroke-linejoin="round"/></g>
<path d="M206 336 C196 318 212 300 240 302 C268 300 284 318 274 336 C290 344 286 366 268 364 C256 372 224 372 212 364 C194 366 190 344 206 336Z" fill="{D}" stroke="{I}" stroke-width="8"/>
<ellipse cx="223" cy="354" rx="8" ry="5" fill="{I}"/><ellipse cx="257" cy="354" rx="8" ry="5" fill="{I}"/>
<path d="M150 408 C190 384 290 384 330 408 C340 440 304 470 240 470 C176 470 140 440 150 408Z" fill="{I}" stroke="{I}" stroke-width="9" stroke-linejoin="round"/>
<path d="M176 403 H304 L300 420 H180Z" fill="{B}"/>
<path d="M208 400 V421 M240 400 V421 M272 400 V421" stroke="{I}" stroke-width="5"/>
<path d="M160 452 L172 398 L190 450Z M320 452 L308 398 L290 450Z" fill="{B}" stroke="{I}" stroke-width="5" stroke-linejoin="round"/>
<path d="M200 462 Q240 440 280 462 Q240 468 200 462Z" fill="{R}"/>'''
OX, OY, OS = 498, 236, .95
oni = f'<g transform="translate({OX} {OY}) scale({OS})">{hair}{mir(half)}{face}{features}</g>'

# beans in flight, left to right, toward the face
flight = [(92, 826, -28), (152, 756, -28), (216, 814, -18), (272, 732, -22), (336, 784, -22), (398, 704, -20),
          (460, 746, -22), (524, 674, -16)]
fl = ''.join(bean(x, y, t, 1.12) for x, y, t in flight)
hits = ''
for x, y, rot in ((594, 604, 14),):
    hits += bean(x, y, rot, 1.25)
# ---------- age band ----------
BT, BB = 884, 1126
band = f'<rect x="0" y="{BT}" width="{W}" height="{BB-BT}" fill="{I}"/>'
beans40 = ''
for row in range(2):
    for c in range(20):
        beans40 += bean(64 + 19 + c * (872 - 38) / 19, 1034 + row * 46, 0, .82, 0)
paste_svg(oni + fl + hits + band + beans40)

d = ImageDraw.Draw(im)
def text(x, y, s, f, c, anchor='ls'): d.text((x, y), s, font=f, fill=c, anchor=anchor)
M = 64
hf = anton(136)
for i, l in enumerate(['JAPAN THROWS', 'BEANS AT', 'DEMONS']):
    text(M - 3, 184 + i * 148, l, hf, INK)
for i, l in enumerate(['Setsubun, February 3:', 'roasted soybeans chase', 'the oni out for spring.']):
    text(M, 550 + i * 43, l, body(35, 700 if i == 0 else 400), INK)
text(616, 788, '“Oni wa soto!”', body(46, 700), red)
text(616, 834, 'Demons, out!', body(35), INK)

text(M, 944, 'Then eat one for every year of your age', body(42, 700), FIELD)
text(M, 990, 'Turning 40? That’s 40 beans, for good health.', body(33), FIELD)

# ---------- tee cutout ----------
lum = np.asarray(tee_src.convert('L')).astype(float)
solid = lum < 78
m = Image.fromarray((solid * 255).astype('uint8'))
ff = Image.new('L', (m.width + 2, m.height + 2), 0); ff.paste(m, (1, 1))
ImageDraw.floodfill(ff, (0, 0), 128)
sil = np.asarray(ff)[1:-1, 1:-1] != 128
mask = Image.fromarray((sil * 255).astype('uint8')).filter(ImageFilter.MedianFilter(9)).filter(ImageFilter.MinFilter(7)).filter(ImageFilter.GaussianBlur(1.5))
bb = mask.point(lambda v: 255 if v > 128 else 0).getbbox()
tee = tee_src.convert('RGBA'); tee.putalpha(mask); tee = tee.crop(bb)
th = 310; tw = round(tee.width * th / tee.height)
tee = tee.resize((tw, th), Image.LANCZOS)
im.paste(tee, (M, 1160), tee)
TX = M + tw + 44
text(TX, 1266, 'WE USE COFFEE BEANS', anton(62), red)
text(TX, 1322, 'Awake and Unafraid,', body(34), INK)
text(TX, 1364, 'one mug at a time.', body(34), INK)

mono = Image.open('assets/hh-monogram-white-140.png').convert('RGBA')
mh = 34; mono = mono.resize((round(mono.width * mh / mono.height), mh), Image.LANCZOS)
tint = Image.new('RGBA', mono.size, INK + (255,)); tint.putalpha(mono.split()[3])
im.paste(tint, (TX, 1420), tint)
text(TX + mono.width + 14, 1420 + 28, 'Hex & Hollow', body(30, 700), INK)
im.save(os.environ['PIN_OUT'], 'JPEG', quality=84, optimize=True)
