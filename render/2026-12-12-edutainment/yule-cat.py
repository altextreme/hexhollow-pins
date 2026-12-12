# Pin: Iceland's Yule Cat. Links Etsy 4626864100 (Elder Emo Quiet Hours black cat sweatshirt), photo 1.
# Facts: Smithsonian Magazine (2016, "Each Christmas, Iceland's Yule Cat Takes Fashion Policing to the Extreme");
# Wikipedia "Yule cat" (new clothes by Christmas Eve, reward for finishing the autumn wool work).
import sys; sys.path.insert(0, sys.path[0])
from pinlib import *
OUT = sys.argv[1] if len(sys.argv) > 1 else 'yule-cat.jpg'
CREAM = (231, 215, 181); RED = (214, 64, 56); FIELD = (50, 33, 26); DIM = (176, 156, 134)
im, d = canvas(FIELD)
# photo: full bleed, hard edge, the cat design and the mug in frame
ph = photo('4626864100-1').crop((0, 170, 1254, 170 + 728)).resize((W*S, 580*S), Image.LANCZOS)
im.paste(ph, (0, 0))
# headline
lines = ['Iceland’s Christmas', 'cat eats people']
sz = fit(d, lines, 'dm-serif-display', 400, W - 2*M, 112)
HF = font('dm-serif-display', 400, sz)
y = 626
for l in lines:
    text(d, (M, y), l, HF, CREAM); y += sz*1.02
print('headline', sz, 'ends', y)
# the two outcomes, drawn as a split verdict
top = 930; mid = W//2
LF = font('inter', 600, 26); BF = font('dm-serif-display', 400, 92)
text(d, (M, top), 'NEW CLOTHES', LF, DIM)
text(d, (M, top + 40), 'Spared', BF, CREAM)
text(d, (mid + 24, top), 'NO NEW CLOTHES', LF, DIM)
text(d, (mid + 24, top + 40), 'Dinner', BF, RED)
d.line([(mid*S, (top+4)*S), (mid*S, (top+140)*S)], fill=DIM, width=2*S)
# body
TF = font('inter', 500, 44)
by = 1162
for l in ['Kids who finished the autumn wool', 'work earned new clothes. Everyone', 'else met the Yule Cat.']:
    text(d, (M, by), l, TF, CREAM); by += 58
print('body ends', by)
text(d, (M, 1424), 'Source: Smithsonian Magazine; Icelandic folklore', font('inter', 400, 24), DIM)
finish(im, OUT, 1412, tint=CREAM)
print('contrast cream', round(contrast(CREAM, FIELD), 1), 'red', round(contrast(RED, FIELD), 1), 'dim', round(contrast(DIM, FIELD), 1))
