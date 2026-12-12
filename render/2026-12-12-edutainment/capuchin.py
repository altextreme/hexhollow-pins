# Pin: Rome's Capuchin Crypt. Links Etsy 4588006310 (Awake and Unafraid skeleton mug), photo 1 (lifestyle).
# Facts: Smithsonian Magazine, "Decorated With 4,000 Skeletons, This Roman Church Will Have You Pondering Your Own
# Mortality": almost 4,000 friars; "Even the ornate chandeliers are made out of bones"; the sign reads
# "What you are now we used to be; what we are now you will be." (Wikipedia gives 3,700 or 4,000, hence "almost".)
import sys; sys.path.insert(0, sys.path[0])
from pinlib import *
OUT = sys.argv[1] if len(sys.argv) > 1 else 'capuchin.jpg'
FIELD = (31, 33, 42); BONE = (238, 230, 214); RED = (222, 74, 66); DIM = (160, 162, 176)
im, d = canvas(FIELD)
BOX = (0, 275, 1180, 1052)  # the Awake and Unafraid mug only; the listing doesn't sell the second mug in this photo
PH = round((BOX[3]-BOX[1])*W/(BOX[2]-BOX[0]))
src = photo('4588006310-1')  # 2048 square; keep both mugs and the steam
ph = src.crop(BOX).resize((W*S, PH*S), Image.LANCZOS)
im.paste(ph, (0, 0))
text(d, (M, PH + 44), 'THE SIGN IN ROME’S CAPUCHIN CRYPT', font('inter', 600, 26), RED)
lines = ['“What you are now', 'we used to be.', 'What we are now', 'you will be.”']
sz = fit(d, lines, 'cormorant-garamond', 700, W - 2*M, 100)
HF = font('cormorant-garamond', 700, sz); y = PH + 86
for i, l in enumerate(lines):
    x = M - (tw(d, '“', HF) if i == 0 else 0)  # hang the opening quote mark outside the margin
    text(d, (x, y), l, HF, BONE); y += sz*0.96
print('headline', sz, 'ends', y)
TF = font('inter', 500, 44); by = y + 46
for l in ['Almost 4,000 friars rest here. Even', 'the chandeliers are made of bones.']:
    text(d, (M, by), l, TF, BONE); by += 58
print('body ends', by)
text(d, (M, 1424), 'Source: Smithsonian Magazine', font('inter', 400, 24), DIM)
finish(im, OUT, 1412, tint=BONE)
print('contrast bone', round(contrast(BONE, FIELD), 1), 'red', round(contrast(RED, FIELD), 1), 'dim', round(contrast(DIM, FIELD), 1))
