# -*- coding: utf-8 -*-
"""Brandbook: 10 pages."""
import os, glob
from brand import *
from draw import arch_pts, sprig
from dresses import gown, heart, figure
from pages_common import *
from portfolio import paste_fit, P, I

def cover():
    s = Sheet(PW, PH, PLUM)
    pts = arch_pts(PW/2, 260, 300, 300)
    s.poly(pts, fill=None, outline=GOLD, width=4)
    heart(s, PW/2, 440, 50, GOLD_2)
    bf = naskh(150)
    s.text((PW/2 + ar_w(s.d, BRAND_AR, bf)/2, 700), BRAND_AR, bf, IVORY, anchor='ra')
    lf = lat(54)
    s.text((PW/2, 900), BRAND_LAT, lf, GOLD, anchor='ma', rtl=False)
    tf = sans_m(34)
    s.text((PW/2, 1000), 'كتاب الهوية', tf, ROSE_2, anchor='ma')
    para(s, STUDY_LINE, sans(26), ROSE_2, 1450, center=True)
    return s

def story(n, t):
    s = page_frame('القصة والتسمية', 'الأساس', n, t)
    y = para(s, 'لَيلَة جاية من ليلة العمر. الاسم قصير، مصري، وبيحمل المعنى من غير شرح. والجملة الحاكمة: فستانكِ، حكايتكِ.',
             sans(32), INK, 260, line_h=54)
    y += 10
    y = bullets(s, [
        'البراند بيكلم العروسة كإنسانة ليها ذوق وحكاية، مش كعميلة بتشتري قطعة',
        'الهدوء جزء من الهوية: مفيش استعجال ولا عد تنازلي ولا ضغط شراء',
        'الشفافية جزء من الهوية: الأسعار والخطوات واضحة من أول يوم',
    ], y, fnt=sans(29))
    tf = naskh_sb(34)
    s.text((PW-MARGIN, y+10), 'ليه الاسم يشتغل', tf, PLUM, anchor='ra')
    bullets(s, [
        'مقبول سماعاً وكتابة بالعربي وبمقابلها اللاتيني',
        'مفيش فيه ادعاء جودة أو أصل أو صنف، فمش محتاج إثبات',
        'قابل للفحص كعلامة تجارية قبل أي استخدام تجاري',
    ], y+70, fnt=sans(29))
    return s

def logos(n, t):
    s = page_frame('الشعار والمساحات', 'الأصول', n, t)
    paste_fit(s, os.path.join(I, 'layla-logo-lockup-light.png'), [MARGIN, 260, PW-MARGIN, 830])
    paste_fit(s, os.path.join(I, 'layla-logo-lockup-dark.png'), [MARGIN, 860, PW-MARGIN, 1430])
    bullets(s, ['نسخة فاتحة للخلفيات العاجية ونسخة غامقة للبلّوم', 'المساحة الحرة حوالين الشعار تساوي ارتفاع القوس على الأقل'],
            1470, fnt=sans(26), gap=8)
    return s

def colors(n, t):
    s = page_frame('الألوان', 'الباليتة', n, t)
    y = 270
    for nm, col, role in PALETTE:
        card(s, [MARGIN, y, PW-MARGIN, y+170])
        s.rect([PW-MARGIN-220, y+20, PW-MARGIN-20, y+150], fill=col, radius=14)
        nf = naskh_sb(36); s.text((PW-MARGIN-260, y+28), nm, nf, PLUM, anchor='ra')
        rf = sans(28); s.text((PW-MARGIN-260, y+86), role, rf, INK, anchor='ra')
        hf = lat_r(26); s.text((MARGIN+24, y+70), col.upper(), hf, GREY, anchor='la', rtl=False)
        y += 195
    bullets(s, ['العاجي خلفية أساسية دايماً', 'الشمبين للمسات والشارات فقط، مش نصوص طويلة'],
            y+6, fnt=sans(26), gap=8)
    return s

def typo(n, t):
    s = page_frame('الخطوط', 'التايبوجرافي', n, t)
    y = 270
    t1 = naskh(64); s.text((PW-MARGIN, y), 'العناوين بخط النسخ', t1, PLUM, anchor='ra'); y += 110
    t2 = sans(34); s.text((PW-MARGIN, y), 'والنصوص الجارية بخط السانس للقراءة المريحة الطويلة', t2, INK, anchor='ra'); y += 80
    t3 = sans_sb(34); s.text((PW-MARGIN, y), 'والشارات والأزرار بالسانس الثقيل', t3, PLUM_2, anchor='ra'); y += 110
    y = bullets(s, [
        'الخطوط مفتوحة المصدر مفتوحة المصدر وموجودة في الأرشيف مع نص الرخصة',
        'رموز زي الضرب والقسمة والنسبة اللاتينية مش موجودة في الخط العربي، فبنكتبها كلمات',
        'الأرقام في النصوص العربية بالأرقام العربية المشرقية',
    ], y, fnt=sans(28))
    card(s, [MARGIN, y+10, PW-MARGIN, y+140], fill=IVORY_2)
    para(s, 'قاعدة ثابتة: أي رمز مش في الخط يتستبدل بكلمة عربية، مش بمربع فاضي.', sans_sb(26), HENNA, y+34,
         x_right=PW-MARGIN-24, max_w=PW-2*MARGIN-48)
    return s

def illustration(n, t):
    s = page_frame('أسلوب الرسم', 'التوضيح', n, t)
    for i, kind in enumerate(['ball', 'aline', 'mermaid']):
        card(s, [PW-MARGIN-330 - i*350, 280, PW-MARGIN - i*350, 780])
        gown(s, PW-MARGIN-165 - i*350, 330, 400, kind=kind, fill=WHITE, outline=PLUM_2, sash=GOLD)
        nf = sans_sb(28)
        s.text((PW-MARGIN-165 - i*350, 800), ['كلاسيك', 'ناعم', 'جريء'][i], nf, PLUM, anchor='ma')
    y = 880
    y = bullets(s, [
        'رسم مسطح أصلي بخطوط بسيطة وظلال ناعمة، من غير صور فوتوغراف لمنتجات غير موجودة',
        'الفساتين تترسم كمفاهيم، وممنوع تقديمها كصور منتجات حقيقية',
        'العناصر الثابتة: القوس، العلاقة، الطرحة، الأغصان، والشريط الذهبي',
        'الأصول القابلة للتعديل بنص حي في أرشيف الهوية',
    ], y, fnt=sans(29))
    return s

def character(n, t):
    s = page_frame('الشخصية', 'ياسمين', n, t)
    paste_fit(s, os.path.join(I, 'layla-character-yasmin-4poses.png'), [MARGIN, 260, PW-MARGIN, 900])
    y = 950
    y = bullets(s, [
        'ياسمين ستايلست مرسومة بـ ٤ أوضاع ثابتة: واقفة، بتشرح، بتسلم، ومع الاسكتش',
        'بتظهر في المحتوى كدليل ودي، مش كمتحدثة مسجلة',
        'ممنوع وصفها كأفاتار ناطق أو استخدامها مع صوت مسجل',
        'شريط القياس الذهبي علامتها الثابتة في كل وضع',
    ], y, fnt=sans(29))
    return s

def voice(n, t):
    s = page_frame('الصوت والنبرة', 'الكلام', n, t)
    y = 260
    tf = naskh_sb(34); s.text((PW-MARGIN, y), 'بنقول', tf, PLUM, anchor='ra'); y += 64
    y = bullets(s, [
        'فستانكِ، حكايتكِ',
        'ميزانيتكِ محترمة من أول يوم',
        'التفصيلة الصغيرة هي اللي بتفرق',
        'خدي وقتكِ، القرار قراركِ',
    ], y, fnt=sans(29))
    y += 10
    tf2 = naskh_sb(34); s.text((PW-MARGIN, y), 'مابنقولش', tf2, HENNA, anchor='ra'); y += 64
    bullets(s, [
        'أي ادعاء خامة أو مقاس أو تفصيل أو أصل صنع',
        'أرقام أسعار أو خصومات غير حقيقية',
        'ضغط شراء: عرض بينتهي، آخر قطعة، كمية محدودة',
        'وعود بتجربة أو نتيجة مضمونة',
    ], y, fnt=sans(29), dot=HENNA)
    return s

def templates(n, t):
    s = page_frame('قوالب السوشيال', 'النظام', n, t)
    files = sorted(f for f in os.listdir(P) if f.endswith('.png'))[:6]
    tw, th = 330, 412
    for i, f in enumerate(files):
        r, c = divmod(i, 3)
        x1 = PW - MARGIN - c*(tw+16)
        paste_fit(s, os.path.join(P, f), [x1-tw, 260 + r*(th+16), x1, 260 + r*(th+16) + th])
    y = 260 + 2*(th+16) + 26
    bullets(s, [
        'الهوك فوق، الرسمة في النص، زر التفاعل تحت، وعلامة البراند في الزاوية',
        'إطار ذهبي رفيع ثابت في كل القوالب',
        'نسخة غامقة لليالي زي الحنة، ونسخة فاتحة للباقي',
    ], y, fnt=sans(27), gap=8)
    return s

def rules(n, t):
    s = page_frame('قواعد الاستخدام والحدود', 'الحوكمة', n, t)
    y = 260
    y = bullets(s, [
        'الهوية دي دراسة افتراضية: أي استخدام تجاري يبدأ بفحص علامة تجارية',
        'ممنوع تقديم الرسوم كصور منتجات أو خامات حقيقية',
        'ممنوع إضافة أسعار أو وعود على القوالب من غير مصدر موثق',
        'أي تعديل على الشعار أو الألوان يتعمل على الأصل القابل للتعديل مش على الصورة',
        'الحدود دي جزء من الهوية ومش بتتشال',
    ], y, fnt=sans(30))
    card(s, [MARGIN, y+16, PW-MARGIN, y+150], fill=IVORY_2)
    para(s, 'الحكم النهائي لأي استخدام تجاري: قانوني ومحاسب محلي، مش الكتاب ده.', sans_sb(27), HENNA, y+44,
         x_right=PW-MARGIN-24, max_w=PW-2*MARGIN-48)
    return s

def build(out_pdf):
    pages = [cover(), story(2, 10), logos(3, 10), colors(4, 10), typo(5, 10),
             illustration(6, 10), character(7, 10), voice(8, 10), templates(9, 10), rules(10, 10)]
    save_pdf(pages, out_pdf)

if __name__ == '__main__':
    build(os.path.join(OUT, 'layla-brandbook.pdf'))
