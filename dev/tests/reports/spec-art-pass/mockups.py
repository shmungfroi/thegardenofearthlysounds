"""Annotated diagrams for framework-v1.md, drawn over the measurement screenshots.
They are sketches of the proposals, not renders of built code. Run: python3 mockups.py (from this folder)."""
import os
from PIL import Image, ImageDraw, ImageFont
H = os.path.dirname(os.path.abspath(__file__)); R = os.path.join(H, '..', '..', '..', '..')
F = lambda n, s: ImageFont.truetype(os.path.join(R, 'fonts', n), s)
OUT = lambda s: ImageFont.truetype(os.path.join(R, 'fonts', 'Outfit-Regular.ttf'), s)
GOLD, IVORY, INK, PANEL, ENC, MUTED = (232, 196, 110), (236, 226, 200), (11, 9, 6), (21, 18, 11), (159, 212, 232), (156, 146, 124)
shot = lambda n: Image.open(os.path.join(H, 'shots', n + '.png')).convert('RGB')
def note(d, xy, text, size=13, fill=IVORY, anchor='la'):
    f = OUT(size); l, t, r, b = d.textbbox(xy, text, font=f, anchor=anchor)
    d.rounded_rectangle((l - 6, t - 4, r + 6, b + 4), 5, fill=INK, outline=(93, 85, 70)); d.text(xy, text, font=f, fill=fill, anchor=anchor)
def dash(d, a, b, fill, w=1, on=6, off=4):
    (x1, y1), (x2, y2) = a, b; n = int(max(abs(x2 - x1), abs(y2 - y1)) // (on + off)) + 1
    for i in range(n):
        s = i * (on + off); e = s + on
        if x1 == x2: d.line((x1, min(y1 + s, y2), x1, min(y1 + e, y2)), fill=fill, width=w)
        else: d.line((min(x1 + s, x2), y1, min(x1 + e, x2), y1), fill=fill, width=w)
def box(d, r, fill, w=1):
    l, t, rr, b = r; dash(d, (l, t), (rr, t), fill, w); dash(d, (l, b), (rr, b), fill, w); dash(d, (l, t), (l, b), fill, w); dash(d, (rr, t), (rr, b), fill, w)
def arch(d, cx, cy, s, n=None, col=ENC, w=2):
    """one gate: arch, leaf, sill; s = px per map unit of the gate drawing"""
    hw = (5.4 if n else 3.6) * s; top = cy - 5 * s; base = cy + 5.2 * s
    d.line((cx - hw, base, cx - hw, cy - 1.6 * s + hw * 0), fill=col, width=w); d.line((cx + hw, base, cx + hw, cy - 1.6 * s), fill=col, width=w)
    d.arc((cx - hw, cy - 1.6 * s - hw, cx + hw, cy - 1.6 * s + hw), 180, 360, fill=col, width=w)
    d.line((cx - hw * 1.5, base, cx + hw * 1.5, base), fill=col, width=w)
    if n: d.text((cx, cy + 1.2 * s), str(n), font=OUT(int(6.4 * s)), fill=col, anchor='mm')
    else: d.line((cx, top, cx, base), fill=col, width=max(1, w - 1))

# 1. the safe box (desktop, card open)
im = shot('1-orch-label-over-wall-desktop-card-nationalorch'); d = ImageDraw.Draw(im)
box(d, (216, 88, 992, 846), GOLD)
note(d, (224, 96), 'Safe box: enlarged names stay inside it (6 px clear of the wall, the card, the header band and the gutter)', 13, GOLD)
d.line((1052, 470, 965, 470), fill=GOLD, width=2); d.polygon([(965, 470), (975, 464), (975, 476)], fill=GOLD)
note(d, (952, 520), 'now: 50 px past the wall and under the card; proposed: the name leans in', 13, anchor='ra')
d.line((212, 468, 300, 468), fill=GOLD, width=2); d.polygon([(300, 468), (290, 462), (290, 474)], fill=GOLD)
note(d, (224, 520), 'same rule on the left: “…ONAL DANCE FOR PIANO” is cut by the frame today', 13)
im.save(os.path.join(H, 'mockups', 'mock-1-safe-box-desktop.png'))

# 1b. phone
im = shot('1-orch-label-over-wall-phone390-card-nationalorch').resize((780, 1688), Image.LANCZOS).crop((0, 60, 780, 720)); d = ImageDraw.Draw(im)
box(d, (8, 2 * 80 - 60, 2 * 366, 2 * 330 - 60), GOLD, 2)
note(d, (20, 2 * 86 - 60), 'Safe box on a phone: below the spire names, left of the gate lane', 20, GOLD)
note(d, (20, 600), 'now: three names cross the wall, one runs 45 px off the screen, one touches ORCHESTRA', 19)
im.save(os.path.join(H, 'mockups', 'mock-1-safe-box-phone.png'))

# 2. ladder: its own column (option b)
src = shot('2-zoom-controls-desktop-spire-orch'); im = src.copy(); d = ImageDraw.Draw(im)
lad = src.crop((1322, 674, 1424, 886))
d.rectangle((1310, 57, 1440, 900), fill=INK); d.line((1310, 57, 1310, 900), fill=(58, 50, 34), width=1)
ld = ImageDraw.Draw(lad); ld.rectangle((0, 0, 101, 211), fill=(15, 13, 9))          # clear the measurement marks, then redraw the control plainly
im.paste(lad, (1322, 674)); d.rounded_rectangle((1324, 676, 1422, 884), 14, fill=(15, 13, 9), outline=(58, 50, 34))
for i, (cx, s) in enumerate(((1353, '+'), (1393, '–'))): d.ellipse((cx - 17, 685, cx + 17, 719), fill=IVORY); d.text((cx, 701), s, font=OUT(20), fill=INK, anchor='mm')
for i, t in enumerate(('Garden', 'Spire', 'Storey', 'Lantern', 'Voice')):
    y = 741 + i * 30; cur = t == 'Spire'
    if cur: d.rounded_rectangle((1332, y - 14, 1413, y + 14), 8, fill=GOLD)
    d.ellipse((1342, y - 4, 1350, y + 4), outline=INK if cur else (109, 99, 80), fill=INK if cur else None, width=2); d.text((1359, y), t, font=OUT(13), fill=INK if cur else MUTED, anchor='lm')
dash(d, (1290, 82), (1290, 900), IVORY, 2, 7, 2)
for y in (112, 660): arch(d, 1290, y, 1.6)
note(d, (1040, 120), 'the wall and its gates: always left of the column', 13, ENC)
note(d, (1040, 620), 'option b: the ladder stands in its own column;', 13, GOLD); note(d, (1040, 644), 'the map ends at the column, so nothing runs under it', 13, GOLD)
im.save(os.path.join(H, 'mockups', 'mock-2-ladder-column-desktop.png'))

# 3. gates on a phone: now, and the two size options
src = shot('3-gates-phone390-home'); Z = 3; W, Hh = 150, 250
now = src.crop((390 - W, 280, 390, 280 + Hh)).resize((W * Z, Hh * Z), Image.LANCZOS)
im = Image.new('RGB', (W * Z * 3 + 80, Hh * Z + 90), INK); d = ImageDraw.Draw(im)
im.paste(now, (20, 70)); d.text((20, 20), 'Now', font=F('PoiretOne-Regular.ttf', 30), fill=IVORY); d.text((20, 52), 'arch 4.3 × 6.2 px · tap area about 10 × 11 px · 1.6 px from the edge', font=OUT(12), fill=MUTED)
ys = [318.3, 343.2, 350.8, 370.9, 417.5, 441.6, 497.9]; cnt = [5, 1, 2, 2, 1, 1, 1]
def panel(x0, title, sub, sep, hit_h):
    d.text((x0, 20), title, font=F('PoiretOne-Regular.ttf', 30), fill=IVORY); d.text((x0, 52), sub, font=OUT(12), fill=MUTED)
    d.rectangle((x0, 70, x0 + W * Z, 70 + Hh * Z), fill=(8, 7, 5), outline=(40, 35, 24))
    sp = (x0 + 40 * Z, 70 + 8 * Z, x0 + 92 * Z, 70 + 196 * Z); d.rounded_rectangle(sp, 30, fill=(70, 47, 22)); d.text(((sp[0] + sp[2]) // 2, sp[3] - 150), 'ORCHESTRA', font=OUT(15), fill=(232, 160, 80), anchor='mm')
    wx = x0 + (W - 30) * Z; dash(d, (wx, 70 + 10 * Z), (wx, 70 + 240 * Z), IVORY, 2, 9, 3)
    d.line((x0 + W * Z - 1, 70, x0 + W * Z - 1, 70 + Hh * Z), fill=(93, 85, 70))
    groups = []
    for y, c in zip(ys, cnt):
        if groups and y - groups[-1][-1][0] < sep: groups[-1].append((y, c))
        else: groups.append([(y, c)])
    for G in groups:
        y = sum(g[0] for g in G) / len(G); n = sum(g[1] for g in G); cy = 70 + (y - 280) * Z
        box(d, (wx - 22 * Z, cy - hit_h / 2 * Z, wx + 22 * Z, cy + hit_h / 2 * Z), (120, 110, 90))
        arch(d, wx, cy, 1.15 * Z, n if n > 1 else None, w=3)
    d.text((wx, 70 + 244 * Z), '30 px', font=OUT(12), fill=MUTED, anchor='mm')
panel(40 + W * Z, 'Option a · 44 × 44', 'gates closer than 44 px stand as one numbered gate', 44, 44)
panel(60 + W * Z * 2, 'Option b · 44 × 24 (recommended)', 'gates closer than 24 px stand as one numbered gate', 24, 24)
d.text((20, Hh * Z + 74), 'Sketch at 3× from shots/3-gates-phone390-home.png. Dashed boxes are the tap areas (never drawn in the page). Arch 8.3 × 12 px, the size it already has on a laptop.', font=OUT(12), fill=MUTED)
im.save(os.path.join(H, 'mockups', 'mock-3-gates-phone.png'))

# 4. Return pill in the header, beside the breadcrumb (option a)
src = shot('4-return-pill-desktop-atsistage-home'); im = src.copy(); d = ImageDraw.Draw(im)
d.rounded_rectangle((520, 13, 1104, 43), 15, fill=INK, outline=(93, 85, 70))
f = OUT(13); x = 536; d.text((x, 28), 'Return to ', font=f, fill=IVORY, anchor='lm'); x += d.textlength('Return to ', font=f)
t = 'Aboriginal and Torres Strait Islander performers on the concert and popular stage'; d.text((x, 28), t, font=f, fill=GOLD, anchor='lm'); x += d.textlength(t, font=f); d.text((x, 28), ' ›', font=f, fill=IVORY, anchor='lm'); d.text((1088, 28), '×', font=OUT(15), fill=(138, 129, 112), anchor='mm')
box(d, (533, 93, 1117, 125), GOLD, 2); note(d, (640, 140), 'now: over the domes (the old place, left in to compare)', 13, GOLD)
note(d, (640, 62), 'option a: in the top bar, after the breadcrumb; it never touches the map', 13)
im.save(os.path.join(H, 'mockups', 'mock-4-return-pill-header.png'))
print('ok')
