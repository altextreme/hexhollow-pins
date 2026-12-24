# Hex & Hollow pin, 2026-12-24: 2007 turns 20. Stretch first.
# Topic: nine emo and pop-punk-era albums released in 2007, so each turns 20 on its date in 2027. US release dates
# from Wikipedia (List of 2007 albums, plus each album's own article): Infinity on High Feb 6, Cities Feb 20,
# Lies for the Liars May 22, Riot! Jun 12, A Lesson in Romantics Jul 10, Paper Walls Jul 17,
# Even If It Kills Me Sep 18, So Wrong, It's Right Sep 25, Chase This Light Oct 16.
# Product: 4636715274 Still Emo. Now Stretching First sweatshirt (clean cutout of the white mockup,
# photos/4636715274-2.jpg). Skeleton: type-led headline top on the print's red, a drawn backbone down the center as
# the year (one vertebra per month, February to October, to scale by day), album labels on both sides, cream band
# at the foot with the payoff left and the sweatshirt cutout right. Tall 1000 x 2100 (nine entries). Link pin.
import datetime as dt
import math
import os
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter

W, H, M = 1000, 2100, 64
SS = 2


def font(w, size):
    return ImageFont.truetype(f'assets/fonts/barlow-condensed-latin-{w}-normal.woff', size)


def mix(a, b, t):
    return tuple(int(a[i] * (1 - t) + b[i] * t) for i in range(3))


# ---- palette from the mockup ----
src = Image.open('photos/4636715274-2.jpg').convert('RGB')
pa = np.asarray(src).astype(int)
art = pa[700:1340, 760:1320].reshape(-1, 3)
red = art[(art[:, 0] > 130) & (art[:, 1] < 60)]
crm = art[(art.min(1) > 170)]
RED = tuple(int(v) for v in np.median(red, 0))
CREAM = tuple(int(v) for v in np.median(crm, 0))
INK = tuple(int(v) for v in np.median(pa[1500:1600, 900:1100].reshape(-1, 3), 0))
FIELD = mix(RED, INK, 0.10)
SOFT = mix(CREAM, FIELD, 0.10)
print('palette', RED, CREAM, INK, FIELD)

# ---- sweatshirt cutout: flood the white from the corners, keep the dark garment, choke ----
bg = Image.fromarray(((pa.max(2) < 120) * 255).astype(np.uint8), 'L')
bg = bg.filter(ImageFilter.MaxFilter(3))
for xy in ((0, 0), (2047, 0), (0, 2047), (2047, 2047)):
    if bg.getpixel(xy) == 0:
        ImageDraw.floodfill(bg, xy, 128)
solid = Image.fromarray(np.where(np.asarray(bg) == 128, 0, 255).astype(np.uint8), 'L')
solid = solid.filter(ImageFilter.MedianFilter(9)).filter(ImageFilter.MinFilter(7))
box = solid.getbbox()
cut = src.copy()
cut.putalpha(solid.filter(ImageFilter.GaussianBlur(1.2)))
cut = cut.crop(box)

BAND = 1640
im = Image.new('RGB', (W * SS, H * SS), FIELD)
d = ImageDraw.Draw(im)
d.rectangle((0, BAND * SS, W * SS, H * SS), fill=CREAM)


def S(*v):
    return tuple(x * SS for x in v)


# ---- backbone ----
CX = 512
Y0, PX = 482, 4.02                       # y of Feb 1, pixels per day
D0 = dt.date(2027, 2, 1)


def yy(m, day):
    return Y0 + (dt.date(2027, m, day) - D0).days * PX


def cx(y):                               # a slight natural sway
    return CX + 13 * math.sin((y - Y0) / 1100 * 2 * math.pi)


def bez(p0, p1, p2, p3, n=26):
    return [tuple((1 - t) ** 3 * p0[i] + 3 * (1 - t) ** 2 * t * p1[i] + 3 * (1 - t) * t * t * p2[i] + t ** 3 * p3[i]
                  for i in range(2)) for t in (k / n for k in range(n + 1))]


def vertebra(top, bot, c, hw):
    """Front view: a waisted body with flared rims and a short process each side."""
    h = bot - top
    r = []
    r += bez((c - hw + 14, top), (c - hw / 2, top + 5), (c + hw / 2, top + 5), (c + hw - 14, top))
    r += bez((c + hw - 14, top), (c + hw + 6, top - 1), (c + hw + 6, top + 20), (c + hw - 8, top + 30))
    r += bez((c + hw - 8, top + 30), (c + hw - 17, top + h / 2), (c + hw - 17, bot - h / 2), (c + hw - 8, bot - 30))
    r += bez((c + hw - 8, bot - 30), (c + hw + 6, bot - 20), (c + hw + 6, bot + 1), (c + hw - 14, bot))
    r += bez((c + hw - 14, bot), (c + hw / 2, bot - 5), (c - hw / 2, bot - 5), (c - hw + 14, bot))
    r += bez((c - hw + 14, bot), (c - hw - 6, bot + 1), (c - hw - 6, bot - 20), (c - hw + 8, bot - 30))
    r += bez((c - hw + 8, bot - 30), (c - hw + 17, bot - h / 2), (c - hw + 17, top + h / 2), (c - hw + 8, top + 30))
    r += bez((c - hw + 8, top + 30), (c - hw - 6, top + 20), (c - hw - 6, top - 1), (c - hw + 14, top))
    d.polygon([S(x, y) for x, y in r], fill=CREAM)
    my = top + h * 0.5
    for s in (-1, 1):                    # transverse processes
        x0 = c + s * (hw - 24)
        p = bez((x0, my - 22), (x0 + s * 24, my - 16), (x0 + s * 30, my - 20), (x0 + s * 46, my - 15))
        p += bez((x0 + s * 46, my - 15), (x0 + s * 62, my - 8), (x0 + s * 60, my + 18), (x0 + s * 44, my + 14))
        p += bez((x0 + s * 44, my + 14), (x0 + s * 28, my + 8), (x0 + s * 18, my + 16), (x0, my + 22))
        d.polygon([S(x, y) for x, y in p], fill=CREAM)


MONTHS = ['FEB', 'MAR', 'APR', 'MAY', 'JUN', 'JUL', 'AUG', 'SEP', 'OCT']
fm = font(800, 40 * SS)
DISC = mix(FIELD, INK, 0.42)
for i, name in enumerate(MONTHS):
    a = yy(2 + i, 1)
    b = yy(3 + i, 1)
    c = cx((a + b) / 2)
    vertebra(a + 6, b - 6, c, 66)
    if i < len(MONTHS) - 1:              # disc between bones
        cc = cx(b)
        d.rounded_rectangle(S(cc - 44, b - 5, cc + 44, b + 5), 5 * SS, fill=DISC)
    d.text(S(c, (a + b) / 2), name, font=fm, fill=FIELD, anchor='mm')

# ---- albums ----
ALBUMS = [
    (2, 6, 'L', 'Infinity on High', 'Fall Out Boy'),
    (2, 20, 'R', 'Cities', 'Anberlin'),
    (5, 22, 'L', 'Lies for the Liars', 'The Used'),
    (6, 12, 'R', 'Riot!', 'Paramore'),
    (7, 10, 'L', 'A Lesson in Romantics', 'Mayday Parade'),
    (7, 17, 'R', 'Paper Walls', 'Yellowcard'),
    (9, 18, 'L', 'Even If It Kills Me', 'Motion City Soundtrack'),
    (9, 25, 'R', 'So Wrong, It’s Right', 'All Time Low'),
    (10, 16, 'L', 'Chase This Light', 'Jimmy Eat World'),
]
bone = Image.fromarray(((np.asarray(im).astype(int).sum(2) > 520) * 255).astype(np.uint8), 'L')
INKS, CREAMS = Image.new('RGB', im.size, INK), Image.new('RGB', im.size, CREAM)
fd, fa, fb = font(700, 34 * SS), font(700, 39 * SS), font(500, 34 * SS)
MN = {2: 'Feb', 5: 'May', 6: 'Jun', 7: 'Jul', 9: 'Sep', 10: 'Oct'}
for m, day, side, album, band in ALBUMS:
    y = yy(m, day)
    s = -1 if side == 'L' else 1
    c = cx(y)
    dot = c + s * 58
    end = CX + s * 124
    ty = y - 18 if (m, day) == (9, 18) else y      # lift this label clear of the October one
    lm = Image.new('L', im.size, 0)                # the leader turns ink where it crosses bone
    ImageDraw.Draw(lm).line([S(dot, y), S(end, ty)], fill=255, width=4 * SS)
    im.paste(Image.composite(INKS, CREAMS, bone), (0, 0), lm)
    d.ellipse(S(dot - 11, y - 11, dot + 11, y + 11), fill=INK, outline=CREAM, width=4 * SS)
    tx = CX + s * 134
    an = 'rs' if side == 'L' else 'ls'
    d.text(S(tx, ty + 12), f'{MN[m]} {day}', font=fd, fill=CREAM, anchor=an)
    d.text(S(tx, ty + 53), album, font=fa, fill=CREAM, anchor=an)
    d.text(S(tx, ty + 89), band, font=fb, fill=SOFT, anchor=an)

# ---- headline ----
fh = font(800, 164 * SS)
bb = d.textbbox((0, 0), '2007', font=fh, anchor='ls')
d.text((M * SS - bb[0], 186 * SS), '2007 turns 20.', font=fh, fill=CREAM, anchor='ls')
bb = d.textbbox((0, 0), 'S', font=fh, anchor='ls')
d.text((M * SS - bb[0], 334 * SS), 'Stretch first.', font=fh, fill=CREAM, anchor='ls')
d.text(S(M, 404), 'Nine emo-era albums and their 2027 birthdays', font=font(500, 42 * SS), fill=CREAM, anchor='ls')

# ---- foot ----
fp = font(800, 82 * SS)
for i, t in enumerate(['The songs', 'held up.', 'Your knees?']):
    d.text(S(M - 3, BAND + 128 + i * 78), t, font=fp, fill=FIELD if i == 2 else INK, anchor='ls')

im = im.resize((W, H), Image.LANCZOS)
sw = 444
sh = round(cut.height * sw / cut.width)
shirt = cut.resize((sw, sh), Image.LANCZOS)
im.paste(shirt, (W - M - sw + 6, BAND + (H - BAND - sh) // 2), shirt)

d = ImageDraw.Draw(im)
logo = Image.open('assets/hh-monogram-white-140.png').convert('RGBA')
lh = 40
al = logo.getchannel('A').resize((round(logo.width * lh / logo.height), lh), Image.LANCZOS)
im.paste(Image.new('RGB', al.size, INK), (M, H - 64 - lh), al)
d.text((M + al.width + 14, H - 64 - lh / 2), 'Hex & Hollow', font=font(700, 34), fill=INK, anchor='lm')

im.save(os.environ['PIN_OUT'], quality=84, optimize=True)
