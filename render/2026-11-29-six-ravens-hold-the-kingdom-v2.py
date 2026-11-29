# Hex & Hollow topical pin: the Tower of London's ravens.
# Topical, photo-free, no link. Type-led top on a pale stone field; a drawn battlement runs
# full bleed across the lower part of the pin, its crenellated top as one hard edge, with six
# ravens (gi:raven, Lorc) perched on six merlons, each merlon numbered 1 to 6 so the count
# reads at a glance. The wall face carries the short body copy.
# v2: each raven's rounded base is cut flat and seated on its merlon (no gap); copy tightened
# to the sources; source line up to 32 px.
# Palette for the topic: pale Portland stone field, dark ragstone wall, raven ink, oxblood
# crown red for the headline only.
# Facts: Historic Royal Palaces, The Ravens page: legend says the kingdom and the Tower will
# fall if the six resident ravens ever leave. Wikipedia, Ravens of the Tower of London: at
# least six captive ravens are kept (eight in 2025); flight feathers on one wing are clipped so
# they can only fly short distances; the Tower's official historian believes the raven
# mythology is likely a Victorian flight of fantasy; the earliest known depictions of ravens
# at the Tower date from 1883.
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from PIL import Image, ImageDraw, ImageFont
from lib.icons import icon

W, H, M = 1000, 1500, 64
S = 2
FIELD = (221, 214, 201)    # pale Portland stone
WALL = (52, 56, 64)        # dark ragstone
INK = (22, 23, 28)         # ravens
RED = (128, 30, 36)        # headline, oxblood
SUB = (62, 60, 58)         # subline on the pale field
TXT = (230, 225, 214)      # body on the wall
DIM = (170, 168, 162)      # small text on the wall


def font(fam, wt, size):
    return ImageFont.truetype(f'assets/fonts/{fam}-latin-{wt}-normal.woff', size * S)


def P(x, y):
    return (round(x * S), round(y * S))


big = Image.new('RGB', (W * S, H * S), FIELD)
d = ImageDraw.Draw(big)


# ------------------------------------------------------------------ headline
HF = font('bodoni-moda', 700, 110)
y = 76
for line in ['Six ravens are', 'holding up', 'the kingdom']:
    d.text(P(M, y), line, font=HF, fill=RED, anchor='la')
    y += 116

# ------------------------------------------------------------------ subline
SF = font('inter', 400, 36)
y += 62
for line in ['Legend says that if the Tower of London’s', 'ravens ever leave, the Tower and the', 'kingdom will fall.']:
    d.text(P(M, y), line, font=SF, fill=SUB, anchor='la')
    y += 50
SUB_BOTTOM = y

# ------------------------------------------------------------------ battlement
TOP = 830          # merlon tops
CREN = 900         # crenel floor, where the wall face begins
MW, GW = 112, 48   # merlon and crenel widths
N = 6
span = N * MW + (N - 1) * GW
x0 = (W - span) // 2
d.rectangle([P(0, CREN), P(W, H)], fill=WALL)
merlons = []
for i in range(N):
    mx = x0 + i * (MW + GW)
    d.rectangle([P(mx, TOP), P(mx + MW, CREN)], fill=WALL)
    merlons.append(mx)
# the outer crenels run to the pin's edges, so the wall bleeds both sides symmetrically

NF = font('inter', 600, 32)
for i, mx in enumerate(merlons):
    d.text(P(mx + MW / 2, (TOP + CREN) / 2 + 2), str(i + 1), font=NF, fill=DIM, anchor='mm')

# ------------------------------------------------------------------ wall copy
BF = font('inter', 400, 38)
BF2 = font('inter', 500, 38)
y = CREN + 64
for line in ['So the Tower keeps at least six, plus', 'spares, and trims the flight feathers', 'on one wing so they can’t fly far.']:
    d.text(P(M, y), line, font=BF2, fill=TXT, anchor='la')
    y += 54
y += 62
for line in ['The Tower’s own historian thinks the', 'legend is likely Victorian. The oldest', 'known picture of them there is from 1883.']:
    d.text(P(M, y), line, font=BF, fill=DIM, anchor='la')
    y += 54
COPY_BOTTOM = y

FY = H - M - 32
FF = font('inter', 400, 32)
d.text(P(W - M, FY), 'Sources: Historic Royal Palaces, Wikipedia', font=FF, fill=DIM, anchor='ra')

im = big.resize((W, H), Image.LANCZOS).convert('RGBA')

# ------------------------------------------------------------------ ravens
RS = 150
rav = icon('gi:raven', RS, INK)
bbox = rav.getbbox()
rav = rav.crop(bbox)
CUT = 12  # trim the rounded base flat so it sits square on the stone
rav = rav.crop((0, 0, rav.width, rav.height - CUT))
for mx in merlons:
    rx = mx + (MW - rav.width) // 2
    ry = TOP - rav.height
    im.alpha_composite(rav, (rx, ry))

logo = Image.open('assets/hh-monogram-white-140.png').convert('RGBA')
LH = 40
logo = logo.resize((round(logo.width * LH / logo.height), LH), Image.LANCZOS)
tint = Image.new('RGBA', logo.size, DIM + (255,))
tint.putalpha(logo.getchannel('A'))
im.alpha_composite(tint, (M, FY - 4))

print('subline bottom', SUB_BOTTOM, 'raven top', TOP - rav.height, 'copy bottom', COPY_BOTTOM, 'footer', FY,
      'raven size', rav.size, file=sys.stderr)
im.convert('RGB').save(os.environ.get('PIN_OUT', 'out.jpg'), quality=82, optimize=True)
