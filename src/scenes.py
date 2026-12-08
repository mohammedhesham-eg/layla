# -*- coding: utf-8 -*-
"""Six 1080x1920 scene masters for the silent 30s video."""
import os
from brand import *
from draw import Sheet, arch_pts, sprig
from dresses import gown, hanger, veil, mirror_frame, heart, bow, figure, sketch_gown

W, H = 1080, 1920

def frame_chrome(s, line, step, dark=False):
    ink = IVORY if dark else PLUM
    f = naskh(72)
    s.text((W/2 + ar_w(s.d, line, f)/2, 1560), line, f, ink, anchor='ra')
    sf = sans_m(36)
    s.text((W/2 + ar_w(s.d, step, sf)/2, 1660), step, sf, ROSE_2 if dark else GREY, anchor='ra')
    bf = naskh_sb(44)
    s.text((W-70, H-90), BRAND_AR, bf, ink, anchor='ra')

def v01(s):  # hook: brand intro
    pts = arch_pts(W/2, 300, 700, 900)
    s.poly(pts, fill=IVORY_2)
    soft = __import__('draw').soft_shadow
    soft(s.d, W/2, 1330, 220, 26)
    hb = hanger(s, W/2, 420, 140)
    gown(s, W/2, hb - 8, 720, kind='ball', fill=WHITE, outline=PLUM_2, sash=GOLD, lace=True)
    sprig(s.d, 160, 1250, 60, ROSE, -25)
    sprig(s.d, W-160, 1250, 60, ROSE, 25)

def v02(s):  # sketch to gown
    sketch_gown(s, W/2 - 240, 480, 640, kind='aline')
    gown(s, W/2 + 240, 480, 640, kind='aline', fill=WHITE, outline=PLUM_2, sash=ROSE)
    s.rect([W/2 - 2, 400, W/2 + 2, 1250], fill=GOLD)

def v03(s):  # mirror moment
    mirror_frame(s, W/2, 340, 640, 800)
    gown(s, W/2, 430, 600, kind='mermaid', fill=ROSE_2, outline=None, sash=GOLD)
    for (sx, sy, r) in ((200, 400, 10), (880, 480, 9), (860, 1050, 9), (220, 1080, 8)):
        s.line([(sx-r, sy), (sx+r, sy)], fill=GOLD, width=4)
        s.line([(sx, sy-r), (sx, sy+r)], fill=GOLD, width=4)

def v04(s):  # veil
    veil(s, W/2, 460, 620, 560, col=(238, 211, 205, 105))
    hb = hanger(s, W/2, 440, 120)
    gown(s, W/2, hb + 6, 580, kind='aline', fill=WHITE, outline=PLUM_2, sash=GOLD)

def v05(s):  # yasmin character
    s.rect([140, 380, W-140, 1300], fill=IVORY_2, radius=28)
    figure(s, W/2, 1200, 700, dress=PLUM, pose='hold', tape=True)

def v06(s):  # closing card
    pts = arch_pts(W/2, 330, 700, 850)
    s.poly(pts, fill=IVORY_2)
    pts2 = arch_pts(W/2, 365, 610, 780)
    s.poly(pts2, fill='#F9F1E6', outline=GOLD, width=2)
    heart(s, W/2, 760, 80, ROSE)
    bf = naskh(120)
    s.text((W/2 + ar_w(s.d, BRAND_AR, bf)/2, 960), BRAND_AR, bf, PLUM, anchor='ra')
    lf = lat(48)
    s.text((W/2, 1200), BRAND_LAT, lf, GOLD, anchor='ma', rtl=False)

LINES = [
    ('فستانكِ، حكايتكِ', 'لَيلَة، دراسة بورتفوليو'),
    ('كل فستان بدأ اسكتش', 'من أول خط للآخر غرزة'),
    ('أول نظرة في المراية', 'اللحظة اللي بتستاهل'),
    ('والطرحة تكمل اللوك', 'تفاصيل على ذوقكِ'),
    ('ومعاكي ياسمين خطوة بخطوة', 'شخصية مرسومة للمحتوى'),
    ('لَيلَة', 'فستانكِ، حكايتكِ'),
]

def build(outdir):
    os.makedirs(outdir, exist_ok=True)
    for i, (fn, (line, step)) in enumerate(zip([v01, v02, v03, v04, v05, v06], LINES), 1):
        s = Sheet(W, H, IVORY)
        fn(s)
        frame_chrome(s, line, step)
        p = os.path.join(outdir, f'layla-scene-{i:02d}.png')
        s.img.save(p)
        print('scene', p)

if __name__ == '__main__':
    build(os.path.join(OUT, 'video'))
