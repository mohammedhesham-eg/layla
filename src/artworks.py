# -*- coding: utf-8 -*-
"""The 12 finished social artworks (1080x1350) + editable SVG twins."""
import os, math
from PIL import Image
from brand import *
from draw import Sheet, arch_pts, sprig, scallop_border, soft_shadow, quad
from dresses import gown, hanger, veil, mirror_frame, window, tag, heart, bow, sketch_gown, figure

W, Hh = 1080, 1350

POSTS = [
    dict(file='01-brand-intro',    hook='فستانكِ، حكايتكِ',              cta='تابعينا'),
    dict(file='02-little-detail',  hook='التفصيلة الصغيرة هي اللي بتفرق', cta='احفظي البوست'),
    dict(file='03-bride-morning',  hook='صباحية العروسة',                cta='شاركيها مع عروسة'),
    dict(file='04-mirror-moment',  hook='أول مرة تشوفي نفسك في المراية',  cta='قوليلنا في كومنت'),
    dict(file='05-mama-touch',     hook='لمسة ماما في كل غرزة',           cta='منشن ماما'),
    dict(file='06-veil',           hook='الطرحة اللي بتكمل اللوك',        cta='احفظي البوست'),
    dict(file='07-henna-night',    hook='ليلة الحنة ليها روح تانية',      cta='تابعينا'),
    dict(file='08-budget',         hook='ميزانيتكِ محترمة من أول يوم',    cta='اسألينا'),
    dict(file='09-sketch',         hook='من الاسكتش للفستان',             cta='شوفي الخطوات'),
    dict(file='10-every-bride',    hook='كل عروسة ليها قصة مختلفة',       cta='إنتي أنهي قصة؟'),
    dict(file='11-details-memory', hook='التفاصيل اللي هتفتكريها',        cta='احفظي البوست'),
    dict(file='12-thank-you',      hook='شكراً إنكم جزء من الحكاية',      cta='شاركينا حكايتك'),
]

def chrome(s, hook, cta, dark=False, num=None):
    """Shared frame: gold hairline, hook, CTA chip, brand mark."""
    ink = IVORY if dark else PLUM
    sub = ROSE_2 if dark else GREY
    s.rect([36, 36, W-36, Hh-36], outline=GOLD, width=3)
    # hook
    f = naskh(74)
    tw = ar_w(s.d, hook, f)
    s.text((W/2 + tw/2, 150), hook, f, ink, anchor='ra')
    # small divider
    s.line([(W/2 - 60, 235), (W/2 + 60, 235)], fill=GOLD, width=3)
    # CTA chip
    cf = sans_sb(34)
    cw = ar_w(s.d, cta, cf) + 70
    cx0 = W/2 - cw/2
    s.rect([cx0, Hh-170, cx0 + cw, Hh-110], fill=GOLD, radius=30)
    tb = s.d.textbbox((0, 0), cta, font=cf, direction='rtl', language='ar')
    th = tb[3] - tb[1]
    s.text((W/2, Hh-140 - th/2 - tb[1] + 14), cta, cf, PLUM, anchor='ma')
    # brand mark bottom-right (RTL start)
    bf = naskh_sb(40)
    s.text((W-80, Hh-72), BRAND_AR, bf, ink if not dark else IVORY, anchor='ra')
    lf = lat_r(30)
    s.text((80, Hh-66), BRAND_LAT, lf, sub, anchor='la', rtl=False)

def sc01(s):
    pts = arch_pts(W/2, 320, 620, 760)
    s.poly(pts, fill=IVORY_2)
    pts2 = arch_pts(W/2, 350, 540, 700)
    s.poly(pts2, fill='#F9F1E6', outline=GOLD, width=2)
    soft_shadow(s.d, W/2, 1115, 200, 26)
    hb = hanger(s, W/2, 400, 130)
    gown(s, W/2, hb - 10, 620, kind='ball', fill=WHITE, outline=PLUM_2, sash=GOLD, lace=True)
    for dx, dy, a in ((-330, 1020, -25), (330, 1020, 25), (-380, 560, -50), (380, 560, 50)):
        sprig(s.d, W/2 + dx, dy, 60, ROSE, a)

def sc02(s):
    # bodice close-up: lace + buttons + sash
    s.rect([140, 300, W-140, 1120], fill=IVORY_2, radius=24)
    soft_shadow(s.d, W/2, 1130, 260, 24)
    pts = arch_pts(W/2, 340, 460, 560)
    s.poly(pts, fill=WHITE, outline=PLUM_2, width=3)
    scallop_border(s.d, W/2 - 190, W/2 + 190, 480, 26, ROSE, 4)
    scallop_border(s.d, W/2 - 190, W/2 + 190, 560, 26, ROSE, 4)
    for i in range(5):
        y = 660 + i*44
        s.ellipse([W/2-9, y-9, W/2+9, y+9], fill=GOLD)
    bow(s, W/2, 900, 46, GOLD)
    sprig(s.d, 220, 1060, 55, ROSE, -20)
    sprig(s.d, W-220, 1060, 55, ROSE, 20)

def sc03(s):
    window(s, 150, 300, 340, 520)
    soft_shadow(s.d, 690, 1120, 210, 24)
    hb = hanger(s, 690, 380, 120)
    gown(s, 690, hb - 8, 580, kind='aline', fill=WHITE, outline=PLUM_2, sash=ROSE)
    # coffee cup on table
    s.rect([150, 1010, 500, 1030], fill=GOLD_2)
    s.rect([190, 930, 260, 1010], fill=WHITE, outline=PLUM_2, width=3)
    s.arc([255, 945, 305, 995], -90, 90, fill=PLUM_2, width=4)
    for i in range(3):
        s.line(quad_pts := [(215 + i*12, 905 - i*6), (225 + i*12, 875 - i*6)], fill=GREY, width=3)
    sprig(s.d, 420, 990, 48, ROSE, -15)

def sc04(s):
    mirror_frame(s, W/2, 300, 520, 640)
    # reflection: gown silhouette inside mirror
    g = gown(s, W/2, 380, 480, kind='mermaid', fill=ROSE_2, outline=None, sash=GOLD)
    soft_shadow(s.d, W/2, 1060, 200, 22)
    # sparkle
    for (sx, sy, r) in ((250, 350, 10), (830, 420, 8), (800, 950, 9), (270, 980, 7)):
        s.line([(sx-r, sy), (sx+r, sy)], fill=GOLD, width=4)
        s.line([(sx, sy-r), (sx, sy+r)], fill=GOLD, width=4)
    sprig(s.d, 190, 1090, 55, ROSE, -25)
    sprig(s.d, W-190, 1090, 55, ROSE, 25)

def sc05(s):
    # two chairs, corsage flowers, shared tea: mama touch
    s.rect([120, 900, W-120, 920], fill=GOLD_2)
    for cx0 in (330, 750):
        s.rect([cx0-110, 620, cx0+110, 900], fill=IVORY_2, outline=GOLD, width=3, radius=18)
        s.rect([cx0-110, 560, cx0+110, 660], fill=IVORY_2, outline=GOLD, width=3, radius=30)
    # corsages
    for cx0, col in ((330, ROSE), (750, GOLD)):
        heart(s, cx0, 740, 42, col)
        sprig(s.d, cx0 - 50, 820, 45, SAGE, -15)
        sprig(s.d, cx0 + 50, 820, 45, SAGE, 15)
    # shared thread between chairs
    s.line(quad((430, 700), (540, 640), (650, 700)), fill=ROSE, width=4)
    bow(s, 540, 655, 26, ROSE)
    sprig(s.d, 170, 1060, 55, ROSE, -20)
    sprig(s.d, W-170, 1060, 55, ROSE, 20)

def sc06(s):
    pts = veil(s, W/2, 420, 560, 500, col=(238, 211, 205, 105))
    hb = hanger(s, W/2, 400, 110)
    gown(s, W/2, hb + 6, 520, kind='aline', fill=WHITE, outline=PLUM_2, sash=GOLD)
    # scalloped veil edge along the bottom curve
    scallop_border(s.d, W/2 - 150, W/2 + 150, 920, 20, ROSE, 3)
    sprig(s.d, 210, 1060, 55, ROSE, -20)
    sprig(s.d, W-210, 1060, 55, ROSE, 20)

def sc07(s):
    # henna night: dark plum ground variant handled by caller (dark=True)
    pts = arch_pts(W/2, 320, 620, 740, )
    s.poly(pts, fill=PLUM_2)
    soft_shadow(s.d, W/2, 1090, 200, 24)
    hb = hanger(s, W/2, 390, 130, col=GOLD)
    gown(s, W/2, hb - 10, 590, kind='aline', fill=HENNA, outline=GOLD, sash=GOLD, lace=True)
    for (sx, sy, r) in ((240, 380, 9), (840, 430, 8), (810, 900, 8), (270, 930, 7), (540, 300, 7)):
        s.line([(sx-r, sy), (sx+r, sy)], fill=GOLD_2, width=4)
        s.line([(sx, sy-r), (sx, sy+r)], fill=GOLD_2, width=4)
    sprig(s.d, 200, 1040, 52, GOLD, -25)
    sprig(s.d, W-200, 1040, 52, GOLD, 25)

def sc08(s):
    soft_shadow(s.d, W/2, 1060, 240, 24)
    tag(s, W/2, 640, 460, 420, col=GOLD)
    # string
    s.line(quad((W/2 + 130, 520), (W/2 + 260, 430), (W/2 + 300, 360)), fill=GREY, width=4)
    f = sans_m(38)
    s.text((W/2, 560), 'سعر واضح', f, PLUM, anchor='ma')
    s.text((W/2, 620), 'من غير مفاجآت', f, PLUM, anchor='ma')
    sprig(s.d, 220, 1000, 55, ROSE, -20)
    sprig(s.d, W-220, 1000, 55, ROSE, 20)

def sc09(s):
    # split: left sketch, right finished
    s.rect([W/2 - 2, 300, W/2 + 2, 1060], fill=GOLD)
    sketch_gown(s, 300, 380, 560, kind='aline')
    soft_shadow(s.d, 790, 1000, 160, 20)
    gown(s, 790, 380, 560, kind='aline', fill=WHITE, outline=PLUM_2, sash=ROSE)
    f = sans_sb(34)
    s.text((300, 1010), 'الاسكتش', f, GREY, anchor='ma')
    s.text((790, 1010), 'الفستان', f, PLUM, anchor='ma')

def sc10(s):
    kinds = ['ball', 'aline', 'mermaid']
    xs = [270, 540, 810]
    fills = [WHITE, ROSE_2, IVORY_2]
    for k, x, fl in zip(kinds, xs, fills):
        soft_shadow(s.d, x, 1010, 120, 18)
        hb = hanger(s, x, 420, 90)
        gown(s, x, hb - 6, 460, kind=k, fill=fl, outline=PLUM_2, sash=GOLD)
    f = sans_m(32)
    for x, t in zip(xs, ['كلاسيك', 'ناعم', 'جريء']):
        s.text((x, 1040), t, f, GREY, anchor='ma')

def sc11(s):
    # details grid 2x2
    cells = [(170, 300), (570, 300), (170, 700), (570, 700)]
    for (x, y) in cells:
        s.rect([x, y, x + 340, y + 340], fill=IVORY_2, radius=20, outline=GOLD, width=2)
    # buttons
    for i in range(3):
        s.ellipse([340-12, 380 + i*70 - 12, 340+12, 380 + i*70 + 12], fill=GOLD)
    bow(s, 740, 470, 44, ROSE)
    # embroidery sprig
    for i in range(3):
        sprig(s.d, 300 + i*40, 900 - i*30, 42, ROSE, -20 + i*20)
    scallop_border(s.d, 620, 860, 860, 24, GOLD, 4)
    heart(s, 740, 960, 40, ROSE)

def sc12(s):
    pts = arch_pts(W/2, 330, 640, 720)
    s.poly(pts, fill=IVORY_2)
    pts2 = arch_pts(W/2, 360, 560, 660)
    s.poly(pts2, fill='#F9F1E6', outline=GOLD, width=2)
    # floral arch crown
    for i, dx in enumerate(range(-240, 241, 60)):
        a = -35 + (dx + 240) / 480 * 70
        sprig(s.d, W/2 + dx, 430 - abs(dx)//6, 44, ROSE if i % 2 == 0 else GOLD, a)
    heart(s, W/2, 700, 70, ROSE)
    bf = naskh(64)
    s.text((W/2 + ar_w(s.d, BRAND_AR, bf)/2, 850), BRAND_AR, bf, PLUM, anchor='ra')
    lf = lat(34)
    s.text((W/2, 910), BRAND_LAT, lf, GREY, anchor='ma', rtl=False)

SCENES = [sc01, sc02, sc03, sc04, sc05, sc06, sc07, sc08, sc09, sc10, sc11, sc12]

def build(outdir):
    os.makedirs(outdir, exist_ok=True)
    paths = []
    for i, (post, scene) in enumerate(zip(POSTS, SCENES), 1):
        dark = (post['file'] == '07-henna-night')
        s = Sheet(W, Hh, PLUM if dark else IVORY)
        scene(s)
        chrome(s, post['hook'], post['cta'], dark=dark)
        png = os.path.join(outdir, f"layla-post-{post['file']}.png")
        svg = os.path.join(outdir, f"layla-post-{post['file']}.svg")
        s.img.save(png, quality=95)
        s.save_svg(svg)
        paths.append(png)
        print('built', png)
    return paths

if __name__ == '__main__':
    build(os.path.join(OUT, 'posts'))
