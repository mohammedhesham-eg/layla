# -*- coding: utf-8 -*-
"""Identity assets: logo lockups, character variants, identity board."""
import os
from brand import *
from draw import Sheet, arch_pts, sprig
from dresses import figure, gown, hanger, heart, bow

def logo_lockup(w=1200, h=900, dark=False, emblem=True):
    bg = PLUM if dark else IVORY
    ink = IVORY if dark else PLUM
    s = Sheet(w, h, bg)
    y = 250 if emblem else 330
    if emblem:
        pts = arch_pts(w/2, 130, 240, 240)
        s.poly(pts, fill=None, outline=GOLD, width=4)
        heart(s, w/2, 265, 42, GOLD if not dark else GOLD_2)
    f = naskh(150)
    s.text((w/2 + ar_w(s.d, BRAND_AR, f)/2, 430), BRAND_AR, f, ink, anchor='ra')
    lf = lat(56)
    s.text((w/2, 660), BRAND_LAT, lf, GOLD, anchor='ma', rtl=False)
    tf = naskh_sb(44)
    s.text((w/2 + ar_w(s.d, TAGLINE, tf)/2, 760), TAGLINE, tf, ink if not dark else ROSE_2, anchor='ra')
    return s

def character_board(outdir):
    s = Sheet(2160, 1350, IVORY)
    s.rect([36, 36, 2160-36, 1350-36], outline=GOLD, width=3)
    f = naskh(64)
    s.text((2160/2 + ar_w(s.d, 'ياسمين، ستايلست لَيلَة', f)/2, 130), 'ياسمين، ستايلست لَيلَة', f, PLUM, anchor='ra')
    sub = sans_m(34)
    s.text((2160/2 + ar_w(s.d, 'شخصية مرسومة ثابتة للمحتوى - مش متحدثة مسجلة ولا أفاتار ناطق', sub)/2, 210),
           'شخصية مرسومة ثابتة للمحتوى - مش متحدثة مسجلة ولا أفاتار ناطق', sub, GREY, anchor='ra')
    poses = [('واقفة', 'stand'), ('بتشرح', 'point'), ('بتسلّم', 'wave'), ('مع الاسكتش', 'hold')]
    for i, (label, pose) in enumerate(poses):
        cx = 270 + i*540
        s.rect([cx-230, 300, cx+230, 1150], fill=IVORY_2, radius=24)
        figure(s, cx, 1050, 560, dress=PLUM, pose=pose, tape=True)
        lf2 = sans_sb(36)
        s.text((cx, 1200), label, lf2, PLUM, anchor='ma')
    s.img.save(os.path.join(outdir, 'layla-character-yasmin-4poses.png'))
    s.save_svg(os.path.join(outdir, 'layla-character-yasmin-4poses.svg'))
    # individual poses
    for label, pose in poses:
        one = Sheet(800, 1200, IVORY_2)
        figure(one, 400, 1060, 780, dress=PLUM, pose=pose, tape=True)
        one.img.save(os.path.join(outdir, f'layla-character-yasmin-{pose}.png'))
        one.save_svg(os.path.join(outdir, f'layla-character-yasmin-{pose}.svg'))

def identity_board(outdir):
    s = Sheet(2160, 1620, IVORY)
    s.rect([36, 36, 2160-36, 1620-36], outline=GOLD, width=3)
    f = naskh(72)
    s.text((2160-90, 120), 'هوية لَيلَة', f, PLUM, anchor='ra')
    lf = lat(40)
    s.text((90, 140), 'LAYLA IDENTITY', lf, GOLD, anchor='la', rtl=False)
    # palette row
    x = 2160-120
    for name, col, role in PALETTE:
        s.rect([x-300, 240, x, 460], fill=col, radius=16)
        nf = sans_sb(34)
        s.text((x-150, 500), name, nf, PLUM, anchor='ma')
        rf = sans(26)
        s.text((x-150, 545), role, rf, GREY, anchor='ma')
        hf = lat_r(26)
        s.text((x-150, 585), col.upper(), hf, GREY, anchor='ma', rtl=False)
        x -= 390
    # wordmark
    pts = arch_pts(420, 760, 260, 260)
    s.poly(pts, fill=None, outline=GOLD, width=4)
    heart(s, 420, 895, 46, GOLD)
    bf = naskh(110)
    s.text((420, 1060), BRAND_AR, bf, PLUM, anchor='ma')
    blf = lat(42)
    s.text((420, 1290), BRAND_LAT, blf, GOLD, anchor='ma', rtl=False)
    # type samples
    t1 = naskh(72)
    s.text((2030, 800), 'عنوان رئيسي بالنسخ', t1, PLUM, anchor='ra')
    t2 = sans(40)
    s.text((2030, 950), 'نص جاري بالسانس للشرح والتفاصيل اليومية', t2, INK, anchor='ra')
    t3 = sans_sb(40)
    s.text((2030, 1030), 'نص مميز للأزرار والشارات', t3, PLUM_2, anchor='ra')
    # dress marks
    for i, kind in enumerate(['ball', 'aline', 'mermaid']):
        gown(s, 640 + i*300, 1180, 300, kind=kind, fill=WHITE, outline=PLUM_2, sash=GOLD)
    tf = naskh_sb(46)
    s.text((2030, 1250), TAGLINE, tf, PLUM, anchor='ra')
    df = sans_m(30)
    s.text((2030, 1330), STUDY_LINE, df, GREY, anchor='ra')
    s.img.save(os.path.join(outdir, 'layla-identity-board.png'))
    s.save_svg(os.path.join(outdir, 'layla-identity-board.svg'))

def build(outdir):
    os.makedirs(outdir, exist_ok=True)
    for dark in (False, True):
        s = logo_lockup(dark=dark)
        suffix = 'dark' if dark else 'light'
        s.img.save(os.path.join(outdir, f'layla-logo-lockup-{suffix}.png'))
        s.save_svg(os.path.join(outdir, f'layla-logo-lockup-{suffix}.svg'))
    character_board(outdir)
    identity_board(outdir)
    print('identity built')

if __name__ == '__main__':
    build(os.path.join(OUT, 'identity'))
