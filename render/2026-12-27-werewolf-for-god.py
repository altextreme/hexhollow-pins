"""Old Thiess, the Livonian werewolf tried in 1691. Moon headline, werewolf hauling grain out of hell, Wolf Moon tee.
Palette sampled from the tee's lifestyle photo (candle flame, apple red, moon). Facts: trial transcript, Univ. of Chicago
Press (Venden hearing Apr 28 1691, verdict Oct 31 1692)."""
import io, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter
import resvg_py
from lib.icons import icon

W, H, M = 1000, 1500, 64
F = 'assets/fonts/'
def disp(s): return ImageFont.truetype(F + 'gloock-latin-400-normal.woff', s)
def body(s, w=400): return ImageFont.truetype(F + f'ibm-plex-sans-latin-{w}-normal.woff', s)

# ---------- palette ----------
ph = np.asarray(Image.open('photos/4588762149-1.jpg').convert('RGB')).astype(int).reshape(-1, 3)
r, g, b = ph[:, 0], ph[:, 1], ph[:, 2]
flame = np.median(ph[(r > 215) & (g > 110) & (g < 175) & (b < 110)], axis=0)
apple = np.median(ph[(r > 90) & (r < 170) & (g < 45) & (b < 55)], axis=0)
moon = np.median(ph[(r > 185) & (r < 225) & (abs(r - g) < 14) & (r - b > 6) & (r - b < 30)], axis=0)
print('sampled', flame, apple, moon)
def mul(c, k): return tuple(int(np.clip(v * k, 0, 255)) for v in c)
HELL = mul(flame, 1.0)
WINE = mul(apple, .50)
DEEP = mul(apple, .25)
MOON = mul(moon, 1.12)
MARE = mul(moon, 1.045)
hx = lambda c: '#%02x%02x%02x' % tuple(c)
print('used', hx(HELL), hx(WINE), hx(DEEP), hx(MOON))

im = Image.new('RGB', (W, H), WINE)
def svg(inner):
    s = f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W*2}" height="{H*2}">{inner}</svg>'
    o = Image.open(io.BytesIO(bytes(resvg_py.svg_to_bytes(svg_string=s, width=W*2, height=H*2)))).convert('RGBA')
    o = o.resize((W, H), Image.LANCZOS); im.paste(o, (0, 0), o)
def text(x, y, s, f, fill, anchor='ls'): ImageDraw.Draw(im).text((x, y), s, font=f, fill=fill, anchor=anchor)

# ---------- moon ----------
CX, CY, R = 500, 446, 410
GY = 838  # ground line
maria = [(300, 150, 56, 34), (640, 138, 56, 30), (500, 88, 34, 18), (195, 560, 46, 60), (775, 640, 70, 52), (690, 720, 40, 24), (330, 735, 60, 34)]
svg(f'<circle cx="{CX}" cy="{CY}" r="{R}" fill="{hx(MOON)}"/>'
    + ''.join(f'<ellipse cx="{x}" cy="{y}" rx="{a}" ry="{c}" fill="{hx(MARE)}"/>' for x, y, a, c in maria))

# ---------- ground, pines, hell ----------
def pine(x, base, h):
    w = h * .40; out = ''
    for i in range(4):
        t = base - h + h * .19 * i; bt = t + h * .37; ww = w * (.42 + .195 * i)
        out += f'<path d="M{x} {t} L{x+ww/2} {bt} L{x-ww/2} {bt} Z"/>'
    return out + f'<rect x="{x-h*.02}" y="{base-h*.1}" width="{h*.04}" height="{h*.12}"/>'
pines = [(18, 300), (92, 215), (158, 265), (226, 165), (982, 310), (908, 225), (846, 270), (778, 160)]
svg(f'<g fill="{hx(DEEP)}">' + ''.join(pine(x, GY + 4, h) for x, h in pines)
    + f'<rect x="0" y="{GY}" width="{W}" height="46"/></g>'
    + f'<rect x="0" y="{GY+46}" width="{W}" height="{H-GY-46}" fill="{hx(HELL)}"/>'
    + f'<path fill="{hx(DEEP)}" d="M0 {GY+40} ' + ' '.join(f'L{i*50+25} {GY+46+(26 if i%2 else 12)+(i*7%5)*3} L{i*50+50} {GY+46}' for i in range(20)) + f' L{W} {GY+40} Z"/>')

# ---------- werewolf with the haul ----------
ww = icon('gi:werewolf', 246, hx(DEEP)); bb = ww.getbbox(); ww = ww.crop(bb)
wx = 370; im.paste(ww, (wx, GY + 3 - ww.height), ww)
bag = icon('gi:swap-bag', 150, hx(DEEP)); bag = bag.crop(bag.getbbox()).transpose(Image.FLIP_LEFT_RIGHT)
im.paste(bag, (wx + 196, GY + 3 - bag.height), bag)

# ---------- headline on the moon ----------
hf = disp(101)
for i, l in enumerate(['The werewolf', 'said he worked', 'for God']):
    text(CX, 298 + i * 102, l, hf, WINE, 'ms')
text(CX, 568, 'Old Thiess, on trial in Livonia, 1691', body(34, 600), DEEP, 'ms')

# ---------- tee cutout ----------
src = Image.open('photos/4588762149-2.jpg').convert('RGB'); a = np.asarray(src).astype(int)
dark = Image.fromarray(((a.max(axis=2) < 92) * 255).astype('uint8')).filter(ImageFilter.MedianFilter(7))
pad = Image.new('L', (dark.width + 2, dark.height + 2), 0); pad.paste(dark, (1, 1)); ImageDraw.floodfill(pad, (0, 0), 128)
sil = np.asarray(pad)[1:-1, 1:-1] != 128
mask = Image.fromarray((sil * 255).astype('uint8')).filter(ImageFilter.MedianFilter(9)).filter(ImageFilter.MinFilter(7)).filter(ImageFilter.GaussianBlur(1.4))
bb = mask.point(lambda v: 255 if v > 128 else 0).getbbox(); print('tee bbox', bb)
tee = src.convert('RGBA'); tee.putalpha(mask); tee = tee.crop(bb)
tw = 440; th = round(tee.height * tw / tee.width); tee = tee.resize((tw, th), Image.LANCZOS)
TY = 938
im.paste(tee, (W - 56 - tw, TY), tee); print('tee', tw, th, TY + th)

# ---------- the story, left column ----------
for i, l in enumerate(['Three nights', 'a year, he', 'raided hell']):
    text(M - 3, 990 + i * 58, l, disp(58), DEEP)
for i, l in enumerate(['to take back the grain', 'that sorcerers stole.']):
    text(M, 1158 + i * 40, l, body(32), DEEP)
for i, n in enumerate(['Barley', 'Oats', 'Rye']):
    s = icon('gi:swap-bag', 118, hx(DEEP)); s = s.crop(s.getbbox())
    cx = M + 44 + i * 124
    im.paste(s, (cx - s.width // 2, 1228), s)
    text(cx, 1230 + s.height + 36, n, body(30, 600), DEEP, 'ms')

# ---------- verdict band ----------
BY = 1418
ImageDraw.Draw(im).rectangle((0, BY, W, H), fill=DEEP)
text(M, 1471, 'October 31, 1692: banished for life', body(34, 600), MOON)
mono = Image.open('assets/hh-monogram-white-140.png').convert('RGBA')
mh = 32; mono = mono.resize((round(mono.width * mh / mono.height), mh), Image.LANCZOS)
tint = Image.new('RGBA', mono.size, MOON + (255,)); tint.putalpha(mono.split()[3])
lf = body(30, 600); lw = lf.getlength('Hex & Hollow')
text(W - M, 1471, 'Hex & Hollow', lf, MOON, 'rs')
im.paste(tint, (round(W - M - lw - 12 - mono.width), 1443), tint)
im.save(os.environ['PIN_OUT'], 'JPEG', quality=86, optimize=True)
