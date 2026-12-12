# Pin: 2006 emo albums turn 21 in 2027 (sequel to "Your Emo Albums Can Legally Drink").
# Links Etsy 4636721308 (The Eyeliner's Still Dramatic sweatshirt), photo 1.
# Release months: idobi Radio "26 Albums Turning 20 in 2026" (If Only You Were Lonely Feb 28 2006, Louder Now Apr 25 2006);
# Wikipedia (Decemberunderground Jun 6 2006; The Devil and God Are Raging Inside Me Nov 21 2006 US);
# Spin review (The Black Parade Oct 23 2006; US Oct 24). Months only, so the US/UK day split doesn't matter.
import sys; sys.path.insert(0, sys.path[0])
from pinlib import *
OUT = sys.argv[1] if len(sys.argv) > 1 else 'emo-21.jpg'
FIELD = (40, 19, 22); CREAM = (238, 226, 206); RED = (226, 64, 60); DIM = (186, 156, 152)
im, d = canvas(FIELD)
PH = 600
ph = photo('4636721308-1').crop((0, 366, 1254, 366 + int(1254*PH/W))).resize((W*S, PH*S), Image.LANCZOS)
im.paste(ph, (0, 0))
lines = ['Your 2006 emo albums', 'turn 21 next year']
sz = fit(d, lines, 'anton', 400, W - 2*M, 120)
HF = font('anton', 400, sz); y = PH + 40
for l in lines: text(d, (M, y), l, HF, CREAM); y += sz*1.12
print('headline', sz, 'ends', y)
rows = [('FEB', 'If Only You Were Lonely', 'Hawthorne Heights'),
        ('APR', 'Louder Now', 'Taking Back Sunday'),
        ('JUN', 'Decemberunderground', 'AFI'),
        ('OCT', 'The Black Parade', 'My Chemical Romance'),
        ('NOV', 'The Devil and God Are Raging Inside Me', 'Brand New')]
MF = font('anton', 400, 46); AF = font('inter', 600, 36); BF = font('inter', 400, 28)
ry = y + 36; COL = M + 120
for mo, al, band in rows:
    text(d, (M, ry - 4), mo, MF, RED)
    text(d, (COL, ry), al, AF, CREAM)
    text(d, (COL, ry + 46), band, BF, DIM)
    ry += 94
print('rows end', ry, 'widest', max(tw(d, r[1], AF) for r in rows) + COL)
text(d, (M, 1424), 'Sources: idobi Radio, Spin, Wikipedia (release dates)', font('inter', 400, 24), DIM)
finish(im, OUT, 1412, tint=CREAM)
print('contrast cream', round(contrast(CREAM, FIELD), 1), 'red', round(contrast(RED, FIELD), 1), 'dim', round(contrast(DIM, FIELD), 1))
