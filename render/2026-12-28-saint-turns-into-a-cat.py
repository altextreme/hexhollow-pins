"""St. Agatha the cat saint (February 5, southern French legend). Haloed cat on a washing-line post, Pride tarot tee on
the line. Palette sampled from the tee print (throne red, crown gold, card navy, tile cream). Source: Violet Alford's
tale as retold at Strange History, The Saint Who Became A Cat."""
import io, os
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter
import resvg_py

W, H, M = 1000, 1500, 64
F = 'assets/fonts/'
def disp(s): return ImageFont.truetype(F + 'fraunces-latin-900-normal.woff', s)
def body(s, w=500): return ImageFont.truetype(F + f'dm-sans-latin-{w}-normal.woff', s)

# ---------- palette, from the print ----------
src = Image.open('photos/4638913288-1.jpg').convert('RGB'); a = np.asarray(src).astype(int)
p = a[580:1320, 780:1280].reshape(-1, 3); r, g, b = p.T
red = np.median(p[(r > 120) & (g < 50) & (b < 65)], axis=0)
gold = np.median(p[(r > 180) & (g > 135) & (g < 185) & (b < 95)], axis=0)
navy = np.median(p[(b > r + 14) & (b > 30) & (b < 70)], axis=0)
cream = np.median(p[(r > 225) & (g > 210) & (b > 185)], axis=0)
mul = lambda c, k: tuple(int(np.clip(v * k, 0, 255)) for v in c)
hx = lambda c: '#%02x%02x%02x' % tuple(c)
RED, GOLD, NAVY, CREAM, INK = mul(red, 1.0), mul(gold, 1.12), mul(navy, .95), mul(cream, 1.0), mul(navy, .5)
print('used', *map(hx, (RED, GOLD, NAVY, CREAM, INK)))

im = Image.new('RGB', (W, H), RED)
def svg(inner, S=4):
    s = f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W*S}" height="{H*S}">{inner}</svg>'
    o = Image.open(io.BytesIO(bytes(resvg_py.svg_to_bytes(svg_string=s, width=W*S, height=H*S)))).convert('RGBA')
    o = o.resize((W, H), Image.LANCZOS); im.paste(o, (0, 0), o)
def text(x, y, s, f, fill, anchor='ls'): ImageDraw.Draw(im).text((x, y), s, font=f, fill=fill, anchor=anchor)

# ---------- headline ----------
hf = disp(105)
for i, l in enumerate(['This saint turns', 'into a cat to', 'stop laundry']):
    text(M - 4, 142 + i * 106, l, hf, CREAM); print(l, hf.getlength(l))
for i, l in enumerate(['Do the wash on St. Agatha’s Day,', 'February 5, and she shows up', 'angry. So says a legend from', 'the south of France.']):
    text(M, 456 + i * 44, l, body(33, 500), CREAM); print(l, body(33, 500).getlength(l))

# ---------- post, line, cat ----------
CX, LY, BY = 806, 744, 1290
halo = f'<g transform="translate({CX} 560)"><circle r="160" fill="{hx(GOLD)}"/><circle r="144" fill="none" stroke="{hx(RED)}" stroke-width="5"/></g>'
post = f'<rect x="{CX-32}" y="{LY}" width="64" height="{BY-LY+4}" fill="{hx(NAVY)}"/><rect x="{CX-92}" y="{LY-20}" width="184" height="42" fill="{hx(NAVY)}"/>'
def line(x): return LY + 46 + 14 * np.sin(np.pi * np.clip(x / (CX - 32), 0, 1))
pts = ' '.join(f'{x},{line(x):.1f}' for x in range(-4, CX - 8, 8))
rope = f'<polyline points="{pts}" fill="none" stroke="{hx(CREAM)}" stroke-width="7"/><path d="M{CX+20} {LY+44} Q 920 {LY+62} 1004 {LY+50}" fill="none" stroke="{hx(CREAM)}" stroke-width="7"/>'
c, k, gd, rd = hx(CREAM), hx(INK), hx(GOLD), hx(RED)
cat = f'''<g transform="translate({CX} {LY-20-676*.9}) scale(.9)" stroke-linejoin="round" stroke-linecap="round">
<path d="M-46 660 C -160 660 -160 760 -122 810 C -98 846 -116 890 -154 876" fill="none" stroke="{c}" stroke-width="40"/>
<path d="M-46 660 C -160 660 -160 760 -122 810 C -98 846 -116 890 -154 876" fill="none" stroke="{k}" stroke-width="29"/>
<path d="M-62 540 C -92 590 -104 640 -88 676 L 88 676 C 104 640 92 590 62 540 Z" fill="{k}" stroke="{c}" stroke-width="6"/>
<path d="M-98 470 L -112 356 L -40 408 Q 0 396 40 408 L 112 356 L 98 470 C 104 536 62 578 0 578 C -62 578 -104 536 -98 470 Z" fill="{k}" stroke="{c}" stroke-width="6"/>
<path d="M-92 438 L -97 384 L -60 412 Z M92 438 L 97 384 L 60 412 Z" fill="{rd}"/>
<path d="M-80 462 L -18 490 Q -26 520 -50 518 Q -76 512 -80 462 Z M80 462 L 18 490 Q 26 520 50 518 Q 76 512 80 462 Z" fill="{gd}"/>
<ellipse cx="-44" cy="498" rx="6" ry="17" fill="{k}"/><ellipse cx="44" cy="498" rx="6" ry="17" fill="{k}"/>
<path d="M-13 526 L 13 526 L 0 540 Z" fill="{rd}"/>
<path d="M0 540 L 0 548 M-26 562 Q -12 546 0 548 Q 12 546 26 562" fill="none" stroke="{c}" stroke-width="5"/>
<path d="M-54 536 L -128 522 M-54 546 L -126 552 M54 536 L 128 522 M54 546 L 126 552" stroke="{c}" stroke-width="4"/>
<path d="M-34 612 L -34 676 M34 612 L 34 676" stroke="{c}" stroke-width="5"/>
<path d="M-50 676 a 17 13 0 0 1 34 0 M16 676 a 17 13 0 0 1 34 0" fill="{k}" stroke="{c}" stroke-width="5"/>
</g>'''
def sock(x, y, s=1):
    return f'''<g transform="translate({x} {y}) scale({s})"><path d="M0 0 H62 V120 Q62 150 40 168 L-6 204 Q-34 222 -50 200 Q-64 178 -40 160 L0 126 Z" fill="{c}"/>
<rect x="0" y="22" width="62" height="16" fill="{hx(NAVY)}"/><rect x="0" y="52" width="62" height="16" fill="{hx(NAVY)}"/></g>'''
svg(halo + rope + post + sock(902, LY + 52) + cat)

# ---------- tee on the line ----------
dark = Image.fromarray(((a.max(axis=2) < 100) * 255).astype('uint8')).filter(ImageFilter.MedianFilter(7))
pad = Image.new('L', (dark.width + 2, dark.height + 2), 0); pad.paste(dark, (1, 1)); ImageDraw.floodfill(pad, (0, 0), 128)
sil = np.asarray(pad)[1:-1, 1:-1] != 128
mask = Image.fromarray((sil * 255).astype('uint8')).filter(ImageFilter.MedianFilter(9)).filter(ImageFilter.MinFilter(7)).filter(ImageFilter.GaussianBlur(1.4))
bb = mask.point(lambda v: 255 if v > 128 else 0).getbbox()
tee = src.convert('RGBA'); tee.putalpha(mask); tee = tee.crop(bb)
tw = 470; th = round(tee.height * tw / tee.width); tee = tee.resize((tw, th), Image.LANCZOS)
TX, TY = M, LY + 48
im.paste(tee, (TX, TY), tee); print('tee', tw, th, TY + th)
def peg(x, y): return f'<rect x="{x-9}" y="{y-24}" width="18" height="56" rx="3" fill="{hx(GOLD)}"/><rect x="{x-9}" y="{y-2}" width="18" height="5" fill="{hx(NAVY)}"/>'
svg(peg(TX + tw * .345, line(TX + tw * .345)) + peg(TX + tw * .655, line(TX + tw * .655)) + peg(933, LY + 57))

# ---------- the way out ----------
d = ImageDraw.Draw(im); d.rectangle((0, BY, W, H), fill=NAVY)
text(M, 1346, 'To get rid of her, yell', body(34, 500), CREAM)
text(M - 2, 1412, '“The cemetery is on fire!”', disp(57), GOLD); print(disp(57).getlength('“The cemetery is on fire!”'))
text(M, 1463, 'That’s where she lives. She’ll run.', body(32, 500), CREAM)
mono = Image.open('assets/hh-monogram-white-140.png').convert('RGBA')
mh = 30; mono = mono.resize((round(mono.width * mh / mono.height), mh), Image.LANCZOS)
tint = Image.new('RGBA', mono.size, CREAM + (255,)); tint.putalpha(mono.split()[3])
lf = body(30, 700); lw = lf.getlength('Hex & Hollow')
text(W - M, 1463, 'Hex & Hollow', lf, CREAM, 'rs')
im.paste(tint, (round(W - M - lw - 12 - mono.width), 1437), tint)
im.save(os.environ['PIN_OUT'], 'JPEG', quality=88, optimize=True)
