# Pin: La Befana. Links Etsy 4587517884 (witchy black cat tumbler), photo 1 cut out of its white background.
# Facts: italia.it, Italy's official tourism site ("Epiphany in Italy: Befana, meaning and traditions"):
# she flies on her broomstick the night between 5 and 6 January and fills stockings with sweets or coal.
import sys; sys.path.insert(0, sys.path[0])
from pinlib import *
from PIL import ImageFilter
OUT = sys.argv[1] if len(sys.argv) > 1 else 'befana.jpg'
FIELD = (22, 40, 29); GOLD = (218, 178, 98); CREAM = (240, 228, 196); DIM = (160, 172, 150)
im, d = canvas(FIELD)
# headline, type-led top
lines = ['In Italy, a witch', 'fills the stockings']
sz = fit(d, lines, 'gloock', 400, W - 2*M, 120)
HF = font('gloock', 400, sz); y = 70
for l in lines: text(d, (M, y), l, HF, CREAM); y += sz*1.04
print('headline', sz, 'ends', y)
# tumbler cutout: flood the white studio background from the corners, keep everything else
src = photo('4587517884-1').crop((700, 300, 1350, 1990))
mask = Image.new('L', src.size, 255)
from PIL import ImageDraw as _D
work = src.copy()
for c in [(0, 0), (src.width-1, 0), (0, src.height-1), (src.width-1, src.height-1)]:
    _D.floodfill(work, c, (255, 0, 255), thresh=28)
mk = Image.eval(Image.eval(work.split()[1], lambda v: 0), lambda v: 0)
m = Image.new('L', src.size, 0)
px = work.load(); mp = m.load()
for yy in range(src.height):
    for xx in range(src.width):
        if px[xx, yy] != (255, 0, 255): mp[xx, yy] = 255
# below the lid, the tumbler is a dark convex body: fill each row between its first and last dark pixel,
# which drops the light studio shadow without eating the edge highlights
sp = src.load()
lid_end = None
for yy in range(src.height):
    dark = [xx for xx in range(src.width) if sum(sp[xx, yy]) / 3 < 110]
    if len(dark) > src.width*0.3:
        if lid_end is None: lid_end = yy
        for xx in range(src.width): mp[xx, yy] = 255 if dark[0] <= xx <= dark[-1] else 0
    elif lid_end is not None:
        for xx in range(src.width): mp[xx, yy] = 0
m = m.filter(ImageFilter.MinFilter(3)).filter(ImageFilter.GaussianBlur(1))
bb = m.getbbox(); src = src.crop(bb); m = m.crop(bb)
TH = 800; TW = int(TH*src.width/src.height)
src = src.resize((TW*S, TH*S), Image.LANCZOS); m = m.resize((TW*S, TH*S), Image.LANCZOS)
TX, TY = W - M - TW, 360
im.paste(src, (TX*S, TY*S), m)
print('tumbler', TX, TY, TW, TH)
# the date, left column, optically level with the art band
text(d, (M, 530), 'THE NIGHT OF', font('inter', 600, 26), DIM)
NF = font('gloock', 400, 300)
text(d, (M - 8, 560), '5', NF, GOLD)
text(d, (M, 890), 'January', font('gloock', 400, 72), GOLD)
# body
TF = font('inter', 500, 44); by = 1208
for l in ['La Befana arrives by broomstick.', 'Behave and you get sweets.', 'Don’t, and it’s coal.']:
    text(d, (M, by), l, TF, CREAM); by += 58
print('body ends', by)
text(d, (M, 1424), 'Source: italia.it, Italy’s official tourism site', font('inter', 400, 24), DIM)
finish(im, OUT, 1412, tint=CREAM)
print('contrast cream', round(contrast(CREAM, FIELD), 1), 'gold', round(contrast(GOLD, FIELD), 1), 'dim', round(contrast(DIM, FIELD), 1))
