# Pin v2: Iceland's Yule Cat. Folklore leads: a flat, drawn-in-code scene of the giant cat peering at a lit farmhouse
# window in the snow, with the linked sweatshirt (Etsy 4626864100, photo 2 flat lay) shown smaller below.
# Facts as v1: Smithsonian Magazine (Yule Cat, 2016); Wikipedia "Yule cat" (new clothes by Christmas Eve; wool work).
import sys, math; sys.path.insert(0, sys.path[0])
from pinlib import *
OUT = sys.argv[1] if len(sys.argv) > 1 else 'yule-cat-v2.jpg'
CREAM = (236, 226, 198); RED = (232, 86, 70); FIELD = (20, 24, 44); DIM = (150, 160, 190)
SKY = (30, 36, 66); HILL = (22, 26, 48); SNOW = (218, 224, 234); SNOW_SH = (180, 190, 210)
MOON = (236, 226, 198); CAT = (10, 10, 14); EYE = (246, 184, 66); WALL = (122, 44, 36); GLOW = (255, 206, 112)
im, d = canvas(FIELD)
IH = 620
il = Image.new('RGB', (W*S, IH*S), SKY); g = ImageDraw.Draw(il)   # the scene is drawn on its own layer, clipped to IH
def P(*pts): return [(x*S, y*S) for x, y in pts]
def ell(cx, cy, rx, ry, fill, dd=None): (dd or g).ellipse([(cx-rx)*S, (cy-ry)*S, (cx+rx)*S, (cy+ry)*S], fill=fill)
ell(640, 205, 168, 168, MOON)
g.polygon(P((0, 470), (150, 430), (320, 452), (470, 418), (1000, 448), (1000, IH), (0, IH)), fill=HILL)
# the cat sits behind the snow line, towering over the house: haunches, chest, head, ears
ell(700, 600, 250, 190, CAT)                                     # haunches
ell(650, 430, 160, 170, CAT)                                     # chest
ell(610, 262, 132, 112, CAT)                                     # head
ell(530, 296, 50, 40, CAT); ell(690, 296, 50, 40, CAT)           # cheeks
g.polygon(P((496, 216), (500, 92), (580, 170)), fill=CAT)        # left ear
g.polygon(P((640, 168), (722, 96), (726, 222)), fill=CAT)        # right ear
# tail wrapping round the haunch
def bez(p0, p1, p2, p3, t):
    u = 1 - t
    return tuple(u**3*a + 3*u*u*t*b + 3*u*t*t*c + t**3*e for a, b, c, e in zip(p0, p1, p2, p3))
for k in range(121):  # a thick, smooth S-curve of overlapping discs
    x, y = bez((860, 560), (990, 540), (990, 380), (918, 330), k/120)
    ell(x, y, 21 - 5*k/120, 21 - 5*k/120, CAT)
# eyes, slit pupils turned down toward the lit window
for ex in (560, 662):
    ell(ex, 262, 34, 21, EYE)
    ell(ex - 14, 268, 6, 15, CAT)
# farmhouse, small against the cat
HX0, HX1, HB = 92, 330, 560
g.rectangle([HX0*S, 478*S, HX1*S, HB*S], fill=WALL)
g.polygon(P((HX0 - 20, 482), ((HX0 + HX1)/2, 384), (HX1 + 20, 482)), fill=CAT)
g.polygon(P((HX0 - 20, 482), ((HX0 + HX1)/2, 384), (HX1 + 20, 482), (HX1 + 20, 470), ((HX0 + HX1)/2, 373), (HX0 - 20, 470)), fill=SNOW)
g.rectangle([160*S, 496*S, 216*S, 542*S], fill=GLOW)
g.line([(188*S, 496*S), (188*S, 542*S)], fill=WALL, width=5*S); g.line([(160*S, 519*S), (216*S, 519*S)], fill=WALL, width=5*S)
g.rectangle([256*S, 506*S, 296*S, HB*S], fill=(70, 26, 22))
g.polygon(P((0, 548), (180, 556), (420, 540), (640, 560), (860, 546), (1000, 552), (1000, IH), (0, IH)), fill=SNOW)
g.polygon(P((0, 592), (260, 586), (520, 598), (1000, 588), (1000, IH), (0, IH)), fill=SNOW_SH)
im.paste(il, (0, 0)); d = ImageDraw.Draw(im)
# headline
lines = ['Iceland’s Christmas', 'cat eats people']
sz = fit(d, lines, 'dm-serif-display', 400, W - 2*M, 104)
HF = font('dm-serif-display', 400, sz); y = IH + 36
for l in lines: text(d, (M, y), l, HF, CREAM); y += sz*1.02
print('headline', sz, 'ends', y)
# verdict
top = int(y + 52); mid = W//2
LF = font('inter', 600, 26); BF = font('dm-serif-display', 400, 84)
text(d, (M, top), 'NEW CLOTHES', LF, DIM); text(d, (M, top + 36), 'Spared', BF, CREAM)
text(d, (mid + 24, top), 'NO NEW CLOTHES', LF, DIM); text(d, (mid + 24, top + 36), 'Dinner', BF, RED)
d.line([(mid*S, (top + 4)*S), (mid*S, (top + 128)*S)], fill=DIM, width=2*S)
# product + body
PY = top + 176; PS = 250
sw = photo('4626864100-1').crop((280, 240, 1000, 960)).resize((PS*S, PS*S), Image.LANCZOS)
im.paste(sw, (M*S, PY*S))
TF = font('inter', 500, 38); bx = M + PS + 36
body = ['Kids who finished the autumn', 'wool work earned new clothes.', 'Everyone else met the Yule Cat.']
by = PY + (PS - len(body)*50)/2 + 4
for l in body: text(d, (bx, by), l, TF, CREAM); by += 50
print('product', PY, PY + PS, 'body widest', bx + max(tw(d, l, TF) for l in body))
text(d, (M, 1424), 'Source: Smithsonian Magazine; Icelandic folklore', font('inter', 400, 24), DIM)
finish(im, OUT, 1412, tint=CREAM)
