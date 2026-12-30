# -*- coding: utf-8 -*-
"""صفحة «من أين أبدأ» + خطة دراسة أسبوعية لكل مادة، مولّدة من الفصول الحقيقية."""
import os, json
from build import page, esc, ROOT, load_chapters
from cfg import SITE, EXAMS

LEVELS = [('knowledge', 'مستوى المعرفة التطبيقية', 'Applied Knowledge', ['bt','ma','fa']),
          ('skills', 'مستوى المهارات التطبيقية', 'Applied Skills', ['lw','pm','tx','fr','aa','fm']),
          ('professional', 'المستوى الاحترافي الاستراتيجي', 'Strategic Professional', ['sbl','sbr','afm','apm','atx','aaa'])]
def arnum(n):
    return str(n).translate(str.maketrans('0123456789','٠١٢٣٤٥٦٧٨٩'))

def weeks(n):
    return '%s أسابيع' % arnum(n) if 3 <= n <= 10 else '%s أسبوعًا' % arnum(n)

HOURS = {'knowledge': '٦–٨ ساعات', 'skills': '٨–١٠ ساعات', 'professional': '١٠–١٢ ساعة'}

def write(name, title, desc, body):
    open(os.path.join(ROOT, name), 'w', encoding='utf-8').write(page(title, desc, '%s/%s' % (SITE, name), body))

def plan(ex, chs, lv):
    E = EXAMS[ex]
    rows = []
    for i, d in enumerate(chs, 1):
        rows.append('<tr><td>%d</td><td><a href="%s.html">%s</a></td><td>اقرأ الفصل كاملًا، حلّ الأسئلة الخمسة، ونزّل PDF للمراجعة</td><td>%s</td></tr>'
                    % (i, d['slug'], esc(d['title_ar']), HOURS[lv]))
    n = len(chs)
    rows.append('<tr><td>%d</td><td>مراجعة شاملة</td><td>أعد قراءة شجرة الفهم لكل فصل + صفحة <a href="formulas.html">المعادلات</a>، وراجع الأسئلة اللي أخطأت فيها</td><td>%s</td></tr>' % (n+1, HOURS[lv]))
    if ex in ('bt','ma','fa','lw','pm','tx','fr','aa','fm'):
        rows.append('<tr><td>%d</td><td>محاكي الامتحان</td><td>حل <a href="mock-%s.html">المحاكي</a> بالوقت الحقيقي مرة أو مرتين، وراجع كل خطأ بشرحه</td><td>٤–٦ ساعات</td></tr>' % (n+2, ex))
    else:
        rows.append('<tr><td>%d</td><td>تدريب على دراسة الحالة</td><td>حل متطلب إنشائي بالوقت من امتحان سابق رسمي، ثم قارن إجابتك بمخطط الدرجات</td><td>٤–٦ ساعات</td></tr>' % (n+2))
    body = '''<div class="crumb">%s</div>
<h1>خطة دراسة أسبوعية — %s</h1>
<p class="sub">خطة واقعية على %s: أسبوع لكل فصل، ثم أسبوع مراجعة، ثم أسبوع تدريب على الامتحان. عدّل السرعة على وقتك، لكن لا تحذف أسبوع المراجعة.</p>
<div class="chips"><a class="chip gold" href="%s.html">صفحة %s</a><a class="chip" href="start.html">من أين أبدأ</a><a class="chip" href="formulas.html">المعادلات</a></div>
<section class="sec"><h2>الجدول</h2>
<div class="tw"><table><thead><tr><th>الأسبوع</th><th>الفصول</th><th>المهام</th><th>الوقت المقترح</th></tr></thead><tbody>%s</tbody></table></div>
<div class="note"><b>الوقت الكلي:</b> %s × %s = ما يقارب %s ساعة دراسة موجّهة، غير شاملة وقت القراءة الحرة.</div></section>
<section class="sec"><h2>كيف تذاكر الفصل</h2>
<ol><li>اقرأ الشرح العربي كاملًا مرة واحدة بلا توقف.</li>
<li>ارجع لشجرة الفهم وأعد بناء الفصل في ذهنك من الشجرة وحدها.</li>
<li>حلّ الأمثلة المحسوبة بيدك قبل النظر للحل.</li>
<li>حل الأسئلة الخمسة، وسجّل سبب كل خطأ لا الإجابة فقط.</li>
<li>نزّل PDF وضعه للمراجعة السريعة قبل الامتحان.</li></ol></section>
<section class="sec"><h2>شكل الامتحان</h2><ul>%s</ul>
<p class="fine">المصدر: ACCA — صفحة أساسيات %s الرسمية.</p></section>''' % (
        esc(E['ar']), esc(E['ar'].split(' — ')[0]), weeks(n + 2), ex, esc(E['ar'].split(' — ')[0]),
        ''.join(rows), arnum(n + 2), HOURS[lv], arnum((n + 2) * int(HOURS[lv].split('–')[0].translate(str.maketrans('٠١٢٣٤٥٦٧٨٩','0123456789')))),
        ''.join('<li>%s</li>' % esc(x) for x in E['fmt_ar']), esc(E['full_ar']))
    write('plan-%s.html' % ex, 'خطة دراسة %s — إتقان ACCA' % E['ar'].split(' — ')[0],
          'خطة دراسة أسبوعية لمادة %s: أسبوع لكل فصل، مراجعة، ثم تدريب على الامتحان.' % E['ar'].split(' — ')[0], body)

def start_page(chs_by_ex):
    blocks = []
    for key, ar, en, exs in LEVELS:
        cards = ''
        for ex in exs:
            E = EXAMS[ex]
            cards += ('<a class="card" href="%s.html"><b>%s</b><span class="t">%s</span><em>%s فصول · خطة %s</em></a>'
                      % (ex, esc(E['ar'].split(' — ')[0]), esc(E['ar'].split(' — ')[1] if ' — ' in E['ar'] else ''),
                         arnum(len(chs_by_ex.get(ex, []))), weeks(len(chs_by_ex.get(ex, [])) + 2)))
        blocks.append('<h2 class="sh">%s</h2><div class="grid">%s</div>' % (esc(ar), cards))
    body = '''<div class="crumb">دليل البداية</div>
<h1>من أين أبدأ؟</h1>
<p class="sub">مسار واضح من الصفر: اعرف مستواك، ابدأ بالمادة الأولى في مستواك، ثم امشِ بالترتيب. كل مادة لها خطة أسبوعية جاهزة، وكل فصل فيه شرح وأسئلة وPDF.</p>
<div class="chips"><a class="chip gold" href="#steps">الخطوات</a><a class="chip" href="#how">كيف تذاكر</a><a class="chip" href="#order">الترتيب</a><a class="chip" href="booking.html">التسجيل والرسوم</a></div>

<section class="sec" id="steps"><h2>خمس خطوات للبداية</h2>
<ol>
<li><b>حدد نقطة دخولك.</b> إن كان لديك مؤهل جامعي في المحاسبة أو ما يعادله، افحص <a href="exemptions.html">صفحة الإعفاءات</a> أولًا: قد تُعفى من بعض امتحانات مستوى المعرفة أو المهارات، والبدء من المكان الصحيح يوفر شهورًا ورسومًا.</li>
<li><b>افتح صفحة <a href="booking.html">التسجيل والرسوم</a></b> واعرف الخطوات والرسوم الرسمية ومواعيد الجلسات قبل أن تحجز أي شيء.</li>
<li><b>ابدأ بمادتك الأولى</b> من الجدول أدناه، وافتح صفحتها ثم خطتها الأسبوعية.</li>
<li><b>امشِ أسبوعًا بفصل واحد.</b> اقرأ، ثم شجرة الفهم، ثم الأمثلة بيدك، ثم الأسئلة الخمسة، ثم نزّل PDF.</li>
<li><b>اختم كل مادة بمحاكي الامتحان</b> (حيث يتوفر) بالوقت الحقيقي، وراجع كل خطأ بشرحه قبل أن تنتقل للمادة التالية.</li>
</ol>
<div class="note"><b>قاعدة عملية:</b> لا تنتقل لمادة جديدة قبل أن تحل محاكي المادة السابقة مرة واحدة على الأقل وتحصل على ٥٠٪ أو أكثر. النجاح في ACCA تراكمي، والفجوة في مادة تظهر في المادة التالية.</div>
</section>

%s

<section class="sec" id="how"><h2>كيف تذاكر الفصل الواحد</h2>
<ol><li>اقرأ الشرح كاملًا مرة واحدة بلا توقف لفهم الصورة.</li>
<li>ارجع لشجرة الفهم وأعد بناء الفصل منها وحدها.</li>
<li>حل الأمثلة المحسوبة بيدك، وقارن بعدها.</li>
<li>حل الأسئلة الخمسة وسجّل سبب الخطأ لا الإجابة.</li>
<li>ضع PDF للمراجعة قبل الامتحان بأسبوع.</li></ol>
<div class="warn">أكثر خطأ يهدر الوقت: القراءة بلا حل. المادة تُتقن بحل الأسئلة والأمثلة، والقراءة وحدها تعطي إحساسًا زائفًا بالفهم.</div>
</section>

<section class="sec" id="order"><h2>الترتيب المقترح بين المواد</h2>
<ul>
<li><b>مستوى المعرفة:</b> BT ثم MA ثم FA. BT يبني مفردات الأعمال، وMA يبني أدوات التكلفة، وFA يبني القيد والقوائم التي تحتاجها بقية المواد.</li>
<li><b>مستوى المهارات:</b> LW وTX يمكن أخذهما مبكرًا لأنهما مستقلان نسبيًا. FR وAA وFM تحتاج أساس FA. PM يحتاج أساس MA. الترتيب المقترح: LW ثم PM ثم TX ثم FR ثم AA ثم FM، أو FR قبل AA لأنه أساس التقارير.</li>
<li><b>المستوى الاحترافي:</b> SBL وSBR أساسيان. SBR يحتاج FR قويًا، وSBL يحتاج فهمًا عامًا للأعمال. ثم اختر مادتين اختياريتين بحسب مسارك: AFM للمالية، APM للأداء، ATX للضرائب، AAA للمراجعة.</li>
</ul>
<p class="fine">الترتيب إرشادي وليس شرطًا رسميًا من ACCA؛ القيد الرسمي الوحيد هو إتمام المستويات بالترتيب وعدد الامتحانات في الجلسة.</p>
</section>

<section class="sec"><h2>روابط سريعة</h2>
<div class="chips"><a class="chip" href="knowledge.html">مستوى المعرفة</a><a class="chip" href="skills.html">مستوى المهارات</a><a class="chip" href="professional.html">المستوى الاحترافي</a><a class="chip" href="booking.html">التسجيل والرسوم</a><a class="chip" href="exemptions.html">الإعفاءات</a><a class="chip" href="formulas.html">المعادلات</a><a class="chip gold" href="support.html">ادعم الموقع</a></div>
</section>''' % ''.join(blocks)
    write('start.html', 'من أين أبدأ — إتقان ACCA',
          'مسار واضح للبداية في مؤهل ACCA: تحديد نقطة الدخول، ترتيب المواد، وكيف تذاكر الفصل الواحد.', body)

def main():
    chs = load_chapters()
    by = {}
    for d in chs:
        by.setdefault(d['exam'], []).append(d)
    for key, ar, en, exs in LEVELS:
        for ex in exs:
            if by.get(ex):
                plan(ex, sorted(by[ex], key=lambda d: d['num']), key)
    start_page(by)
    print('plans + start written; exams with plans:', len(by))

if __name__ == '__main__':
    main()
