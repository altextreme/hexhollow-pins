# Hex & Hollow pin, 2026-12-21: A coin flip beats the groundhog
# Topic: NOAA NCEI graded Punxsutawney Phil's Groundhog Day forecasts: right about 30% of the
# time over the past 10 years (ncei.noaa.gov, "Groundhog Day Forecasts and Climate History").
# Product: 4618215666 Elder Emo, Now With Earlier Bedtime crewneck (lifestyle photo, full-width band).
# Skeleton: type-led top on an oat field sampled from the photo's wall, drawn two-bar chart
# (coin flip vs Phil, 0 to 100%), full-width photo band through the lower middle with hard edges,
# payoff line and logo below. 1000 x 1500.
import os
import numpy as np
from PIL import Image, ImageDraw, ImageFont

W, H, M = 1000, 1500, 64


def font(name, size):
    return ImageFont.truetype(f'assets/fonts/{name}-normal.woff', size)


photo = Image.open('photos/4618215666-1.jpg').convert('RGB')
pa = np.asarray(photo).astype(int)


def med(x0, y0, x1, y1):
    return tuple(int(v) for v in np.median(pa[y0:y1, x0:x1].reshape(-1, 3), 0))


wall = med(20, 20, 150, 150)                      # warm wall behind the model
FIELD = tuple(int(c * 0.95) for c in wall)        # oat, a touch deeper than the wall
INK = med(700, 750, 850, 850)                     # the sweatshirt black
red_mask = (pa[..., 0] > 120) & (pa[..., 1] < 70) & (pa[..., 2] < 70)
RED = tuple(int(v) for v in np.median(pa[red_mask], 0))  # the print's heart red
MUTED = tuple(int(INK[i] * 0.62 + FIELD[i] * 0.38) for i in range(3))
TRACK = tuple(int(INK[i] * 0.14 + FIELD[i] * 0.86) for i in range(3))

im = Image.new('RGBA', (W, H), FIELD + (255,))
d = ImageDraw.Draw(im)

# ---- headline: one sentence, no period ----
hf = font('young-serif-latin-400', 106)
y = 72
for line in ['A coin flip beats', 'the groundhog']:
    d.text((M, y), line, font=hf, fill=INK)
    y += 124

# ---- subline ----
sf = font('libre-franklin-latin-400', 34)
y += 34
for line in ['NOAA checked Punxsutawney Phil’s forecasts',
             'against the last 10 years of U.S. temperatures.',
             'He was right about 30% of the time.']:
    d.text((M, y), line, font=sf, fill=INK)
    y += 46

# ---- drawn chart: share of forecasts right, 0 to 100% ----
lab = font('libre-franklin-latin-700', 34)
num = font('young-serif-latin-400', 84)
axf = font('libre-franklin-latin-400', 30)
x0, x1 = M, W - M - 190           # bar track to 100%; numbers sit in a column right of it
bar_h = 64
rows = [('A coin flip', 0.50, INK), ('Punxsutawney Phil', 0.30, RED)]
cy = y + 40
for label, v, col in rows:
    d.text((x0, cy), label, font=lab, fill=INK)
    by = cy + 50
    d.rectangle([x0, by, x1, by + bar_h], fill=TRACK)
    xe = x0 + int((x1 - x0) * v)
    d.rectangle([x0, by, xe, by + bar_h], fill=col)
    d.text((W - M, by + bar_h // 2), f'{int(v * 100)}%', font=num, fill=col, anchor='rm')
    cy = by + bar_h + 34
# axis labels under the tracks
ay = cy - 14
for v, t in [(0, '0%'), (0.5, '50%'), (1.0, '100% right')]:
    x = x0 + int((x1 - x0) * v)
    anchor = 'la' if v == 0 else ('ma' if v == 0.5 else 'ra')
    d.text((x, ay), t, font=axf, fill=MUTED, anchor=anchor)
chart_bottom = ay + 40

# ---- full-width photo band, hard edges, through the lower middle ----
band_top = chart_bottom + 44
band_h = 380
scale = W / photo.width
ph = photo.resize((W, int(photo.height * scale)), Image.LANCZOS)
src_top = 290  # keeps the moon, ELDER EMO, the bedtime line and the mug icon whole
band = ph.crop((0, src_top, W, src_top + band_h))
im.paste(band, (0, band_top))

# ---- payoff and logo below the band ----
py = band_top + band_h + 40
pf = font('libre-franklin-latin-700', 36)
for line in ['If he sees his shadow, he calls six more weeks', 'of winter and heads back to bed. Relatable.']:
    d.text((M, py), line, font=pf, fill=INK)
    py += 48

logo = Image.open('assets/hh-monogram-white-140.png').convert('RGBA')
lh = 40
logo = logo.resize((int(logo.width * lh / logo.height), lh), Image.LANCZOS)
la = np.asarray(logo).copy()
la[..., 0], la[..., 1], la[..., 2] = MUTED
logo = Image.fromarray(la, 'RGBA')
wf = font('libre-franklin-latin-400', 30)
wm = 'Hex & Hollow'
tw = d.textlength(wm, font=wf)
lx = W - M - tw - 12 - logo.width
ly = py + 16
im.alpha_composite(logo, (int(lx), ly))
d.text((lx + logo.width + 12, ly + lh // 2), wm, font=wf, fill=MUTED, anchor='lm')

out = os.environ.get('PIN_OUT', 'pins/2026-12-21-coin-flip-beats-the-groundhog.jpg')
os.makedirs(os.path.dirname(out) or '.', exist_ok=True)
im.convert('RGB').save(out, 'JPEG', quality=82, optimize=True)
print('band', band_top, band_top + band_h, 'payoff end', py, 'size', os.path.getsize(out))
