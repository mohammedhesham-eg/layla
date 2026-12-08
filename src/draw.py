# -*- coding: utf-8 -*-
"""Drawing engine: canvas helpers, curve sampling, dual PNG/SVG emit."""
import math, os
from PIL import Image, ImageDraw
from brand import *

def quad(p0, p1, p2, n=24):
    pts = []
    for i in range(n + 1):
        t = i / n
        x = (1-t)**2*p0[0] + 2*(1-t)*t*p1[0] + t*t*p2[0]
        y = (1-t)**2*p0[1] + 2*(1-t)*t*p1[1] + t*t*p2[1]
        pts.append((x, y))
    return pts

def cubic(p0, p1, p2, p3, n=28):
    pts = []
    for i in range(n + 1):
        t = i / n
        x = (1-t)**3*p0[0] + 3*(1-t)**2*t*p1[0] + 3*(1-t)*t*t*p2[0] + t**3*p3[0]
        y = (1-t)**3*p0[1] + 3*(1-t)**2*t*p1[1] + 3*(1-t)*t*t*p2[1] + t**3*p3[1]
        pts.append((x, y))
    return pts

def chain(*segs):
    """Join sampled segments, dropping duplicate joints."""
    out = []
    for s in segs:
        if out and s and out[-1] == s[0]:
            out.extend(s[1:])
        else:
            out.extend(s)
    return out

def mirror_x(pts, cx):
    return [(2*cx - x, y) for (x, y) in reversed(pts)]

def svg_path(pts, close=True, scale=1.0, dx=0, dy=0):
    p = [f'M {pts[0][0]*scale+dx:.1f} {pts[0][1]*scale+dy:.1f}']
    for (x, y) in pts[1:]:
        p.append(f'L {x*scale+dx:.1f} {y*scale+dy:.1f}')
    if close:
        p.append('Z')
    return ' '.join(p)

class Sheet:
    """One artwork canvas; records shapes so an SVG twin can be written."""
    def __init__(self, w, h, bg):
        self.w, self.h = w, h
        self.img = Image.new('RGB', (w, h), bg)
        self.d = ImageDraw.Draw(self.img, 'RGBA')
        self.svg = []          # svg fragments
        self.bg = bg

    def poly(self, pts, fill, outline=None, width=1, svg=True):
        self.d.polygon(pts, fill=fill, outline=outline, width=width)
        if svg:
            o = f' stroke="{outline}" stroke-width="{width}"' if outline else ''
            self.svg.append(f'<path d="{svg_path(pts)}" fill="{fill}"{o}/>')

    def line(self, pts, fill, width=2, svg=True):
        self.d.line(pts, fill=fill, width=width, joint='curve')
        if svg:
            self.svg.append(f'<path d="{svg_path(pts, close=False)}" fill="none" stroke="{fill}" stroke-width="{width}" stroke-linecap="round"/>')

    def ellipse(self, box, fill=None, outline=None, width=2, svg=True):
        self.d.ellipse(box, fill=fill, outline=outline, width=width)
        if svg:
            x0, y0, x1, y1 = box
            cx, cy = (x0+x1)/2, (y0+y1)/2
            rx, ry = (x1-x0)/2, (y1-y0)/2
            f = f' fill="{fill}"' if fill else ' fill="none"'
            o = f' stroke="{outline}" stroke-width="{width}"' if outline else ''
            self.svg.append(f'<ellipse cx="{cx:.1f}" cy="{cy:.1f}" rx="{rx:.1f}" ry="{ry:.1f}"{f}{o}/>')

    def rect(self, box, fill=None, outline=None, width=2, radius=0, svg=True):
        if radius:
            self.d.rounded_rectangle(box, radius=radius, fill=fill, outline=outline, width=width)
        else:
            self.d.rectangle(box, fill=fill, outline=outline, width=width)
        if svg:
            x0, y0, x1, y1 = box
            f = f' fill="{fill}"' if fill else ' fill="none"'
            o = f' stroke="{outline}" stroke-width="{width}"' if outline else ''
            r = f' rx="{radius}"' if radius else ''
            self.svg.append(f'<rect x="{x0}" y="{y0}" width="{x1-x0}" height="{y1-y0}"{f}{o}{r}/>')

    def arc(self, box, start, end, fill, width=3):
        self.d.arc(box, start, end, fill=fill, width=width)

    def text(self, xy, txt, fnt, fill, anchor='ra', rtl=True, font_path=None, svg_fill=None):
        if rtl:
            ar(self.d, xy, txt, fnt, fill, anchor=anchor)
        else:
            self.d.text(xy, txt, font=fnt, fill=fill, anchor=anchor)
        audit(txt, font_path or fnt.path, label=txt[:20])
        # svg twin
        x, y = xy
        fam = 'Noto Naskh Arabic' if 'Naskh' in fnt.path else ('Noto Sans Arabic' if 'SansArabic' in fnt.path else 'Gentium Book Basic')
        weight = 'bold' if ('Bold' in fnt.path or 'BasB' in fnt.path) else ('600' if 'SemiBold' in fnt.path else '400')
        anch = {'ra': 'end', 'la': 'start', 'ma': 'middle', 'mm': 'middle', 'rm': 'end', 'lm': 'start'}.get(anchor, 'end')
        self.svg.append(f'<text x="{x}" y="{y}" font-family="{fam}" font-weight="{weight}" font-size="{fnt.size}" fill="{svg_fill or fill}" text-anchor="{anch}">{txt}</text>')

    def save_svg(self, path, extra_defs=''):
        body = '\n  '.join(self.svg)
        doc = (f'<svg xmlns="http://www.w3.org/2000/svg" width="{self.w}" height="{self.h}" '
               f'viewBox="0 0 {self.w} {self.h}" direction="rtl">\n'
               f'  <rect width="{self.w}" height="{self.h}" fill="{self.bg}"/>\n  {body}\n</svg>')
        with open(path, 'w', encoding='utf-8') as f:
            f.write(doc)

# ---------- ornaments ----------
def arch_pts(cx, top, w, h, n=40):
    """Rounded pointed arch outline (top center curve to both bases)."""
    r = w / 2
    shoulder = top + r * 1.05
    half = cubic((cx - r, shoulder), (cx - r, top + r*0.25), (cx - r*0.55, top), (cx, top), n)
    half += cubic((cx, top), (cx + r*0.55, top), (cx + r, top + r*0.25), (cx + r, shoulder), n)[1:]
    pts = [(cx - r, top + h), (cx - r, shoulder)] + half + [(cx + r, top + h)]
    return pts

def sprig(d, x, y, s, col, angle=0):
    """Small floral sprig: stem + leaves + dot flower."""
    a = math.radians(angle)
    ex, ey = x + s*math.sin(a), y - s*math.cos(a)
    d.line([(x, y), (ex, ey)], fill=col, width=max(2, int(s*0.06)))
    for t in (0.45, 0.75):
        lx, ly = x + (ex-x)*t, y + (ey-y)*t
        for sgn in (-1, 1):
            la = a + sgn*0.8
            d.line([(lx, ly), (lx + s*0.28*math.sin(la), ly - s*0.28*math.cos(la))], fill=col, width=max(2, int(s*0.05)))
    r = s*0.12
    d.ellipse([ex-r, ey-r, ex+r, ey+r], fill=col)

def scallop_border(d, x0, x1, y, r, col, width=3):
    x = x0
    while x + 2*r <= x1:
        d.arc([x, y - r, x + 2*r, y + r], 0, 180, fill=col, width=width)
        x += 2*r

def soft_shadow(d, cx, cy, rx, ry, alpha=36):
    d.ellipse([cx-rx, cy-ry, cx+rx, cy+ry], fill=(0, 0, 0, alpha))
