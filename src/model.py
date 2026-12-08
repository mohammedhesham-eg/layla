# -*- coding: utf-8 -*-
"""Financial workbook: 7 sheets, live formulas. Values are authored training examples."""
import openpyxl
from openpyxl.styles import Font, PatternFill, Alignment
from openpyxl.utils import get_column_letter

wb = openpyxl.Workbook()
HEAD = Font(bold=True, size=13, name='Arial')
BOLD = Font(bold=True, name='Arial')
FILL = PatternFill('solid', fgColor='46283C')
HFONT = Font(bold=True, color='FAF6EF', size=12, name='Arial')
RIGHT = Alignment(horizontal='right', readingOrder=2)

def sheet(ws, title):
    ws.title = title
    ws.sheet_view.rightToLeft = True
    for col in 'ABCDE':
        ws.column_dimensions[col].width = 26

def head(ws, row, values):
    for i, v in enumerate(values, 1):
        c = ws.cell(row=row, column=i, value=v)
        c.fill = FILL; c.font = HFONT; c.alignment = RIGHT

# 1 Inputs
ws = wb.active; sheet(ws, 'المدخلات')
head(ws, 1, ['البند', 'القيمة', 'ملاحظة'])
rows = [
    ('متوسط سعر الطلب بالجنيه', 15000, 'مثال مؤلف'),
    ('التكلفة المتغيرة للطلب بالجنيه', 9000, 'مثال مؤلف'),
    ('التكاليف الثابتة الشهرية بالجنيه', 48000, 'من شيت التفصيل'),
    ('ميزانية التسويق الشهرية بالجنيه', 24000, 'من شيت التسويق'),
    ('طلبات السيناريو المتحفظ', 10, 'مثال مؤلف'),
    ('طلبات السيناريو الأساسي', 18, 'مثال مؤلف'),
    ('طلبات السيناريو المتفائل', 30, 'مثال مؤلف'),
    ('زيادة تكلفة الاكتساب للحساسية', 2000, 'جنيه لكل طلب'),
]
r = 2
for name, val, note in rows:
    ws.cell(row=r, column=1, value=name).alignment = RIGHT
    ws.cell(row=r, column=2, value=val).alignment = RIGHT
    ws.cell(row=r, column=3, value=note).alignment = RIGHT
    r += 1
ws.cell(row=r, column=1, value='مجمل ربح الطلب').font = BOLD
ws.cell(row=r, column=2, value='=B2-B3').font = BOLD   # row 10

# 2 Fixed costs
ws = wb.create_sheet(); sheet(ws, 'التكاليف الثابتة')
head(ws, 1, ['البند', 'شهرياً بالجنيه', 'ملاحظة'])
fixed = [('إيجار الورشة والعرض', 18000), ('مرتبات الفريق الأساسي', 20000),
         ('أدوات واشتراكات المحتوى', 5000), ('متفرقات وصيانة', 5000)]
r = 2
for name, val in fixed:
    ws.cell(row=r, column=1, value=name).alignment = RIGHT
    ws.cell(row=r, column=2, value=val).alignment = RIGHT
    r += 1
ws.cell(row=r, column=1, value='الإجمالي').font = BOLD
ws.cell(row=r, column=2, value='=SUM(B2:B5)').font = BOLD
ws.cell(row=r+2, column=1, value='مطابقة المدخلات')
ws.cell(row=r+2, column=2, value='=IF(B6=المدخلات!B4,"مطابق","راجعي")')

# 3 Variable costs
ws = wb.create_sheet(); sheet(ws, 'التكاليف المتغيرة')
head(ws, 1, ['البند', 'لكل طلب بالجنيه', 'ملاحظة'])
var = [('قماش وخامات', 4500), ('شغل الأتيليه', 3200), ('تغليف وتسليم', 800), ('عمولة دفع', 500)]
r = 2
for name, val in var:
    ws.cell(row=r, column=1, value=name).alignment = RIGHT
    ws.cell(row=r, column=2, value=val).alignment = RIGHT
    r += 1
ws.cell(row=r, column=1, value='الإجمالي').font = BOLD
ws.cell(row=r, column=2, value='=SUM(B2:B5)').font = BOLD
ws.cell(row=r+2, column=1, value='مطابقة المدخلات')
ws.cell(row=r+2, column=2, value='=IF(B6=المدخلات!B3,"مطابق","راجعي")')

# 4 Marketing
ws = wb.create_sheet(); sheet(ws, 'التسويق')
head(ws, 1, ['القناة', 'شهرياً بالجنيه', 'نسبة'])
mkt = [('محتوى وتصوير', 8000), ('إعلانات ممولة', 12000), ('تعاونات ومعارض', 4000)]
r = 2
for name, val in mkt:
    ws.cell(row=r, column=1, value=name).alignment = RIGHT
    ws.cell(row=r, column=2, value=val).alignment = RIGHT
    ws.cell(row=r, column=3, value=f'=B{r}/B$5').alignment = RIGHT
    r += 1
ws.cell(row=5, column=1, value='الإجمالي').font = BOLD
ws.cell(row=5, column=2, value='=SUM(B2:B4)').font = BOLD
ws.cell(row=7, column=1, value='تكلفة اكتساب الطلب، متحفظ')
ws.cell(row=7, column=2, value='=B5/المدخلات!B6')
ws.cell(row=8, column=1, value='تكلفة اكتساب الطلب، أساسي')
ws.cell(row=8, column=2, value='=B5/المدخلات!B7')
ws.cell(row=9, column=1, value='تكلفة اكتساب الطلب، متفائل')
ws.cell(row=9, column=2, value='=B5/المدخلات!B8')
ws.cell(row=11, column=1, value='مطابقة المدخلات')
ws.cell(row=11, column=2, value='=IF(B5=المدخلات!B5,"مطابق","راجعي")')

# 5 Scenarios
ws = wb.create_sheet(); sheet(ws, 'السيناريوهات')
head(ws, 1, ['البند', 'متحفظ', 'أساسي', 'متفائل'])
ws.cell(row=2, column=1, value='عدد الطلبات').alignment = RIGHT
ws.cell(row=2, column=2, value='=المدخلات!B6')
ws.cell(row=2, column=3, value='=المدخلات!B7')
ws.cell(row=2, column=4, value='=المدخلات!B8')
lines = [
    ('الإيراد', '={c}2*المدخلات!$B$2'),
    ('التكاليف المتغيرة', '={c}2*المدخلات!$B$3'),
    ('مجمل الربح', '={c}3-{c}4'),
    ('التكاليف الثابتة', '=المدخلات!$B$4'),
    ('التسويق', '=المدخلات!$B$5'),
    ('صافي الربح الشهري', '={c}5-{c}6-{c}7'),
]
r = 3
for name, tmpl in lines:
    ws.cell(row=r, column=1, value=name).alignment = RIGHT
    for ci, c in enumerate('BCD'):
        ws.cell(row=r, column=2+ci, value=tmpl.format(c=c)).alignment = RIGHT
    r += 1
ws.cell(row=r+1, column=1, value='ملحوظة').font = BOLD
ws.cell(row=r+1, column=2, value='كل القيم أمثلة مؤلفة للتدريب').alignment = RIGHT

# 6 Break-even + sensitivity
ws = wb.create_sheet(); sheet(ws, 'نقطة التعادل')
rows = [
    ('مجمل ربح الطلب', '=المدخلات!B10'),
    ('التكاليف الشهرية الكلية', '=المدخلات!B4+التسويق!B5'),
    ('نقطة التعادل بالطلبات', '=B2/B1'),
    ('إيراد التعادل', '=B3*المدخلات!B2'),
]
r = 1
for name, f in rows:
    ws.cell(row=r, column=1, value=name).font = BOLD
    ws.cell(row=r, column=1).alignment = RIGHT
    ws.cell(row=r, column=2, value=f).alignment = RIGHT
    r += 1
head(ws, 6, ['زيادة تكلفة الاكتساب', 'ربح الأساسي بعد الزيادة', 'الحالة'])
for i, inc in enumerate([0, 500, 1000, 1500, 2000, 2500]):
    rr = 7 + i
    ws.cell(row=rr, column=1, value=inc).alignment = RIGHT
    ws.cell(row=rr, column=2, value=f'=السيناريوهات!C8-{inc}*المدخلات!B7').alignment = RIGHT
    ws.cell(row=rr, column=3, value=f'=IF(B{rr}>0,"ربح",IF(B{rr}=0,"صفر","خسارة"))').alignment = RIGHT

# 7 Calendar
ws = wb.create_sheet(); sheet(ws, 'تقويم ٣٠ يوم')
head(ws, 1, ['اليوم', 'المنشور', 'النوع', 'الحالة'])
from artworks import POSTS
types = ['تعريفي', 'تفاصيل', 'قصة', 'تفاعل']
r = 2
for day in range(1, 31):
    ws.cell(row=r, column=1, value=day).alignment = RIGHT
    post = POSTS[(day - 1) % 12]
    ws.cell(row=r, column=2, value=post['hook']).alignment = RIGHT
    ws.cell(row=r, column=3, value=types[(day - 1) % 4]).alignment = RIGHT
    ws.cell(row=r, column=4, value='مخطط').alignment = RIGHT
    r += 1
ws.cell(row=33, column=1, value='إجمالي المنشورات').font = BOLD
ws.cell(row=33, column=2, value='=COUNTA(B2:B31)').font = BOLD

wb.save('/downloads/bridal/build/out/layla-campaign-model.xlsx')
print('workbook saved')
