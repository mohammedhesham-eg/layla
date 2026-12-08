# -*- coding: utf-8 -*-
"""Final archives: identity zip, posts zip, working-files zip + SHA256 manifest."""
import os, zipfile, hashlib, shutil, glob

B = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(B, 'out')
DIST = os.path.join(B, 'dist')
os.makedirs(DIST, exist_ok=True)

# use the recalculated workbook (with cached values)
shutil.copy('/tmp/recalc/layla-campaign-model.xlsx', os.path.join(OUT, 'layla-campaign-model.xlsx'))

README_ID = '''أرشيف هوية لَيلَة
==================
دراسة بورتفوليو افتراضية. ليس برانداً قائماً.

المحتوى:
- layla-brandbook.pdf كتاب الهوية ١٠ صفحات
- layla-identity-board.png لوحة الهوية
- layla-logo-lockup-light/dark الشعار بنسختين
- layla-character-yasmin-4poses ولوحة الأوضاع الأربعة المنفصلة
- fonts/ الخطوط المفتوحة وحقوقها
- النسخ بامتداد svg أصول قابلة للتعديل بنص حي

الحدود: ممنوع تقديم الرسوم كمنتجات حقيقية، والاسم يحتاج فحص علامة تجارية قبل الاستخدام التجاري.
'''

README_POSTS = '''أرشيف منشورات لَيلَة
====================
دراسة بورتفوليو افتراضية. ليس برانداً قائماً.

المحتوى:
- ١٢ تصميماً نهائياً PNG بمقاس ١٠٨٠ في ١٣٥٠
- ١٢ أصلاً قابلاً للتعديل SVG بنص حي
- layla-captions.md الكابشنز بالمصري
- layla-calendar-30d.csv تقويم نشر ٣٠ يوماً

الحدود: ممنوع إضافة أسعار أو ادعاء خامة أو مقاس أو مخزون على التصاميم.
'''

README_WORK = '''ملفات العمل الكاملة لحملة لَيلَة
================================
دراسة بورتفوليو افتراضية. ليس برانداً قائماً. كل الأرقام أمثلة مؤلفة للتدريب.

المحتوى:
- layla-portfolio.pdf البورتفوليو ١٤ صفحة
- layla-brandbook.pdf كتاب الهوية ١٠ صفحات
- layla-operations-dossier.pdf ملف التشغيل ١٠ صفحات
- layla-campaign-model.xlsx النموذج المالي، ٧ شيتات بمعادلات محسوبة
- layla-ad-30s-silent.mp4 فيديو ٣٠ ثانية صامت، ١٠٨٠ في ١٩٢٠
- posts/ التصاميم النهائية ومصادرها
- identity/ الهوية والشخصية
- docs/ مسودات المراجعة الأربع بصيغتي وورد وماركداون
- video/ مشاهد الفيديو الستة
- layla-captions.md و layla-calendar-30d.csv و layla-video-timing.md
- fonts/ الخطوط المفتوحة وحقوقها
- src/ سكربتات التوليد بلغة بايثون
- SHA256SUMS.txt بصمات التحقق لكل ملف

إعادة البناء:
1. ثبتي بايثون ٣ مع Pillow وopenpyxl وpython-docx وfontTools
2. الخطوط المطلوبة موجودة في fonts/، ثبتيها أو عدلي المسارات في src/brand.py
3. من مجلد src شغلي بالترتيب:
   python3 artworks.py && python3 identity.py && python3 scenes.py
   python3 portfolio.py && python3 brandbook.py && python3 dossier.py
   python3 model.py && python3 docs_build.py && python3 captions.py
4. الفيديو يتبنى بأمر ffmpeg من مجلد out/video (انظري سجل البناء في notes-build.txt)
5. لإعادة حساب الإكسل: افتحيه في LibreOffice واحفظيه ليتخزن الكاش

الحدود الكاملة في صفحة الحدود النهائية من ملف التشغيل.
'''

def zwrite(zf, path, arc):
    zf.write(path, arc)

def make_zip(name, items, readme):
    zp = os.path.join(DIST, name)
    with zipfile.ZipFile(zp, 'w', zipfile.ZIP_DEFLATED) as zf:
        zf.writestr('README.txt', readme)
        for src, arc in items:
            zwrite(zf, src, arc)
    # CRC test
    with zipfile.ZipFile(zp) as zf:
        bad = zf.testzip()
        assert bad is None, bad
    print('zip', name, len(zipfile.ZipFile(zp).namelist()), 'entries')
    return zp

def g(pat):
    return sorted(glob.glob(os.path.join(OUT, pat)))

# identity zip
items = [(os.path.join(OUT, 'layla-brandbook.pdf'), 'layla-brandbook.pdf'),
         (os.path.join(OUT, 'identity', 'layla-identity-board.png'), 'layla-identity-board.png'),
         (os.path.join(OUT, 'identity', 'layla-identity-board.svg'), 'layla-identity-board.svg')]
for f in g('identity/layla-logo-lockup-*') + g('identity/layla-character-*'):
    items.append((f, os.path.basename(f)))
for f in g('fonts/*'):
    items.append((f, 'fonts/' + os.path.basename(f)))
id_zip = make_zip('layla-identity.zip', items, README_ID)

# posts zip
items = []
for f in g('posts/*.png') + g('posts/*.svg'):
    items.append((f, os.path.basename(f)))
items += [(os.path.join(OUT, 'layla-captions.md'), 'layla-captions.md'),
          (os.path.join(OUT, 'layla-calendar-30d.csv'), 'layla-calendar-30d.csv')]
posts_zip = make_zip('layla-posts.zip', items, README_POSTS)

# working files zip
items = []
for f in ['layla-portfolio.pdf', 'layla-brandbook.pdf', 'layla-operations-dossier.pdf',
          'layla-campaign-model.xlsx', 'layla-ad-30s-silent.mp4',
          'layla-captions.md', 'layla-calendar-30d.csv', 'layla-video-timing.md']:
    items.append((os.path.join(OUT, f), f))
for f in g('posts/*'):
    items.append((f, 'posts/' + os.path.basename(f)))
for f in g('identity/*'):
    items.append((f, 'identity/' + os.path.basename(f)))
for f in g('docs/*'):
    items.append((f, 'docs/' + os.path.basename(f)))
for f in g('video/layla-scene-*.png'):
    items.append((f, 'video/' + os.path.basename(f)))
for f in g('fonts/*'):
    items.append((f, 'fonts/' + os.path.basename(f)))
for f in sorted(glob.glob(os.path.join(B, '*.py'))):
    items.append((f, 'src/' + os.path.basename(f)))

# manifest over everything in working zip
lines = []
for src, arc in items:
    h = hashlib.sha256(open(src, 'rb').read()).hexdigest()
    lines.append(f'{h}  {arc}')
work_zip_path = os.path.join(DIST, 'layla-working-files.zip')
with zipfile.ZipFile(work_zip_path, 'w', zipfile.ZIP_DEFLATED) as zf:
    zf.writestr('README.txt', README_WORK)
    zf.writestr('SHA256SUMS.txt', '\n'.join(lines) + '\n')
    for src, arc in items:
        zf.write(src, arc)
with zipfile.ZipFile(work_zip_path) as zf:
    assert zf.testzip() is None
print('zip layla-working-files.zip', len(zipfile.ZipFile(work_zip_path).namelist()), 'entries')

# top-level sha256 of the xlsx for reporting
print('xlsx sha256:', hashlib.sha256(open(os.path.join(OUT, 'layla-campaign-model.xlsx'), 'rb').read()).hexdigest())
for z in [id_zip, posts_zip, work_zip_path]:
    print(z, os.path.getsize(z))
