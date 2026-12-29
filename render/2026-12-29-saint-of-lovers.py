"""St. Dwynwen (Welsh patron saint of lovers, January 25): her suitor froze, she got three wishes. Drawn ice block plus
Nine Circles tumbler. Palette sampled from the tumbler print (ice, deep ice, flame red). Sources: Museum Wales,
St Dwynwen's Day; Visit Wales, St Dwynwen's Day."""
import colorsys, io, os
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter
import resvg_py

W, H, M = 1000, 1500, 64
F = 'assets/fonts/'
def disp(s): return ImageFont.truetype(F + 'unifrakturmaguntia-latin-400-normal.woff', s)
def body(s, w=400): return ImageFont.truetype(F + f'ibm-plex-sans-latin-{w}-normal.woff', s)

# ---------- palette, from the print ----------
src = Image.open('photos/4638914084-1.jpg').convert('RGB'); a = np.asarray(src).astype(int)
p = a[700:1460, 780:1270].reshape(-1, 3); r, g, b = p.T
ice = np.median(p[(b > r + 22) & (b > 120)], axis=0)
red = np.median(p[(r > 150) & (g < 60) & (b < 70)], axis=0)
hue = colorsys.rgb_to_hsv(*(ice / 255))[0]
tone = lambda s, v: tuple(round(c * 255) for c in colorsys.hsv_to_rgb(hue, s, v))
FIELD, FACE, TOP, SIDE = tone(.20, .90), tone(.09, .97), tone(.03, 1), tone(.36, .78)
DEEP, INK, MID, FOG = tone(.72, .31), tone(.70, .15), tone(.62, .50), tone(.10, .95)
RED = tuple(int(min(255, v * 1.22)) for v in red)
hx = lambda c: '#%02x%02x%02x' % tuple(c)

GY = 956  # horizon
im = Image.new('RGB', (W, H), FIELD)
ImageDraw.Draw(im).rectangle((0, GY, W, H), fill=DEEP)
def svg(inner, S=3):
    s = f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W*S}" height="{H*S}">{inner}</svg>'
    o = Image.open(io.BytesIO(bytes(resvg_py.svg_to_bytes(svg_string=s, width=W*S, height=H*S)))).convert('RGBA')
    o = o.resize((W, H), Image.LANCZOS); im.paste(o, (0, 0), o)
def text(x, y, s, f, fill, anchor='ls'):
    ImageDraw.Draw(im).text((x, y), s, font=f, fill=fill, anchor=anchor)

# ---------- headline ----------
hf = disp(120)
for i, l in enumerate(['The saint of lovers', 'wished to', 'be single']):
    text(M - 2, 156 + i * 122, l, hf, INK)

# ---------- the suitor, on ice ----------
X0, X1, Y0, Y1, D = 636, 894, 268, 990, 42
f, t, s_, ink, mid, rd, w = map(hx, (FACE, TOP, SIDE, INK, MID, RED, (255, 255, 255)))
block = f'''<path d="M{X0} {Y0} L{X0+D} {Y0-30} L{X1+D} {Y0-30} L{X1} {Y0} Z" fill="{t}"/>
<path d="M{X1} {Y0} L{X1+D} {Y0-30} L{X1+D} {Y1-30} L{X1} {Y1} Z" fill="{s_}"/>
<rect x="{X0}" y="{Y0}" width="{X1-X0}" height="{Y1-Y0}" fill="{f}"/>'''
hrt = 'M0 34 C-46 4 -40 -30 -18 -30 C-6 -30 0 -20 0 -14 C0 -20 6 -30 18 -30 C40 -30 46 4 0 34 Z'
man = f'''<g transform="translate(765 300)" stroke-linejoin="round" stroke-linecap="round">
<path d="M-34 560 L-38 648 L-66 662 L-66 672 L-8 672 L-6 560 Z M34 560 L38 648 L66 662 L66 672 L8 672 L6 560 Z" fill="{ink}"/>
<path d="M-40 158 C-92 176 -100 250 -104 340 C-108 440 -110 520 -112 590 Q-60 574 -30 592 Q0 576 30 592 Q60 574 112 590 C110 520 108 440 104 340 C100 250 92 176 40 158 Z" fill="{mid}"/>
<path d="M-26 160 L-34 576 Q0 590 34 576 L26 160 Z" fill="{ink}"/>
<path d="M-34 372 H34" stroke="{f}" stroke-width="10"/>
<path d="M-20 120 H20 V166 Q0 186 -20 166 Z" fill="{f}" stroke="{ink}" stroke-width="5"/>
<path d="M-46 60 C-46 116 -22 142 0 142 C22 142 46 116 46 60 C46 24 -46 24 -46 60 Z" fill="{w}" stroke="{ink}" stroke-width="5"/>
<path d="M-54 104 C-74 30 -44 -10 4 -10 C54 -10 72 34 54 104 C50 84 48 72 42 58 C20 62 -14 58 -30 38 C-34 62 -48 74 -54 104 Z" fill="{ink}"/>
<circle cx="-18" cy="82" r="9" fill="{ink}"/><circle cx="20" cy="82" r="9" fill="{ink}"/><circle cx="-15" cy="79" r="3" fill="{w}"/><circle cx="23" cy="79" r="3" fill="{w}"/>
<path d="M-34 71 L-10 63 M36 71 L12 63" stroke="{ink}" stroke-width="5"/>
<ellipse cx="1" cy="116" rx="8" ry="10" fill="{ink}"/>
<path d="M-70 214 C-92 280 -70 318 -26 300 M70 214 C92 280 70 318 26 300" fill="none" stroke="{ink}" stroke-width="40"/>
<path d="M-70 214 C-92 280 -70 318 -26 300 M70 214 C92 280 70 318 26 300" fill="none" stroke="{mid}" stroke-width="30"/>
<path d="M-62 190 C-84 206 -84 226 -80 240 M62 190 C84 206 84 226 80 240" fill="none" stroke="{mid}" stroke-width="30"/>
<g transform="translate(0 268) scale(1.45)"><path d="{hrt}" fill="{rd}"/></g>
<path d="M-40 306 Q-20 288 -8 304 M40 306 Q20 288 8 304" fill="none" stroke="{ink}" stroke-width="22"/>
<path d="M-40 306 Q-20 288 -8 304 M40 306 Q20 288 8 304" fill="none" stroke="{w}" stroke-width="13"/>
</g>'''
glare = f'''<g fill="{w}" fill-opacity=".5"><path d="M{X0} 430 L{X0} 330 L{X0+62} {Y0} L{X0+150} {Y0} Z"/><path d="M{X1} 700 L{X1} 750 L{X0+90} {Y1} L{X0+52} {Y1} Z"/></g>
<path d="M{X0} {Y0} H{X1} V{Y1} M{X1} {Y0} L{X1+D-3} {Y0-28}" stroke="{w}" stroke-width="5" fill="none" stroke-linejoin="round"/>
<path d="M{X1} 560 L{X1-34} 596 L{X1-22} 640 L{X1-58} 684 M{X1-34} 596 L{X1-62} 588" stroke="{w}" stroke-width="5" fill="none" stroke-linejoin="round"/>'''
svg(block + man + glare)

# ---------- tumbler cutout ----------
m = Image.new('L', (src.width, src.height), 0); md = ImageDraw.Draw(m)
L = [(724, 324), (722, 416), (724, 500)]; R = [(1344, 324), (1347, 416), (1344, 500)]
for y in range(600, 1701, 100):
    row = np.where(a[y].min(axis=1) < 110)[0]; L.append((row.min() + 3, y)); R.append((row.max() - 3, y))
for y in range(1716, 1781, 8):
    row = np.where(a[y].max(axis=1) < 80)[0]
    if len(row): L.append((row.min() + 3, y - 2)); R.append((row.max() - 3, y - 2))
topc = [(x, 317 - 4 * (1 - ((x - 1034) / 310) ** 2)) for x in range(724, 1345, 20)]
md.polygon(topc + R + L[::-1], fill=255)
m = m.filter(ImageFilter.GaussianBlur(1.3))
tb = src.convert('RGBA'); tb.putalpha(m); tb = tb.crop(m.point(lambda v: 255 if v > 100 else 0).getbbox())
th = 528; tw = round(tb.width * th / tb.height); tb = tb.resize((tw, th), Image.LANCZOS)
TX, TY = M, 996 - th
im.paste(tb, (TX, TY), tb)

# ---------- captions ----------
cx = TX + tw + 32
for y, l, wt in [(534, 'St. Dwynwen,', 600), (576, 'patron saint of', 400), (618, 'lovers in Wales.', 400), (660, 'January 25 is', 400), (702, 'her feast day.', 400),
                 (822, 'Her suitor froze', 600), (864, 'solid. Your drink', 600), (906, 'can relate.', 600)]:
    text(cx, y, l, body(34, wt), INK)

# ---------- three wishes ----------
text(M, 1086, 'In the legend, an angel iced him. Then, three wishes:', body(34, 600), FOG)
fog, dp = hx(FOG), hx(DEEP)
C = [M, 364, 664]
g1 = f'''<g transform="translate({C[0]-8} 1126)"><path d="M8 0 H108 V44 C108 70 92 70 92 52 C92 40 78 40 78 56 V82 C78 100 60 100 60 82 V62 C60 48 44 48 44 62 C44 78 26 78 26 60 C26 50 8 56 8 40 Z" fill="{fog}"/><path d="M93 82 C80 100 82 112 93 112 C104 112 106 100 93 82 Z" fill="{fog}"/></g>'''
g2 = f'''<g transform="translate({C[1]+7} 1126)"><g transform="translate(46 50) scale(1.5)"><path d="{hrt}" fill="{fog}"/></g><g transform="translate(92 66) scale(1.5)"><path d="{hrt}" fill="{hx(RED)}" stroke="{dp}" stroke-width="5"/></g></g>'''
g3 = f'''<g transform="translate({C[2]} 1126)"><circle cx="56" cy="70" r="37" fill="none" stroke="{fog}" stroke-width="12"/><path d="M38 6 H74 L84 18 L56 40 L28 18 Z" fill="{fog}"/><path d="M4 108 L108 6" stroke="{dp}" stroke-width="26"/><path d="M4 108 L108 6" stroke="{hx(RED)}" stroke-width="12" stroke-linecap="round"/></g>'''
svg(g1 + g2 + g3)
for x, h, l in [(C[0], 'Thaw him', 'Generous.'), (C[1], 'Help true lovers', 'Still generous.'), (C[2], 'Never marry', 'One for herself.')]:
    text(x, 1294, h, body(36, 600), FOG)
    text(x, 1336, l, body(32), FOG)

# ---------- logo ----------
mono = Image.open('assets/hh-monogram-white-140.png').convert('RGBA')
mh = 32; mono = mono.resize((round(mono.width * mh / mono.height), mh), Image.LANCZOS)
tint = Image.new('RGBA', mono.size, FOG + (255,)); tint.putalpha(mono.split()[3])
im.paste(tint, (M, 1408), tint); text(M + mono.width + 12, 1435, 'Hex & Hollow', body(30, 600), FOG)
im.save(os.environ['PIN_OUT'], 'JPEG', quality=88, optimize=True)
