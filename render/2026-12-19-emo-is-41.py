# Hex & Hollow pin, 2026-12-19: emo's family tree, as a cassette tape timeline.
# Topic: counting from Washington, D.C.'s 1985 Revolution Summer, emo is 41 in 2026.
# Waves: 1985 D.C. (Rites of Spring, who rejected the label); 1999 the Midwest (American Football's debut,
# Polyvinyl, Sept 14 1999; The Get Up Kids' Something to Write Home About, Sept 28 1999); 2006 the mall / MySpace
# era (The Black Parade, Oct 23 2006); 2014 the revival (The Hotelier's Home, Like Noplace Is There, 2014; Modern
# Baseball named as era-defining).
# Sources: Wikipedia Rites of Spring and Revolution Summer (music); NME "The beginner's guide to the evolution of
# emo"; Polyvinyl Records; Wikipedia Something to Write Home About, The Black Parade, Emo revival.
# Product: listing 4611527435, We Got Older. The Playlist Didn't. cassette sweatshirt (lifestyle photo, full bleed
# across the bottom with a hard top edge). No-link pin. No icons from the bank: the reels are drawn.
import os
import numpy as np
from PIL import Image, ImageDraw, ImageFont

W, H = 1000, 1500
M = 64
F = 'assets/fonts/'


def font(name, size):
    return ImageFont.truetype(F + name + '-normal.woff', size)


photo = Image.open('photos/4611527435-1.jpg').convert('RGB')
a = np.asarray(photo).astype(int)


def med(x0, y0, x1, y1):
    return tuple(int(v) for v in np.median(a[y0:y1, x0:x1].reshape(-1, 3), axis=0))


COFFEE = med(150, 450, 260, 600)      # the iced coffee
HEART = med(425, 390, 455, 415)       # the print's red heart
CREAM = med(470, 370, 620, 395)       # the print's cassette label
WOOD = med(990, 340, 1190, 355)       # the ladder

FIELD = tuple(int(v * 0.30) for v in COFFEE)                      # espresso, still clearly brown
TAPE = tuple(int(v * 0.62) for v in COFFEE)                       # magnetic tape brown
RED = tuple(min(255, int(v * 1.45)) for v in HEART)               # heart red, lifted to read on espresso
INK = CREAM
TAN = WOOD
MUTED = tuple(int(CREAM[i] * 0.72 + FIELD[i] * 0.28) for i in range(3))

im = Image.new('RGBA', (W, H), FIELD + (255,))
d = ImageDraw.Draw(im)

# ---- hook: headline, top third ----
big = font('anton-latin-400', 236)
d.text((M - 6, 22), 'EMO IS 41.', font=big, fill=INK)
mid = font('anton-latin-400', 112)
d.text((M - 2, 300), 'IT WAS NEVER A', font=mid, fill=TAN)
d.text((M - 2, 300 + 122), 'PHASE.', font=mid, fill=TAN)
# subline sits beside PHASE. on the same baseline band
subf = font('archivo-narrow-latin-500', 32)
sx = M + d.textlength('PHASE.', font=mid) + 34
d.text((sx, 300 + 122 + 22), 'Counting from Washington, D.C.\u2019s', font=subf, fill=MUTED)
d.text((sx, 300 + 122 + 22 + 40), 'Revolution Summer, 1985', font=subf, fill=MUTED)

# ---- the tape: a spine with four reels, one per wave ----
SPY = 620
d.rectangle([0, SPY - 5, W, SPY + 5], fill=TAPE)
colw = 226
stops = [
    ('1985', 'D.C. punk', ['Rites of Spring', 'hated the label']),
    ('1999', 'The Midwest', ['The Get Up Kids,', 'American Football']),
    ('2006', 'The mall', ['MySpace,', 'The Black Parade']),
    ('2014', 'The revival', ['The Hotelier,', 'Modern Baseball']),
]
yf = font('anton-latin-400', 66)
ef = font('archivo-narrow-latin-700', 36)
bf = font('archivo-narrow-latin-500', 30)


def reel(cx, cy, r, ring, hub):
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=ring)
    d.ellipse([cx - r + 9, cy - r + 9, cx + r - 9, cy + r - 9], fill=FIELD)
    d.ellipse([cx - 13, cy - 13, cx + 13, cy + 13], fill=hub)
    for k in range(6):
        ang = k * np.pi / 3
        x = cx + np.cos(ang) * 13
        y = cy + np.sin(ang) * 13
        d.ellipse([x - 4, y - 4, x + 4, y + 4], fill=FIELD)


for i, (yr, era, lines) in enumerate(stops):
    x = M + i * colw
    reel(x + 30, SPY, 30, RED, INK)
    y = SPY + 54
    d.text((x, y), yr, font=yf, fill=INK)
    y += 92
    d.text((x, y), era, font=ef, fill=TAN)
    y += 48
    for ln in lines:
        d.text((x, y), ln, font=bf, fill=MUTED)
        y += 38

# ---- photo: full bleed across the bottom, hard top edge ----
PY = 1010
ph_h = H - PY
src_h = int(photo.width * ph_h / W)
top = 240
crop = photo.crop((0, top, photo.width, top + src_h)).resize((W, ph_h), Image.LANCZOS)
im.paste(crop, (0, PY))

# ---- logo, right side of the field above the photo ----
logo = Image.open('assets/hh-monogram-white-140.png').convert('RGBA')
lh = 42
logo = logo.resize((int(logo.width * lh / logo.height), lh), Image.LANCZOS)
la = np.asarray(logo).copy()
la[..., 0], la[..., 1], la[..., 2] = MUTED
logo = Image.fromarray(la, 'RGBA')
wf = font('archivo-narrow-latin-500', 32)
wm = 'Hex & Hollow'
tw = d.textlength(wm, font=wf)
lx = W - M - tw - 12 - logo.width
ly = 940
im.alpha_composite(logo, (int(lx), ly))
d.text((lx + logo.width + 12, ly + 3), wm, font=wf, fill=MUTED)

out = os.environ.get('PIN_OUT', 'pins/2026-12-19-emo-is-41.jpg')
os.makedirs(os.path.dirname(out) or '.', exist_ok=True)
im.convert('RGB').save(out, 'JPEG', quality=82, optimize=True)
