# Hex & Hollow pin, 2026-12-18: the St. Agnes' Eve dream ritual (v3: round 2 notes: the eyes leader now ends on the
# face's edge at eye level instead of the chin; pupils sit high so the eyes look up; larger plate; larger tee).
# Topic: folklore held that on St. Agnes' Eve (the night of January 20) a young woman who went to bed without supper,
# lay on her back and looked only upward, never behind or sideways, would see her future love in a dream around
# midnight. John Keats wrote it into "The Eve of St. Agnes" in 1819 (published 1820).
# Sources: Keats, The Eve of St. Agnes, stanza VI ("supperless to bed they must retire, / And couch supine ... /
# Nor look behind, nor sideways, but require / Of Heaven with upward eyes", "the honey'd middle of the night");
# Encyclopedia.com "The Eve of St. Agnes" (St. Agnes's Eve is January 20; fast, lie on your back, love appears in a
# dream); The Chichester Society (written 1819, rites listed).
# Product: listing 4638913870, Pick Your Sin: Lust tarot tee, moth and candle (clean cutout, photos/4638913870-1.jpg).
# Link pin. No icons from the bank: the bed, nightstand and plate are drawn.
import os
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter

W, H = 1000, 1500
M = 64
F = 'assets/fonts/'


def font(name, size):
    return ImageFont.truetype(F + name + '-normal.woff', size)


# ---- palette sampled from the tarot card print ----
tee = Image.open('photos/4638913870-1.jpg').convert('RGB')
card = np.asarray(tee.crop((850, 680, 1200, 1180))).astype(int)
r, g, b = card[..., 0], card[..., 1], card[..., 2]


def med(m, fb):
    return tuple(int(v) for v in np.median(card[m], axis=0)) if m.sum() > 500 else fb


NAVY = med((b > r + 12) & (r < 45), (23, 24, 42))
GOLD = med((r > 150) & (g > 110) & (b < 100) & (r - b > 70), (185, 151, 76))
RED = med((r > 110) & (g < 70) & (b < 70), (127, 30, 38))
CREAM = med((r > 200) & (g > 185) & (b > 150), (228, 219, 205))

FIELD = tuple(min(255, int(v * 1.18 + 4)) for v in NAVY)        # the card's night blue, kept a color
BED = tuple(min(255, int(v * 1.75 + 10)) for v in NAVY)         # mattress and nightstand, one step up
FRAME = tuple(int(GOLD[i] * 0.55 + FIELD[i] * 0.45) for i in range(3))
BLANKET = tuple(min(255, int(v * 1.15)) for v in RED)
INK = CREAM
MUTED = tuple(int(CREAM[i] * 0.74 + FIELD[i] * 0.26) for i in range(3))
BAND = CREAM
BAND_INK = FIELD
BAND_MUTED = tuple(int(FIELD[i] * 0.72 + CREAM[i] * 0.28) for i in range(3))
HAIR = tuple(int(v * 0.55) for v in NAVY)

im = Image.new('RGBA', (W, H), FIELD + (255,))
d = ImageDraw.Draw(im)

BAND_Y = 984
d.rectangle([0, BAND_Y, W, H], fill=BAND)

# ---- hook: headline (top third) ----
hf = font('cormorant-garamond-latin-700', 138)
y = 52
for t in ['Skip dinner.', 'Meet your', 'soulmate.']:
    d.text((M - 4, y), t, font=hf, fill=GOLD)
    y += 118
sub = font('inter-latin-400', 34)
d.text((M, 446), 'The St. Agnes\u2019 Eve ritual, for the night of January 20', font=sub, fill=MUTED)

# ---- drawn diagram: the bed from above ----
bx0, bx1 = 392, 612
by0, by1 = 540, 932
# headboard
d.rectangle([bx0 - 12, by0, bx1 + 12, by0 + 22], fill=FRAME)
# mattress
d.rectangle([bx0, by0 + 22, bx1, by1], fill=BED)
# pillow
d.rounded_rectangle([bx0 + 28, by0 + 40, bx1 - 28, by0 + 128], radius=26, fill=CREAM)
# sleeper's head, face up
hx, hy = (bx0 + bx1) // 2, by0 + 112
d.ellipse([hx - 52, hy - 50, hx + 52, hy + 34], fill=HAIR)
d.ellipse([hx - 31, hy - 26, hx + 31, hy + 42], fill=(222, 196, 170))
for ex in (hx - 13, hx + 13):
    d.ellipse([ex - 5, hy + 1, ex + 5, hy + 11], fill=CREAM)   # whites
    d.ellipse([ex - 3, hy + 1, ex + 3, hy + 7], fill=HAIR)     # pupils high: eyes up
# blanket with the sheet folded over
d.rectangle([bx0, by0 + 186, bx1, by1], fill=BLANKET)
d.rectangle([bx0, by0 + 186, bx1, by0 + 222], fill=CREAM)
# an empty plate beside the bed
pc = (312, by0 + 88)
d.ellipse([pc[0] - 46, pc[1] - 46, pc[0] + 46, pc[1] + 46], fill=CREAM)
d.ellipse([pc[0] - 30, pc[1] - 30, pc[0] + 30, pc[1] + 30], outline=FRAME, width=3)

# ---- callouts ----
num = font('cormorant-garamond-latin-700', 54)
lab = font('inter-latin-500', 32)


def callout(numeral, lines, tx, target, anchor_x, dot=8):
    # the leader runs level from beside the numeral to the target, ending in a dot
    ly = target[1]
    d.text((tx, ly - 34), numeral, font=num, fill=GOLD)
    yy = ly + 30
    for t in lines:
        d.text((tx, yy), t, font=lab, fill=INK)
        yy += 42
    d.line([(anchor_x, ly), (target[0], ly)], fill=GOLD, width=3)
    d.ellipse([target[0] - dot, ly - dot, target[0] + dot, ly + dot], fill=GOLD)


# I: supper, left, to the plate
callout('I', ['No supper.', 'Go to bed', 'hungry.'], M, (pc[0] - 46 - 22, pc[1]), M + 40)
# III: on your back, left, to the blanket
callout('III', ['Lie flat on', 'your back.'], M, (bx0 + 44, 846), M + 78)
# II: eyes, right, to the face
rx = 672
callout('II', ['Eyes up.', 'Never look', 'behind you or', 'sideways.'], rx, (hx + 31, hy + 6), rx - 20, dot=6)

# ---- payoff band ----
tee_rgba = tee.convert('RGBA')
lum = np.asarray(tee.convert('L')).astype(int)
mask = Image.fromarray(((lum > 105).astype(np.uint8) * 255), 'L').copy()  # copy: floodfill needs a writable image
for seed in [(0, 0), (mask.width - 1, 0), (0, mask.height - 1), (mask.width - 1, mask.height - 1)]:
    ImageDraw.floodfill(mask, seed, 128, thresh=0)
bg = (np.asarray(mask) == 128)
alpha = Image.fromarray(np.where(bg, 0, 255).astype(np.uint8), 'L')
alpha = alpha.filter(ImageFilter.MinFilter(9)).filter(ImageFilter.GaussianBlur(1.2))
tee_rgba.putalpha(alpha)
tee_rgba = tee_rgba.crop(tee_rgba.getbbox())
th = 440
tw = int(tee_rgba.width * th / tee_rgba.height)
tee_s = tee_rgba.resize((tw, th), Image.LANCZOS)
tx = W - M - tw
ty = BAND_Y + (H - BAND_Y - th) // 2
im.alpha_composite(tee_s, (tx, ty))

pf = font('cormorant-garamond-latin-700', 60)
d.text((M, BAND_Y + 40), 'IV', font=num, fill=RED)
py = BAND_Y + 104
for t in ['At midnight,', 'they show up', 'in your dream']:
    d.text((M, py), t, font=pf, fill=BAND_INK)
    py += 62
pb = font('inter-latin-400', 32)
py += 18
for t in ['Keats wrote it into', 'The Eve of St. Agnes, 1819.']:
    d.text((M, py), t, font=pb, fill=BAND_MUTED)
    py += 42

# logo
logo = Image.open('assets/hh-monogram-white-140.png').convert('RGBA')
lh = 44
logo = logo.resize((int(logo.width * lh / logo.height), lh), Image.LANCZOS)
la = np.asarray(logo).copy()
la[..., 0], la[..., 1], la[..., 2] = BAND_INK
logo = Image.fromarray(la, 'RGBA')
ly = H - M - lh + 8
im.alpha_composite(logo, (M, ly))
d.text((M + logo.width + 14, ly + 6), 'Hex & Hollow', font=font('inter-latin-500', 32), fill=BAND_INK)

out = os.environ.get('PIN_OUT', 'pins/2026-12-18-st-agnes-eve-v3.jpg')
os.makedirs(os.path.dirname(out) or '.', exist_ok=True)
im.convert('RGB').save(out, 'JPEG', quality=82, optimize=True)
