# -*- coding: utf-8 -*-
"""Original dress / bridal illustration generators. Pure geometry, no external art."""
import math
from draw import quad, cubic, chain, mirror_x

def _scale(pts, x, y, w, h, bw=100.0, bh=100.0):
    return [(x + px/bw*w, y + py/bh*h) for (px, py) in pts]

def gown_outline(kind='ball'):
    """Symmetric gown as ONE closed outline in a 100x100 box.
    Path: neck center -> right shoulder -> right waist -> right skirt -> hem
    -> left skirt (mirrored) -> left waist -> left shoulder -> neck."""
    bodice_r = chain(
        quad((50, 2), (57, 4), (59, 11)),           # neck to shoulder
        quad((59, 11), (57, 20), (52, 25)),          # shoulder in to underarm
        quad((52, 25), (49, 28), (47.5, 30)),        # waist pinch
    )
    if kind == 'ball':
        skirt_r = chain(
            cubic((47.5, 30), (58, 38), (84, 52), (92, 78)),
            quad((92, 78), (94, 88), (90, 95)),
        )
        hem = quad((90, 95), (50, 101), (10, 95), 40)
    elif kind == 'aline':
        skirt_r = chain(
            cubic((47.5, 30), (54, 44), (66, 62), (74, 88)),
            quad((74, 88), (75, 93), (72, 96)),
        )
        hem = quad((72, 96), (50, 99), (28, 96), 36)
    elif kind == 'mermaid':
        skirt_r = chain(
            cubic((47.5, 30), (56, 44), (60, 58), (57, 70)),
            cubic((57, 70), (66, 80), (76, 86), (80, 94)),
        )
        hem = quad((80, 94), (50, 99), (20, 94), 36)
    else:  # sheath
        skirt_r = chain(
            cubic((47.5, 30), (54, 46), (58, 66), (57, 88)),
            quad((57, 88), (58, 93), (55, 96)),
        )
        hem = quad((55, 96), (50, 97), (45, 96), 20)
    return bodice_r + skirt_r + hem + mirror_x(skirt_r, 50) + mirror_x(bodice_r, 50)

def gown(sheet, cx, top, h, kind='ball', fill='#FFFFFF', outline=None, sash=None, lace=False):
    w = h * (1.0 if kind in ('ball',) else 0.86)
    x, y = cx - w/2, top
    pts = _scale(gown_outline(kind), x, y, w, h)
    sheet.poly(pts, fill=fill, outline=outline, width=3)
    # waist sash
    if sash:
        wy = y + 0.28*h
        sheet.line([(cx - 0.055*w, wy), (cx + 0.055*w, wy)], fill=sash, width=max(5, int(h*0.016)))
        sheet.line(quad((cx + 0.02*w, wy), (cx + 0.05*w, wy + 0.10*h), (cx + 0.04*w, wy + 0.16*h)), fill=sash, width=max(3, int(h*0.010)))
        sheet.line(quad((cx - 0.02*w, wy), (cx - 0.01*w, wy + 0.09*h), (cx - 0.03*w, wy + 0.14*h)), fill=sash, width=max(3, int(h*0.010)))
    if lace:
        # scallop hem
        r = w*0.035
        hy = y + 0.93*h
        xx = cx - 0.34*w
        while xx + 2*r <= cx + 0.34*w:
            sheet.arc([xx, hy - r, xx + 2*r, hy + r], 0, 180, fill=outline or sash or '#C9A45C', width=2)
            xx += 2*r
        # bodice dots
        for i in range(3):
            dx = (i - 1) * w*0.045
            sheet.ellipse([cx+dx-2.4, y+0.10*h-2.4, cx+dx+2.4, y+0.10*h+2.4], fill=sash or '#C9A45C')
    return pts

def hanger(sheet, cx, top, w, col='#6E5F68'):
    """Hook + triangle hanger; top is hook top."""
    hook_h = w * 0.34
    sheet.arc([cx - w*0.09, top, cx + w*0.09, top + hook_h*0.7], 90, 300, fill=col, width=max(3, int(w*0.035)))
    neck = top + hook_h*0.62
    base = top + hook_h
    sheet.line([(cx, neck), (cx - w/2, base)], fill=col, width=max(3, int(w*0.03)))
    sheet.line([(cx, neck), (cx + w/2, base)], fill=col, width=max(3, int(w*0.03)))
    sheet.line([(cx - w/2, base), (cx + w/2, base)], fill=col, width=max(3, int(w*0.03)))
    return base

def veil(sheet, cx, top, w, h, col='#EED3CD', alpha=110):
    pts = chain(
        cubic((cx, top), (cx - w*0.55, top + h*0.2), (cx - w*0.6, top + h*0.7), (cx - w*0.30, top + h)),
        quad((cx - w*0.30, top + h), (cx, top + h*1.04), (cx + w*0.30, top + h)),
        cubic((cx + w*0.30, top + h), (cx + w*0.6, top + h*0.7), (cx + w*0.55, top + h*0.2), (cx, top)),
    )
    sheet.d.polygon(pts, fill=col + (alpha,) if isinstance(col, str) else col)
    return pts

def mirror_frame(sheet, cx, top, w, h, frame='#C9A45C', glass='#F3EBDF'):
    sheet.ellipse([cx - w/2, top, cx + w/2, top + h], fill=glass, outline=frame, width=max(4, int(w*0.03)))
    sheet.ellipse([cx - w*0.38, top + h*0.08, cx + w*0.38, top + h*0.92], outline=frame, width=2)
    # stand
    sheet.line([(cx - w*0.22, top + h + h*0.10), (cx + w*0.22, top + h + h*0.10)], fill=frame, width=max(4, int(w*0.03)))
    sheet.line([(cx, top + h), (cx, top + h + h*0.10)], fill=frame, width=max(4, int(w*0.03)))

def window(sheet, x, y, w, h, frame='#C9A45C', light='#FFFFFF'):
    sheet.rect([x, y, x + w, y + h], fill=light, outline=frame, width=4, radius=int(w*0.08))
    sheet.line([(x + w/2, y), (x + w/2, y + h)], fill=frame, width=3)
    sheet.line([(x, y + h/2), (x + w, y + h/2)], fill=frame, width=3)
    # curtain hints
    sheet.line(quad((x, y), (x - w*0.10, y + h*0.5), (x, y + h)), fill='#D9A5A0', width=max(4, int(w*0.05)))
    sheet.line(quad((x + w, y), (x + w*1.10, y + h*0.5), (x + w, y + h)), fill='#D9A5A0', width=max(4, int(w*0.05)))

def tag(sheet, cx, cy, w, h, col='#C9A45C'):
    """Price-tag shape with heart, tilted."""
    pts = [(cx - w/2, cy - h*0.1), (cx - w*0.08, cy - h/2), (cx + w/2, cy - h/2),
           (cx + w/2, cy + h*0.5), (cx - w/2, cy + h*0.5)]
    sheet.poly(pts, fill=col)
    sheet.ellipse([cx + w*0.30 - w*0.05, cy - h*0.30 - w*0.05, cx + w*0.30 + w*0.05, cy - h*0.30 + w*0.05], fill='#FAF6EF')
    heart(sheet, cx - w*0.14, cy + h*0.05, w*0.30, '#FAF6EF')

def heart(sheet, cx, cy, s, col):
    pts = chain(
        cubic((cx, cy + s*0.9), (cx - s*1.1, cy + s*0.1), (cx - s*0.55, cy - s*0.75), (cx, cy - s*0.1)),
        cubic((cx, cy - s*0.1), (cx + s*0.55, cy - s*0.75), (cx + s*1.1, cy + s*0.1), (cx, cy + s*0.9)),
    )
    sheet.poly(pts, fill=col)

def bow(sheet, cx, cy, s, col):
    left = chain(quad((cx, cy), (cx - s*1.1, cy - s*0.7), (cx - s*1.1, cy + s*0.1)),
                 quad((cx - s*1.1, cy + s*0.1), (cx - s*0.6, cy + s*0.6), (cx, cy)))
    right = [(2*cx - x, y) for (x, y) in left]
    sheet.poly(left, fill=col)
    sheet.poly(right, fill=col)
    sheet.ellipse([cx - s*0.18, cy - s*0.18, cx + s*0.18, cy + s*0.18], fill=col)
    sheet.line(quad((cx - s*0.1, cy + s*0.1), (cx - s*0.3, cy + s*0.9), (cx - s*0.5, cy + s*1.2)), fill=col, width=max(3, int(s*0.12)))
    sheet.line(quad((cx + s*0.1, cy + s*0.1), (cx + s*0.3, cy + s*0.9), (cx + s*0.5, cy + s*1.2)), fill=col, width=max(3, int(s*0.12)))

def sketch_gown(sheet, cx, top, h, col='#6E5F68', kind='aline'):
    """Half-drawn 'sketch' gown: dashed-look outline strokes."""
    w = h * 0.86
    x, y = cx - w/2, top
    pts = _scale(gown_outline(kind), x, y, w, h)
    # draw as segmented short strokes
    step = 6
    for i in range(0, len(pts) - step, step*2):
        sheet.line(pts[i:i+step+1], fill=col, width=3)
    # construction lines
    sheet.line([(cx - w*0.6, y + h*0.30), (cx + w*0.6, y + h*0.30)], fill=col, width=2)
    sheet.line([(cx, y - h*0.04), (cx, y + h*1.02)], fill=col, width=2)

def figure(sheet, cx, base, h, dress='#46283C', skin='#E8C39E', hair='#3A2A2E',
           pose='stand', tape=False, bun=True):
    """Flat stylized female figure, full body, feet at base."""
    head_r = h*0.085
    hy = base - h + head_r
    # legs
    lw = h*0.035
    sheet.rect([cx - h*0.055, base - h*0.42, cx - h*0.055 + lw, base], fill=skin)
    sheet.rect([cx + h*0.055 - lw, base - h*0.42, cx + h*0.055, base], fill=skin)
    # shoes
    sheet.ellipse([cx - h*0.085, base - h*0.03, cx - h*0.02, base], fill=hair)
    sheet.ellipse([cx + h*0.02, base - h*0.03, cx + h*0.085, base], fill=hair)
    # torso dress (midi)
    tpts = chain(
        quad((cx - h*0.10, base - h*0.62), (cx, base - h*0.68), (cx + h*0.10, base - h*0.62)),
        cubic((cx + h*0.10, base - h*0.62), (cx + h*0.13, base - h*0.45), (cx + h*0.12, base - h*0.40), (cx + h*0.10, base - h*0.38)),
        quad((cx + h*0.10, base - h*0.38), (cx, base - h*0.34), (cx - h*0.10, base - h*0.38)),
        cubic((cx - h*0.10, base - h*0.38), (cx - h*0.13, base - h*0.45), (cx - h*0.12, base - h*0.50), (cx - h*0.10, base - h*0.62)),
    )
    sheet.poly(tpts, fill=dress)
    # neck + head
    sheet.rect([cx - head_r*0.35, hy - head_r*0.4, cx + head_r*0.35, hy + head_r*0.3], fill=skin)
    sheet.ellipse([cx - head_r, hy - head_r, cx + head_r, hy + head_r], fill=skin)
    # hair + bun
    sheet.arc([cx - head_r*1.05, hy - head_r*1.15, cx + head_r*1.05, hy + head_r*0.9], 160, 20, fill=hair, width=int(head_r*0.75))
    if bun:
        sheet.ellipse([cx - head_r*0.45, hy - head_r*1.75, cx + head_r*0.45, hy - head_r*0.95], fill=hair)
    # arms
    aw = int(h*0.018)
    if pose == 'stand':
        sheet.line(quad((cx - h*0.09, base - h*0.60), (cx - h*0.16, base - h*0.48), (cx - h*0.14, base - h*0.38)), fill=skin, width=aw)
        sheet.line(quad((cx + h*0.09, base - h*0.60), (cx + h*0.16, base - h*0.48), (cx + h*0.14, base - h*0.38)), fill=skin, width=aw)
    elif pose == 'point':
        sheet.line(quad((cx - h*0.09, base - h*0.60), (cx - h*0.16, base - h*0.48), (cx - h*0.14, base - h*0.38)), fill=skin, width=aw)
        sheet.line(quad((cx + h*0.09, base - h*0.60), (cx + h*0.22, base - h*0.66), (cx + h*0.30, base - h*0.70)), fill=skin, width=aw)
    elif pose == 'wave':
        sheet.line(quad((cx - h*0.09, base - h*0.60), (cx - h*0.16, base - h*0.48), (cx - h*0.14, base - h*0.38)), fill=skin, width=aw)
        sheet.line(quad((cx + h*0.09, base - h*0.60), (cx + h*0.18, base - h*0.72), (cx + h*0.16, base - h*0.86)), fill=skin, width=aw)
        sheet.ellipse([cx + h*0.13, base - h*0.90, cx + h*0.19, base - h*0.84], fill=skin)
    elif pose == 'hold':
        sheet.line(quad((cx - h*0.09, base - h*0.60), (cx - h*0.17, base - h*0.52), (cx - h*0.20, base - h*0.44)), fill=skin, width=aw)
        sheet.line(quad((cx + h*0.09, base - h*0.60), (cx + h*0.16, base - h*0.48), (cx + h*0.14, base - h*0.38)), fill=skin, width=aw)
        # sketch board in hand
        bw, bh = h*0.16, h*0.20
        bx, by = cx - h*0.20 - bw*0.9, base - h*0.52 - bh/2
        sheet.rect([bx, by, bx + bw, by + bh], fill='#FFFFFF', outline='#6E5F68', width=3)
        sketch_gown(sheet, bx + bw/2, by + bh*0.12, bh*0.72)
    if tape:
        # measuring tape around neck
        sheet.line(quad((cx - head_r*0.5, hy + head_r*0.6), (cx, hy + head_r*2.6), (cx + head_r*0.5, hy + head_r*0.6)),
                   fill='#C9A45C', width=max(3, int(h*0.012)))
