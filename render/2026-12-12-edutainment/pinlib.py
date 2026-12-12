# Shared helpers for the Dec 12 edutainment pins. ROOT = a clone of altextreme/hexhollow-pins (fonts, photos, logo).
import os
from PIL import Image, ImageDraw, ImageFont, ImageStat
ROOT = os.environ.get('HHP', os.path.expanduser('~/hhp'))
W, H, M, S = 1000, 1500, 64, 2  # S = supersample factor
def font(family, weight, size):
    return ImageFont.truetype(f'{ROOT}/assets/fonts/{family}-latin-{weight}-normal.woff', int(size*S))
def photo(name): return Image.open(f'{ROOT}/photos/{name}.jpg').convert('RGB')
def sample(img, box):  # median colour of a region (x0,y0,x1,y1)
    return tuple(int(v) for v in ImageStat.Stat(img.crop(box)).median)
def canvas(field): 
    im = Image.new('RGB', (W*S, H*S), field); return im, ImageDraw.Draw(im)
def text(d, xy, s, f, fill, anchor='la'): d.text((xy[0]*S, xy[1]*S), s, font=f, fill=fill, anchor=anchor)
def tw(d, s, f): return d.textlength(s, font=f)/S
def fit(d, lines, family, weight, maxw, start):
    sz = start
    while max(tw(d, l, font(family, weight, sz)) for l in lines) > maxw: sz -= 2
    return sz
def finish(im, out, mono_y, tint=None):
    o = im.resize((W, H), Image.LANCZOS)
    mono = Image.open(f'{ROOT}/assets/hh-monogram-white-140.png').convert('RGBA'); mono.thumbnail((48, 48))
    if tint:
        r, g, b, a = mono.split(); mono = Image.merge('RGBA', (r.point(lambda v: tint[0]*v//255), g.point(lambda v: tint[1]*v//255), b.point(lambda v: tint[2]*v//255), a))
    o.paste(mono, (W - M - mono.width, mono_y), mono)
    o.save(out, quality=86)
    small = o.resize((180, 270), Image.LANCZOS); small.save(out.replace('.jpg', '-feed180.png'))
    return o
def contrast(c1, c2):
    def L(c):
        def ch(v):
            v /= 255; return v/12.92 if v <= 0.03928 else ((v+0.055)/1.055)**2.4
        return 0.2126*ch(c[0])+0.7152*ch(c[1])+0.0722*ch(c[2])
    a, b = sorted([L(c1), L(c2)], reverse=True); return (a+0.05)/(b+0.05)
