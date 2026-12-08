# -*- coding: utf-8 -*-
"""Shared document-page frame + RTL text layout helpers for the PDF books."""
from brand import *
from draw import Sheet

PW, PH = 1240, 1754   # A4 @150dpi
MARGIN = 90

def wrap_ar(draw, text, fnt, max_w):
    words = text.split(' ')
    lines, cur = [], ''
    for w in words:
        trial = (cur + ' ' + w).strip()
        if ar_w(draw, trial, fnt) <= max_w or not cur:
            cur = trial
        else:
            lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines

def para(s, text, fnt, fill, y, x_right=None, max_w=None, line_h=None, center=False):
    x_right = x_right or (PW - MARGIN)
    max_w = max_w or (PW - 2*MARGIN)
    line_h = line_h or int(fnt.size * 1.7)
    for ln in wrap_ar(s.d, text, fnt, max_w):
        if center:
            s.text((PW/2 + ar_w(s.d, ln, fnt)/2, y), ln, fnt, fill, anchor='ra')
        else:
            s.text((x_right, y), ln, fnt, fill, anchor='ra')
        y += line_h
    return y

def bullets(s, items, y, fnt=None, fill=INK, x_right=None, max_w=None, gap=14, dot=GOLD):
    fnt = fnt or sans(30)
    x_right = x_right or (PW - MARGIN)
    max_w = max_w or (PW - 2*MARGIN - 36)
    for it in items:
        s.ellipse([x_right-14, y+16, x_right-2, y+28], fill=dot)
        y = para(s, it, fnt, fill, y, x_right=x_right-36, max_w=max_w) + gap
    return y

def page_frame(title, kicker, page_no, total):
    s = Sheet(PW, PH, IVORY)
    # header
    hf = naskh_sb(30)
    s.text((PW-60, 44), BRAND_AR, hf, PLUM, anchor='ra')
    lf = lat_r(24)
    s.text((60, 48), BRAND_LAT, lf, GOLD, anchor='la', rtl=False)
    s.line([(60, 96), (PW-60, 96)], fill=GOLD_2, width=2)
    # kicker + title
    kf = sans_sb(26)
    s.text((PW-MARGIN, 130), kicker, kf, GOLD, anchor='ra')
    tf = naskh(58)
    s.text((PW-MARGIN, 172), title, tf, PLUM, anchor='ra')
    # footer
    s.line([(60, PH-70), (PW-60, PH-70)], fill=GOLD_2, width=2)
    ff = sans(22)
    s.text((PW-60, PH-58), f'صفحة {page_no} من {total}', ff, GREY, anchor='ra')
    s.text((60, PH-58), 'دراسة افتراضية للتدريب', ff, GREY, anchor='la')
    return s

def card(s, box, fill=WHITE, outline=None, radius=18, width=2):
    s.rect(box, fill=fill, outline=outline, radius=radius, width=width)

def stat_card(s, box, value, label, vcol=PLUM, note=None):
    card(s, box)
    x0, y0, x1, y1 = box
    vf = naskh(52)
    s.text(((x0+x1)/2, y0+28), value, vf, vcol, anchor='ma')
    lf = sans_sb(26)
    s.text(((x0+x1)/2, y0+100), label, lf, INK, anchor='ma')
    if note:
        nf = sans(22)
        para(s, note, nf, GREY, y0+140, x_right=x1-18, max_w=x1-x0-36, line_h=32)

def save_pdf(pages, path):
    pages[0].img.save(path, save_all=True, append_images=[p.img for p in pages[1:]],
                      resolution=150.0)
    print('pdf', path, len(pages), 'pages')
