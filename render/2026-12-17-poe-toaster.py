# Hex & Hollow pin, 2026-12-17: the Poe Toaster.
# Topic: for decades someone left three roses and cognac at Edgar Allan Poe's Baltimore grave in the early hours of
# January 19, his birthday. Last authentic visit 2009 (his 200th birthday); declared over in 2012; never identified.
# Sources: Smithsonian Magazine "Who Was the Poe Toaster? We Still Have No Idea" (three red roses and a bottle of
# cognac, between midnight and 6 a.m., roses thought to honor Poe, Virginia and Maria Clemm, ended 2009);
# NPR, Jan 19 2012 (half-filled bottle, Jeff Jerome declares it over); Wikipedia "Poe Toaster" (last visit 2009,
# bicentennial; bottle left unfinished).
# Product: listing 4587520183, Raven Skull tee "Some Things Just Stay With You" (clean cutout, photos/4587520183-2.jpg).
# No-link pin. Icons: gi:rose, gi:brandy-bottle (Lorc, game-icons.net, CC BY 3.0).
import os, sys
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__))))
from lib.icons import icon

W, H = 1000, 1500
M = 64
F = 'assets/fonts/'
def font(name, size):
    return ImageFont.truetype(F + name + '-normal.woff', size)

# ---- palette sampled from the print on the white mockup ----
tee = Image.open('photos/4587520183-2.jpg').convert('RGB')
a = np.asarray(tee).astype(int)
r, g, b = a[..., 0], a[..., 1], a[..., 2]
red_px = (r > 120) & (r - g > 70) & (r - b > 60)
cream_px = (r > 200) & (r < 245) & (r - b > 15) & (g > 180)
RED = tuple(int(v) for v in np.median(a[red_px], axis=0)) if red_px.sum() > 500 else (171, 40, 41)
CREAM = tuple(int(v) for v in np.median(a[cream_px], axis=0)) if cream_px.sum() > 500 else (223, 206, 179)
FIELD = tuple(int(v * 0.30) for v in RED)                 # the print's red, taken deep
LEDGE = tuple(int(v * 0.17) for v in RED)                 # darker step for the grave ledge
ROSE = tuple(min(255, int(v * 1.32 + 20)) for v in RED)   # the print's red, lifted to read on the field
BONE = tuple(min(255, v + 18) for v in CREAM)             # headline ink
MUTED = tuple(int(BONE[i] * 0.72 + FIELD[i] * 0.28) for i in range(3))

im = Image.new('RGBA', (W, H), FIELD + (255,))
d = ImageDraw.Draw(im)

# ---- hook: eyebrow + headline (top third) ----
eb = font('inter-latin-600', 30)
d.text((M, 62), 'BALTIMORE, EVERY JANUARY 19', font=eb, fill=ROSE, spacing=0)
hf = font('playfair-display-latin-900', 104)
lines = [[('Someone toasted', BONE)], [('Poe\u2019s grave for', BONE)], [('decades. ', BONE), ('Nobody', ROSE)],
         [('knows who.', ROSE)]]
y = 108
for runs in lines:
    x = M - 4
    for t, c in runs:
        d.text((x, y), t, font=hf, fill=c)
        x += d.textlength(t, font=hf)
    y += 112

# ---- drawn diagram: what was left on the grave ----
cap = font('inter-latin-500', 32)
d.text((M, 588), 'Left before dawn. The roses are thought to be for:', font=cap, fill=MUTED)

ledge_top = 830
d.rectangle([0, ledge_top, W, ledge_top + 34], fill=LEDGE + (255,))
colw = (W - 2 * M) // 4  # 218
items = [
    ('gi:rose', ROSE, 'Edgar', 'the poet'),
    ('gi:rose', ROSE, 'Virginia', 'his wife'),
    ('gi:rose', ROSE, 'Maria', 'her mother'),
    ('gi:brandy-bottle', BONE, 'Cognac', 'left half full'),
]
lab1 = font('inter-latin-600', 34)
lab2 = font('inter-latin-400', 30)
for i, (iid, col, l1, l2) in enumerate(items):
    cx = M + colw * i + colw // 2
    size = 170
    ic = icon(iid, size, col)
    # sit each icon on the ledge
    bbox = ic.getbbox()
    by = ledge_top - bbox[3] - 6
    im.alpha_composite(ic, (cx - size // 2, by))
    w1 = d.textlength(l1, font=lab1)
    w2 = d.textlength(l2, font=lab2)
    d.text((cx - w1 / 2, ledge_top + 56), l1, font=lab1, fill=BONE)
    d.text((cx - w2 / 2, ledge_top + 100), l2, font=lab2, fill=MUTED)

# ---- payoff + product ----
tee_rgba = tee.convert('RGBA')
lum = np.asarray(tee.convert('L')).astype(int)
bgish = (lum > 105).astype(np.uint8) * 255
# flood fill the background from the corners so the cream print stays opaque
mask = Image.fromarray(bgish, 'L')
ff = mask.copy()
for seed in [(0, 0), (ff.width - 1, 0), (0, ff.height - 1), (ff.width - 1, ff.height - 1)]:
    ImageDraw.floodfill(ff, seed, 128, thresh=0)
bg = (np.asarray(ff) == 128)
alpha = Image.fromarray(np.where(bg, 0, 255).astype(np.uint8), 'L')
alpha = alpha.filter(ImageFilter.MinFilter(9)).filter(ImageFilter.GaussianBlur(1.2))  # choke, no white rim
tee_rgba.putalpha(alpha)
tee_rgba = tee_rgba.crop(tee_rgba.getbbox())
tw = 450
th = int(tee_rgba.height * tw / tee_rgba.width)
tee_s = tee_rgba.resize((tw, th), Image.LANCZOS)
tx = W - M - tw + 30
ty = H - th - 40
im.alpha_composite(tee_s, (tx, ty))

pf = font('inter-latin-600', 36)
pb = font('inter-latin-400', 32)
px, py = M, 1070
for t in ['The last visit', 'came in 2009,', 'his 200th', 'birthday.']:
    d.text((px, py), t, font=pf, fill=BONE); py += 46
py += 22
for t in ['The visitor was', 'never identified.']:
    d.text((px, py), t, font=pb, fill=MUTED); py += 42

# logo
logo = Image.open('assets/hh-monogram-white-140.png').convert('RGBA')
lh = 44
logo = logo.resize((int(logo.width * lh / logo.height), lh), Image.LANCZOS)
la = np.asarray(logo).copy()
la[..., 0], la[..., 1], la[..., 2] = BONE
logo = Image.fromarray(la, 'RGBA')
ly = H - M - lh + 8
im.alpha_composite(logo, (M, ly))
d.text((M + logo.width + 14, ly + 6), 'Hex & Hollow', font=font('inter-latin-500', 30), fill=BONE)

out = os.environ.get('PIN_OUT', 'pins/2026-12-17-poe-toaster.jpg')
os.makedirs(os.path.dirname(out) or '.', exist_ok=True)
im.convert('RGB').save(out, 'JPEG', quality=82, optimize=True)
