# -*- coding: utf-8 -*-
"""Portfolio book: 14 pages."""
import os
from PIL import Image
from brand import *
from draw import arch_pts, sprig
from dresses import heart, gown
from pages_common import *

P = os.path.join(OUT, 'posts')
I = os.path.join(OUT, 'identity')
V = os.path.join(OUT, 'video')

def paste_fit(s, img_path, box, radius=0):
    im = Image.open(img_path)
    x0, y0, x1, y1 = [int(v) for v in box]
    bw, bh = x1-x0, y1-y0
    r = min(bw/im.width, bh/im.height)
    im = im.resize((int(im.width*r), int(im.height*r)), Image.LANCZOS)
    s.img.paste(im, (int(x0 + (bw-im.width)//2), int(y0 + (bh-im.height)//2)))

def p_cover():
    s = Sheet(PW, PH, IVORY)
    s.rect([40, 40, PW-40, PH-40], outline=GOLD, width=3)
    pts = arch_pts(PW/2, 240, 320, 320)
    s.poly(pts, fill=None, outline=GOLD, width=4)
    heart(s, PW/2, 420, 54, GOLD)
    bf = naskh(170)
    s.text((PW/2 + ar_w(s.d, BRAND_AR, bf)/2, 700), BRAND_AR, bf, PLUM, anchor='ra')
    lf = lat(60)
    s.text((PW/2, 920), BRAND_LAT, lf, GOLD, anchor='ma', rtl=False)
    tf = naskh_sb(60)
    s.text((PW/2 + ar_w(s.d, TAGLINE, tf)/2, 1030), TAGLINE, tf, PLUM, anchor='ra')
    sf = sans_m(32)
    para(s, 'بورتفوليو حملة تسويقية كاملة لبراند فساتين أفراح مفترض: الفكرة، الجدوى، الهوية، المحتوى، العرض، العقود، الحسابات، الشخصية، والفيديو',
         sf, GREY, 1140, center=True, max_w=PW-300, line_h=52)
    para(s, STUDY_LINE, sans_sb(30), HENNA, 1400, center=True)
    df = sans(28)
    s.text((PW/2, 1500), 'نوفمبر ٢٠٢٦', df, GREY, anchor='ma')
    return s

def p_idea(n, t):
    s = page_frame('الفكرة والنقد', 'المرحلة الأولى', n, t)
    y = para(s, 'الفكرة: براند فساتين أفراح مصري مفترض اسمه لَيلَة، مبني على إن كل عروسة ليها حكاية مختلفة، ومش لازم تلبس قالب جاهز. البراند بيبيع تجربة اختيار هادية ومحترمة للميزانية، مش وعود برّاقة.',
             sans(32), INK, 260, line_h=54)
    y = para(s, 'قبل التصميم اتعملت جولة نقد للفكرة مع شخصية متشككة اسمها حازم، علشان نمسك نقط الضعف قبل ما السوق يلاقيها.', sans(30), GREY, y+10, line_h=50)
    y += 20
    tf = naskh_sb(38)
    s.text((PW-MARGIN, y), 'أهم الاعتراضات والردود', tf, PLUM, anchor='ra'); y += 70
    qa = [
        ('السوق مليان أتيليهات وبراندات', 'التمييز هنا في التجربة والشفافية، مش في ادعاء خامة أحسن'),
        ('الفساتين قرار حساس وغالي', 'عشان كده المحتوى بيبني ثقة بالتفاصيل والهدوء، مش بالضغط'),
        ('الأرقام ممكن تكون وردية', 'كل الأرقام هنا أمثلة مؤلفة للتدريب، ومكتوب عنها كده صراحة'),
        ('السوشيال مش بيبيع فساتين لوحده', 'صح، وده سبب إن الخطة بتكمل بعلاقات ومعارض، مش إعلانات بس'),
    ]
    for q, a in qa:
        card(s, [MARGIN, y, PW-MARGIN, y+150])
        qf = sans_sb(30)
        s.text((PW-MARGIN-24, y+24), q, qf, PLUM, anchor='ra')
        af = sans(28)
        para(s, 'الرد: ' + a, af, INK, y+84, x_right=PW-MARGIN-24, max_w=PW-2*MARGIN-48)
        y += 174
    lf2 = naskh_sb(34)
    s.text((PW-MARGIN, y+10), 'الدرس: المنافس مش اللي بيبيع نفس الفستان، المنافس هو اللي الزبونة بتثق فيه.', lf2, HENNA, anchor='ra')
    return s

def p_feasibility(n, t):
    s = page_frame('دراسة الجدوى', 'المرحلة الثانية', n, t)
    y = para(s, 'دراسة على ١٠ أقسام مع شخصية اسمها ليلى، استشارية دراسات جدوى مفترضة. كل رقم فيها مؤلف للتوضيح ومشروح كده في مكانه، ومفيش رقم اتقدم كأنه سعر سوق حقيقي.',
             sans(30), GREY, 260, line_h=50)
    y += 16
    secs = [
        'الفكرة والسوق والمواسم: مواسم الأفراح في مصر وتوزيع الطلب عليها',
        'المنافسة والبدائل: أتيليه، تأجير، تفصيل، وشراء جاهز',
        'المنتج: باكدج فستان مفترض بثلاث نسخ للميزانيات المختلفة',
        'نموذج الربح ومتوسط الطلب: مثال مؤلف بمتوسط طلب ١٥٠٠٠ جنيه',
        'التجار والعدد: سيناريوهات ١٠ و١٨ و٣٠ طلب في الشهر',
        'التكاليف الثابتة: مثال مؤلف ٤٨٠٠٠ جنيه شهرياً',
        'التكاليف المتغيرة: مثال مؤلف ٩٠٠٠ جنيه للطلب',
        'التسويق والميزانية: مثال مؤلف ٢٤٠٠٠ جنيه شهرياً',
        'التراخيص والمخاطر: سجل تجاري وبطاقة ضريبية ومراجعة قانونية لازمة',
        'التمويل: رأس مال تأسيسي وتغطية شهور الخسارة الأولى',
    ]
    y = bullets(s, secs, y, fnt=sans(29), gap=12)
    y += 6
    row = [('١٢ طلب', 'نقطة التعادل الشهرية'), ('٣ سيناريوهات', 'متحفظ وأساسي ومتفائل'), ('٧ شهور', 'جدول تسويق مقترح')]
    bw = (PW - 2*MARGIN - 40) // 3
    for i, (v, l) in enumerate(row):
        x1 = PW - MARGIN - i*(bw+20)
        stat_card(s, [x1-bw, y, x1, y+200], v, l)
    return s

def p_scenarios(n, t):
    s = page_frame('السيناريوهات والتعادل', 'أرقام توضيحية مؤلفة', n, t)
    y = para(s, 'كل الأرقام في الصفحة دي أمثلة مؤلفة لشرح النموذج، مش أسعار سوق ولا توقع أرباح. النموذج بيفترض متوسط طلب ١٥٠٠٠ جنيه وتكلفة متغيرة ٩٠٠٠ جنيه، فيبقى مجمل الربح ٦٠٠٠ جنيه للطلب.',
             sans(30), GREY, 260, line_h=50)
    y += 16
    cards = [
        ('متحفظ', '١٠ طلبات', 'خسارة ١٢٠٠٠ جنيه', HENNA),
        ('أساسي', '١٨ طلب', 'ربح ٣٦٠٠٠ جنيه', PLUM),
        ('متفائل', '٣٠ طلب', 'ربح ١٠٨٠٠٠ جنيه', PLUM),
    ]
    bw = (PW - 2*MARGIN - 40) // 3
    for i, (nm, od, pr, col) in enumerate(cards):
        x1 = PW - MARGIN - i*(bw+20)
        card(s, [x1-bw, y, x1, y+250])
        nf = sans_sb(30); s.text((x1-bw/2, y+24), nm, nf, GREY, anchor='ma')
        of = naskh(46); s.text((x1-bw/2, y+80), od, of, PLUM, anchor='ma')
        pf = sans_sb(28); s.text((x1-bw/2, y+160), pr, pf, col, anchor='ma')
    y += 300
    tf = naskh_sb(36)
    s.text((PW-MARGIN, y), 'نقطة التعادل', tf, PLUM, anchor='ra'); y += 62
    y = bullets(s, [
        'التكاليف الشهرية كلها ٧٢٠٠٠ جنيه: ثابتة ٤٨٠٠٠ وتسويق ٢٤٠٠٠',
        'مجمل ربح الطلب ٦٠٠٠ جنيه، فالتعادل يساوي ٧٢٠٠٠ مقسومة على ٦٠٠٠، يعني ١٢ طلب في الشهر',
        'حساسية الاكتساب: لو تكلفة جلب الطلب زادت ٢٠٠٠ جنيه عن المخطط، ربح السيناريو الأساسي ينزل للصفر',
    ], y, fnt=sans(29))
    cf = sans_sb(26)
    card(s, [MARGIN, y+10, PW-MARGIN, y+120], fill=IVORY_2)
    para(s, 'الأرقام دي للتدريب بس. قبل أي قرار حقيقي لازم عروض أسعار فعلية من موردين ومحاسب قانوني.', cf, HENNA, y+36, x_right=PW-MARGIN-24, max_w=PW-2*MARGIN-48)
    return s

def p_identity(n, t):
    s = page_frame('الهوية البصرية', 'المرحلة الثالثة', n, t)
    paste_fit(s, os.path.join(I, 'layla-identity-board.png'), [MARGIN, 250, PW-MARGIN, 1130])
    y = 1180
    tf = naskh_sb(36)
    s.text((PW-MARGIN, y), 'قلب البراند في سطور', tf, PLUM, anchor='ra'); y += 64
    bullets(s, [
        'الجمهور الأول: العروسة ووالدتها وصحابها',
        'النبرة: دافية وهادية وواضحة، من غير مبالغة ولا وعود',
        'الألوان: عاجي وبلّوم وروز وشمبين، مع الحنة للمناسبات',
        'الخط: النسخ للعناوين والسانس للنصوص الجارية',
    ], y, fnt=sans(29))
    return s

def p_social(n, t):
    s = page_frame('نظام السوشيال', '١٢ تصميم وتقويم ٣٠ يوم', n, t)
    files = sorted(f for f in os.listdir(P) if f.endswith('.png'))
    tw, th = 250, 312
    x0, y0 = MARGIN, 260
    for i, f in enumerate(files):
        r, c = divmod(i, 4)
        paste_fit(s, os.path.join(P, f), [x0 + c*(tw+12), y0 + r*(th+12), x0 + c*(tw+12)+tw, y0 + r*(th+12)+th])
    y = y0 + 3*(th+12) + 30
    bullets(s, [
        'كل تصميم نسخته النظيفة كصورة وأصله القابل للتعديل بنص حي',
        'الكابشنز بالمصري في ملف مستقل، وتقويم النشر جاهز كملف جدول',
        'ممنوع أي ادعاء خامة أو مقاس أو سعر حقيقي على التصاميم',
    ], y, fnt=sans(28))
    return s

def p_showcase(n, t, idxs, title):
    s = page_frame(title, 'مختارات من التصاميم', n, t)
    files = sorted(f for f in os.listdir(P) if f.endswith('.png'))
    from artworks import POSTS
    y = 250
    for k, idx in enumerate(idxs):
        f = files[idx]
        x1 = PW - MARGIN if k % 2 == 0 else PW/2 - 10
        x0 = x1 - (PW/2 - MARGIN - 10)
        yy = y + (k//2)*590
        paste_fit(s, os.path.join(P, f), [x0, yy, x1, yy+470])
        hf = naskh_sb(30)
        hook = POSTS[idx]['hook']
        s.text((x1, yy+486), hook, hf, PLUM, anchor='ra')
    return s

def build(out_pdf):
    pages = [p_cover(),
             p_idea(2, 14),
             p_feasibility(3, 14),
             p_scenarios(4, 14),
             p_identity(5, 14),
             p_social(6, 14),
             p_showcase(7, 14, [0, 1, 2, 3], 'التصاميم ١ إلى ٤'),
             p_showcase(8, 14, [4, 5, 6, 7], 'التصاميم ٥ إلى ٨'),
             p_showcase(9, 14, [8, 9, 10, 11], 'التصاميم ٩ إلى ١٢')]
    from portfolio2 import rest
    pages += rest()
    save_pdf(pages, out_pdf)

if __name__ == '__main__':
    build(os.path.join(OUT, 'layla-portfolio.pdf'))
