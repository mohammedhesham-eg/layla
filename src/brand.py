# -*- coding: utf-8 -*-
"""LAYLA bridal concept study، shared brand constants, fonts, text helpers."""
import os
from PIL import ImageFont

ROOT = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(ROOT, 'out')

# ---- Brand ----
BRAND_AR = 'لَيلَة'
BRAND_LAT = 'LAYLA'
TAGLINE = 'فستانكِ، حكايتكِ'
STUDY_LINE = 'دراسة بورتفوليو افتراضية، مشروع تدريبي، مش براند قائم'

# ---- Palette ----
IVORY   = '#FAF6EF'
IVORY_2 = '#F3EBDF'
PLUM    = '#46283C'
PLUM_2  = '#5C3A50'
ROSE    = '#D9A5A0'
ROSE_2  = '#EED3CD'
GOLD    = '#C9A45C'
GOLD_2  = '#E4C98F'
INK     = '#2E2230'
GREY    = '#6E5F68'
WHITE   = '#FFFFFF'
HENNA   = '#7A2E3A'   # henna-night accent
SAGE    = '#9AA88F'

PALETTE = [
    ('العاجي',   IVORY,  'خلفية أساسية'),
    ('البلّوم',  PLUM,   'النصوص والهوية'),
    ('الروز',    ROSE,   'دفء وتفاصيل'),
    ('الشمبين',  GOLD,   'لمسات معدنية وشارات'),
    ('الحنة',    HENNA,  'مناسبات وليالي'),
]

# ---- Fonts (OFL) ----
F_NASKH_R  = '/usr/share/fonts/truetype/noto/NotoNaskhArabic-Regular.ttf'
F_NASKH_M  = '/usr/share/fonts/truetype/noto/NotoNaskhArabic-Medium.ttf'
F_NASKH_SB = '/usr/share/fonts/truetype/noto/NotoNaskhArabic-SemiBold.ttf'
F_NASKH_B  = '/usr/share/fonts/truetype/noto/NotoNaskhArabic-Bold.ttf'
F_SANS_R   = '/usr/share/fonts/truetype/noto/NotoSansArabic-Regular.ttf'
F_SANS_M   = '/usr/share/fonts/truetype/noto/NotoSansArabic-Medium.ttf'
F_SANS_SB  = '/usr/share/fonts/truetype/noto/NotoSansArabic-SemiBold.ttf'
F_SANS_B   = '/usr/share/fonts/truetype/noto/NotoSansArabic-Bold.ttf'
F_LAT_SERIF= '/usr/share/fonts/truetype/gentium-basic/GenBkBasB.ttf'
F_LAT_SERIF_R = '/usr/share/fonts/truetype/gentium-basic/GenBkBasR.ttf'

CACHE = {}
def font(path, size):
    key = (path, size)
    if key not in CACHE:
        CACHE[key] = ImageFont.truetype(path, size)
    return CACHE[key]

def naskh(s): return font(F_NASKH_B, s)
def naskh_sb(s): return font(F_NASKH_SB, s)
def sans(s): return font(F_SANS_R, s)
def sans_m(s): return font(F_SANS_M, s)
def sans_sb(s): return font(F_SANS_SB, s)
def sans_b(s): return font(F_SANS_B, s)
def lat(s): return font(F_LAT_SERIF, s)
def lat_r(s): return font(F_LAT_SERIF_R, s)

def ar(draw, xy, text, fnt, fill, anchor='ra', **kw):
    """Draw Arabic text with raqm shaping; default right-anchored RTL."""
    kw.setdefault('direction', 'rtl')
    kw.setdefault('language', 'ar')
    draw.text(xy, text, font=fnt, fill=fill, anchor=anchor, **kw)

def ar_w(draw, text, fnt, **kw):
    kw.setdefault('direction', 'rtl')
    kw.setdefault('language', 'ar')
    return draw.textlength(text, font=fnt, **kw)

# ---- Glyph audit: every character we draw must exist in its font ----
from fontTools.ttLib import TTFont
_CMAP = {}
def _cmap(path):
    if path not in _CMAP:
        t = TTFont(path, fontNumber=0, lazy=True)
        _CMAP[path] = t.getBestCmap()
        t.close()
    return _CMAP[path]

def audit(text, font_path, label=''):
    missing = [c for c in text if ord(c) >= 0x20 and ord(c) not in _cmap(font_path)
               and c not in ('\u0640',)]  # tatweel handled by shaper
    if missing:
        raise SystemExit(f'MISSING GLYPHS in {font_path} for [{label}]: {sorted(set(missing))!r} text={text!r}')

def audit_all(strings):
    """strings: list of (text, font_path, label)"""
    for s, fp, lb in strings:
        audit(s, fp, lb)
