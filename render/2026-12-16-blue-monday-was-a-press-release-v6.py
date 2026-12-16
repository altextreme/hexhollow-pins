# Hex & Hollow edutainment pin (draft Dec 16 2026, for early to mid January): Blue Monday was a press release.
# No-link pin (the product is shown, the pin carries no Etsy link). 1000 x 1500: one visual (the formula)
# with 7 labelled terms, so 2:3 serves it.
# Skeleton: type and the dissected formula up top on a blue-black field, lifestyle photo of the
# Still Here, Somehow tee (listing 4611527727, photos/4611527727-1.jpg) full bleed across the bottom
# with one hard edge. Caption sits on the photo's plain wall.
# Palette: field is the tee's black pushed blue for the concept; cream and red from the print.
# Facts (Wikipedia "Blue Monday (date)"; EBSCO Research Starters "Blue Monday (pseudoscience)"):
# first declared 24 Jan 2005 in a Sky Travel press release under Cliff Arnall's name; usually the third
# Monday of January. 2009 release variables: W weather, D debt, d monthly salary, T time since Christmas,
# Q time since failing New Year's resolutions, M low motivation, Na need to take action. Formula as
# printed: [W + (D - d)] x TQ / M x NA. Neuroscientist Dean Burnett called it "farcical" (2013).
import os

from PIL import Image, ImageDraw, ImageFont

W, H, M = 1000, 1500, 72
S = 2
FIELD = (28, 32, 41)        # the tee's black, nudged toward the jeans blue
CREAM = (232, 220, 203)     # print cream
DIM = (182, 188, 202)       # labels and dek on the field
RED = (214, 64, 64)         # print red, lifted; the strike only
INK = (30, 30, 36)          # caption on the photo's wall


def font(fam, wt, size):
    return ImageFont.truetype(f'assets/fonts/{fam}-latin-{wt}-normal.woff', round(size * S))


def P(x, y):
    return (round(x * S), round(y * S))


big = Image.new('RGB', (W * S, H * S), FIELD)
d = ImageDraw.Draw(big)


def text(x, y, s, f, fill, anchor='la'):
    d.text(P(x, y), s, font=f, fill=fill, anchor=anchor)


def tw(s, f):
    return d.textlength(s, font=f) / S


# ------------------------------------------------------------------ headline (hook, top)
HF = font('anton', 400, 100)
text(M - 2, 22, 'BLUE MONDAY WAS', HF, CREAM)
text(M - 2, 124, 'A PRESS RELEASE', HF, CREAM)
SF = font('archivo', 400, 32)
text(M, 280, 'From a 2005 Sky Travel campaign.', SF, DIM, anchor='lm')

# brand mark, right end of the dek line
logo = Image.open('assets/hh-monogram-white-140.png').convert('RGBA')
lh = 32
logo = logo.resize((round(logo.width * lh / logo.height) * S, lh * S), Image.LANCZOS)
tint = Image.new('RGBA', logo.size, DIM + (255,))
tint.putalpha(logo.getchannel('A'))
WF = font('archivo', 600, 30)
wm = 'Hex & Hollow'
wx = W - M - tw(wm, WF)
big.paste(tint, P(wx - logo.width / S - 12, 280 - lh / 2), tint)
text(wx, 280, wm, WF, DIM, anchor='lm')

# ------------------------------------------------------------------ the formula, dissected
FF = font('ibm-plex-mono', 600, 58)
LBL = font('archivo', 400, 30)
num = '[W + (D − d)] × TQ'
den = 'M × Na'
cx = W / 2
NUM_Y = 508
nw = tw(num, FF)
nx0 = M + 12                     # formula flush left; the verdict takes the right column


def char_x(sstr, i, f, x0):
    return x0 + (tw(sstr[:i], f) + tw(sstr[:i + 1], f)) / 2


text(nx0, NUM_Y, num, FF, CREAM, anchor='lm')
bar_w = nw + 24
bar_l = nx0 - 12
bar_r = bar_l + bar_w
BAR_Y = NUM_Y + 46
d.line([P(bar_l, BAR_Y), P(bar_r, BAR_Y)], fill=CREAM, width=4 * S)
DEN_Y = BAR_Y + 48
dw = tw(den, FF)
dx0 = (bar_l + bar_r) / 2 - dw / 2
text(dx0, DEN_Y, den, FF, CREAM, anchor='lm')

GLYPH_TOP = NUM_Y - 36
TIERS = [442, 400, 358]
ups = [(1, 0, 'weather', 'c'), (6, 1, 'debt', 'c'), (10, 0, 'salary', 'c'),
       (16, 1, 'time since Christmas', 'r'), (17, 2, 'time since you quit resolutions', 'r')]
for i, tier, lab, al in ups:
    x = char_x(num, i, FF, nx0)
    ty = TIERS[tier]
    if al == 'c':
        d.line([P(x, ty + 18), P(x, GLYPH_TOP)], fill=DIM, width=2 * S)
        text(x, ty, lab, LBL, CREAM, anchor='mm')
    else:
        d.line([P(x, ty), P(x, GLYPH_TOP)], fill=DIM, width=2 * S)
        text(x - 12, ty, lab, LBL, CREAM, anchor='rm')

LOW = DEN_Y + 36
mx = char_x(den, 0, FF, dx0)
nax = char_x(den, 5, FF, dx0)
LAB_Y = LOW + 18
d.line([P(mx, LOW), P(mx, LAB_Y)], fill=DIM, width=2 * S)
text(mx - 12, LAB_Y, 'low motivation', LBL, CREAM, anchor='rm')
d.line([P(nax, LOW), P(nax, LAB_Y)], fill=DIM, width=2 * S)
text(nax + 12, LAB_Y, 'need to take action', LBL, CREAM, anchor='lm')

# the verdict: the fraction "equals" a red NOT REAL MATH, centred on the bar
text(bar_r + 24, BAR_Y - 4, '=', FF, CREAM, anchor='lm')
VF = font('anton', 400, 38)
vx = bar_r + 24 + tw('=', FF) + 18
assert vx + tw('NOT REAL', VF) <= W - M, vx + tw('NOT REAL', VF)
text(vx, BAR_Y - 24, 'NOT REAL', VF, RED, anchor='lm')
text(vx, BAR_Y + 24, 'MATH', VF, RED, anchor='lm')

# ------------------------------------------------------------------ photo, full bleed across the bottom, whole tee in frame
TOPP = 700
src = Image.open('photos/4611527727-1.jpg').convert('RGB')
ph = H - TOPP
crop_h = round(src.width * ph / W)          # 972 source px; the tee runs from about y 210 to 1076, ~45 px clear each end
cy0 = 166
photo = src.crop((0, cy0, src.width, cy0 + crop_h)).resize((W * S, ph * S), Image.LANCZOS)
big.paste(photo, P(0, TOPP))

out = big.resize((W, H), Image.LANCZOS)
out.save(os.environ.get('PIN_OUT', 'pins/2026-12-16-blue-monday-was-a-press-release-v6.jpg'), 'JPEG',
         quality=82, optimize=True, progressive=True)
