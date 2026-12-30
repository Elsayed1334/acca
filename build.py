# -*- coding: utf-8 -*-
"""يبني موقع إتقان ACCA من ملفات JSON في data/."""
import json, os, glob, html, subprocess, sys
from cfg import SITE, BRAND_AR, BRAND_EN, EXAMS

ROOT = os.path.dirname(os.path.abspath(__file__))
DATA = os.path.join(ROOT, 'data')
def esc(t): return html.escape(str(t), quote=False)

NAV = [('index.html','الرئيسية','Home'),
       ('start.html','من أين أبدأ','Start here'),
       ('knowledge.html','مستوى المعرفة','Knowledge'),
       ('skills.html','مستوى المهارات','Skills'),
       ('professional.html','المستوى الاحترافي','Strategic'),
       ('booking.html','التسجيل والرسوم','Registration & fees'),
       ('exemptions.html','الإعفاءات','Exemptions'),
       ('formulas.html','المعادلات','Formulas')]

def head(title, desc, url):
    nav = ''.join('<a class="l" href="%s"><span class="ar">%s</span><span class="en">%s</span></a>' % (h,a,e) for h,a,e in NAV)
    return f'''<!doctype html>
<html lang="ar" dir="rtl"><head>
<meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{esc(title)}</title>
<meta name="description" content="{esc(desc)}">
<link rel="canonical" href="{url}">
<meta property="og:title" content="{esc(title)}"><meta property="og:description" content="{esc(desc)}"><meta property="og:type" content="article">
<meta property="og:site_name" content="إتقان ACCA">
<link rel="icon" href="assets/favicon-32.png" sizes="32x32" type="image/png">
<link rel="icon" href="assets/favicon-192.png" sizes="192x192" type="image/png">
<link rel="apple-touch-icon" href="assets/apple-touch-icon.png" sizes="180x180">
<meta property="og:image" content="{SITE}/assets/logo-acca-512.png">
<link rel="stylesheet" href="assets/explain.css?v=1">
</head><body>
<header class="top"><div class="nav">
<a class="brand" href="index.html"><img src="assets/logo-acca-200.png" alt="إتقان ACCA" width="36" height="36"><span class="ar">إتقان ACCA</span><span class="en">Itqan ACCA</span></a>
<span class="sp"></span>
{nav}
<button class="lang" id="lg" type="button">English</button>
</div></header>
<main>
'''

def foot():
    links = ''.join('<a href="%s"><span class="ar">%s</span><span class="en">%s</span></a>' % (h,a,e) for h,a,e in NAV)
    return f'''</main>
<footer><div class="in">
<p><b><span class="ar">إتقان ACCA</span><span class="en">Itqan ACCA</span></b> — <span class="ar">موقع مجاني لدراسة مؤهل ACCA: شرح عربي مفصّل، أمثلة بالأرقام، معادلات، أسئلة مشروحة، محاكي امتحان، وملف PDF لكل فصل.</span><span class="en">A free ACCA study site: detailed explanations, worked numbers, formulas, explained questions, an exam simulator and a PDF for every chapter.</span></p>
<p style="margin:0 0 10px;display:flex;gap:14px;flex-wrap:wrap">{links}<a href="support.html"><span class="ar">ادعم الموقع</span><span class="en">Support</span></a></p>
<p style="display:flex;gap:14px;flex-wrap:wrap"><a href="https://www.itqan-ifrs.com/"><span class="ar">إتقان IFRS</span><span class="en">Itqan IFRS</span></a><a href="https://zomala.itqan-ifrs.com/"><span class="ar">إتقان SOCPA</span><span class="en">Itqan SOCPA</span></a><a href="https://cma.itqan-ifrs.com/"><span class="ar">إتقان CMA</span><span class="en">Itqan CMA</span></a><a href="https://cia.itqan-ifrs.com/"><span class="ar">إتقان CIA</span><span class="en">Itqan CIA</span></a><a href="https://cpa.itqan-ifrs.com/"><span class="ar">إتقان CPA</span><span class="en">Itqan CPA</span></a><a href="https://cfa.itqan-ifrs.com/"><span class="ar">إتقان CFA · FMVA</span><span class="en">Itqan CFA · FMVA</span></a><a href="https://esaa.itqan-ifrs.com/"><span class="ar">إتقان ESAA</span><span class="en">Itqan ESAA</span></a><a href="https://sites.itqan-ifrs.com/"><span class="ar">شبكة إتقان</span><span class="en">Itqan network</span></a></p>
<p class="fine"><span class="ar">من إعداد شبكة إتقان — المحاسب: السيد إبراهيم. المحتوى من تأليفنا ومبني على منهج ACCA الرسمي (BT/MA/FA، سبتمبر ٢٠٢٦ – يونيو ٢٠٢٧)، وليس منقولًا من كتب ACCA أو BPP أو Kaplan. ACCA علامة مسجلة لـ ACCA، وهذا موقع تعليمي مستقل غير تابع لها.</span><span class="en">Prepared by the Itqan network — Accountant: Elsayed Ibrahim. Original content built on ACCA's official syllabus (BT/MA/FA, September 2026 – June 2027); not copied from ACCA, BPP or Kaplan material. ACCA is a registered trademark of ACCA; this is an independent study site, not affiliated with ACCA.</span></p>
</div></footer>
<script>
(function(){{
  var K='acca-lang';
  function setLang(l){{
    document.documentElement.lang=l;
    document.documentElement.dir = l==='ar' ? 'rtl' : 'ltr';
    var b=document.getElementById('lg');
    if(b) b.textContent = l==='ar' ? 'English' : 'العربية';
    try{{localStorage.setItem(K,l)}}catch(e){{}}
  }}
  var saved='ar'; try{{saved=localStorage.getItem(K)||'ar'}}catch(e){{}}
  setLang(saved);
  document.addEventListener('click',function(e){{
    if(e.target && e.target.id==='lg'){{ setLang(document.documentElement.lang==='ar'?'en':'ar'); }}
  }});
  // تقدم المذاكرة
  window.ACCA={{prog:function(){{try{{return JSON.parse(localStorage.getItem('acca-progress')||'{{}}')}}catch(e){{return {{}}}}}},
    done:function(s){{var p=window.ACCA.prog();p[s]=1;try{{localStorage.setItem('acca-progress',JSON.stringify(p))}}catch(e){{}}}},
    undo:function(s){{var p=window.ACCA.prog();delete p[s];try{{localStorage.setItem('acca-progress',JSON.stringify(p))}}catch(e){{}}}}}};
}})();
</script>
</body></html>
'''

def page(title, desc, url, body):
    return head(title, desc, url) + body + foot()

def block(b):
    t = b.get('type')
    if t == 'p':   return '<p>%s</p>' % esc(b['t'])
    if t == 'h':   return '<h3>%s</h3>' % esc(b['t'])
    if t == 'ul':  return '<ul>%s</ul>' % ''.join('<li>%s</li>' % esc(x) for x in b['items'])
    if t == 'ol':  return '<ol>%s</ol>' % ''.join('<li>%s</li>' % esc(x) for x in b['items'])
    if t == 'note':return '<div class="note">%s</div>' % esc(b['t'])
    if t == 'warn':return '<div class="warn">%s</div>' % esc(b['t'])
    if t == 'table':
        hd = ''.join('<th>%s</th>' % esc(h) for h in b['head'])
        rw = ''.join('<tr>%s</tr>' % ''.join('<td>%s</td>' % esc(c) for c in r) for r in b['rows'])
        cap = '<div style="font-weight:800;margin:12px 0 4px">%s</div>' % esc(b['title']) if b.get('title') else ''
        return '%s<div class="tw"><table><thead><tr>%s</tr></thead><tbody>%s</tbody></table></div>' % (cap, hd, rw)
    if t == 'calc':
        ls = ''.join('<div class="cl"><span>%s</span><b>%s</b></div>' % (esc(a), esc(c)) for a, c in b['lines'])
        cap = '<div style="font-weight:800;margin:0 0 6px">%s</div>' % esc(b['title']) if b.get('title') else ''
        return '<div class="calc">%s%s</div>' % (cap, ls)
    if t == 'tree':
        def node(n):
            if isinstance(n, str): return '<li>%s</li>' % esc(n)
            kids = ''.join(node(k) for k in n.get('kids', []))
            return '<li><span class="tn">%s</span>%s</li>' % (esc(n['t']), ('<ul>%s</ul>' % kids) if kids else '')
        return '<ul class="tree">%s</ul>' % ''.join(node(n) for n in b['items'])
    return ''

def mcq_html(qs, lang='ar'):
    out = []
    for j, q in enumerate(qs, 1):
        opts = ''.join('<button class="opt" data-a="%d" data-i="%d" type="button">%s) %s</button>'
                       % (q['a'], k, 'ABCD'[k], esc(o)) for k, o in enumerate(q['o_'+lang]))
        why = q['why_'+lang]
        out.append('<div class="q"><div class="qs">%s%d: %s</div>%s<div class="why">%s</div></div>'
                   % ('س' if lang=='ar' else 'Q', j, esc(q['q_'+lang]), opts, esc(why)))
    return ''.join(out)

MCQ_JS = '''<script>
document.addEventListener('click',function(e){
  var b=e.target.closest('.opt'); if(!b) return;
  var box=b.parentElement; if(box.dataset.ans) return;
  var a=+b.dataset.a, i=+b.dataset.i; box.dataset.ans=1;
  box.querySelectorAll('.opt').forEach(function(o){
    if(+o.dataset.i===a) o.classList.add('right');
    else if(o===b) o.classList.add('wrong');
  });
  box.querySelector('.why').classList.add('show');
});
</script>'''

def chapter(d):
    slug = d['slug']; ex = d['exam']; E = EXAMS[ex]
    chips = ''.join('<a class="chip" href="#s%d">%s</a>' % (i, esc(s['h_ar'])) for i, s in enumerate(d['sections'], 1))
    chips += '<a class="chip gold" href="#q">أسئلة الفصل</a><a class="chip" href="pdfs/%s.pdf" target="_blank" rel="noopener">تحميل PDF</a>' % slug
    out = ['<div class="crumb"><span class="ar">%s</span><span class="en">%s</span></div>' % (esc(d['crumb_ar']), esc(d['crumb_en'])),
           '<h1><span class="ar">%s</span><span class="en">%s</span></h1>' % (esc(d['title_ar']), esc(d['title_en'])),
           '<p class="sub"><span class="ar">%s</span><span class="en">%s</span></p>' % (esc(d['sub_ar']), esc(d['sub_en'])),
           '<div class="chips">%s</div>' % chips]
    if d.get('covers_ar'):
        out.append('<div class="note"><b><span class="ar">بنود المنهج الرسمي في هذا الفصل:</span><span class="en">Official syllabus items in this chapter:</span></b> <span class="ar">%s</span><span class="en">%s</span></div>'
                   % (esc('، '.join(d['covers_ar'])), esc(', '.join(d.get('covers_en', [])))))
    out.append('<section class="sec"><h2><span class="ar">شجرة الفهم</span><span class="en">Understanding tree</span></h2><div class="ar">%s</div><div class="en">%s</div></section>'
               % (block({'type':'tree','items':d['tree']}), block({'type':'tree','items':d['tree_en']})))
    for i, s in enumerate(d['sections'], 1):
        out.append('<section class="sec" id="s%d"><h2><span class="ar">%s</span><span class="en">%s</span></h2><div class="ar">%s</div><div class="en">%s</div></section>'
                   % (i, esc(s['h_ar']), esc(s['h_en']),
                      ''.join(block(b) for b in s['ar']), ''.join(block(b) for b in s['en'])))
    out.append('<section class="sec" id="q"><h2><span class="ar">أسئلة الفصل</span><span class="en">Chapter questions</span></h2>'
               '<div class="ar">%s</div><div class="en">%s</div></section>' % (mcq_html(d['mcq'],'ar'), mcq_html(d['mcq'],'en')))
    out.append('''<div class="sec" style="text-align:center">
<label class="chk"><input type="checkbox" id="done"> <span class="ar">أتممت هذا الفصل</span><span class="en">I finished this chapter</span></label>
<div style="margin-top:12px"><a class="chip" href="%s.html">← <span class="ar">كل فصول %s</span><span class="en">All %s chapters</span></a>%s</div></div>''' % (ex, E['ar'].split(' — ')[0], ex.upper(), (' <a class="chip" href="mock-%s.html"><span class="ar">محاكي الامتحان</span><span class="en">Exam simulator</span></a>' % ex) if has_mock(ex) else ''))
    out.append('<div class="printfoot"><span class="ar">إتقان ACCA — شبكة إتقان — المحاسب: السيد إبراهيم</span><span class="en">Itqan ACCA — Itqan network — Accountant: Elsayed Ibrahim</span></div>')
    out.append(MCQ_JS)
    out.append('''<script>(function(){var s='%s',c=document.getElementById('done'),p=ACCA.prog();
if(p[s]) c.checked=true;
c.addEventListener('change',function(){ if(c.checked) ACCA.done(s); else ACCA.undo(s); });})();</script>''' % slug)
    title = '%s — إتقان ACCA' % d['title_ar']
    return page(title, d['sub_ar'], '%s/%s.html' % (SITE, slug), ''.join(out))

def build_chapter(path):
    d = json.load(open(path, encoding='utf-8'))
    h = chapter(d)
    open(os.path.join(ROOT, d['slug'] + '.html'), 'w', encoding='utf-8').write(h)
    pdf = os.path.join(ROOT, 'pdfs', d['slug'] + '.pdf')
    os.makedirs(os.path.dirname(pdf), exist_ok=True)
    subprocess.run(['google-chrome','--headless','--disable-gpu','--no-sandbox','--no-pdf-header-footer',
                    '--virtual-time-budget=8000','--print-to-pdf=' + pdf,'file://' + os.path.join(ROOT, d['slug'] + '.html')],
                   stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, timeout=240)
    return d['slug']

def load_chapters():
    ds = []
    for f in glob.glob(os.path.join(DATA, '*.json')):
        d = json.load(open(f, encoding='utf-8'))
        if isinstance(d, dict) and 'slug' in d and 'exam' in d:
            ds.append(d)
    ds.sort(key=lambda d: (d['exam'], d['num']))
    return ds

def has_mock(ex):
    return os.path.exists(os.path.join(ROOT, 'data', 'mock-%s.json' % ex))

LEVEL = {'bt':'knowledge','ma':'knowledge','fa':'knowledge',
         'lw':'skills','pm':'skills','tx':'skills','fr':'skills','aa':'skills','fm':'skills',
         'sbl':'professional','sbr':'professional','afm':'professional','apm':'professional','atx':'professional','aaa':'professional'}
LEVEL_NAME = {'knowledge':('مستوى المعرفة','Applied Knowledge'),'skills':('مستوى المهارات','Applied Skills'),'professional':('المستوى الاحترافي','Strategic Professional')}

def exam_page(ex, chs):
    E = EXAMS[ex]
    mocknav = ('<a href="mock-%s.html">محاكي الامتحان</a>' % ex) if has_mock(ex) else ''
    mockcta = ('<div class="cta">جرّب الامتحان بالوقت الحقيقي: <a class="btn" href="mock-%s.html">محاكي %s</a></div>' % (ex, esc(E['ar'].split(' — ')[0]))) if has_mock(ex) else ''
    lv = LEVEL.get(ex,'knowledge')
    cards = ''.join('''<a class="card" href="%s.html"><b>%s</b><span class="t">%s</span><em>%s</em></a>'''
                    % (d['slug'], esc(d['area']), esc(d['title_ar']), esc(d['sub_ar'][:110])) for d in chs)
    fmt = ''.join('<li>%s</li>' % esc(x) for x in E['fmt_ar'])
    body = f'''<div class="crumb">{esc(E['ar'])}</div>
<h1>{esc(E['ar'])}</h1>
<p class="sub">{esc(E['tag_ar'])}</p>
<div class="lvl"><a class="on" href="{lv}.html"><span class="ar">{LEVEL_NAME[lv][0]}</span><span class="en">{LEVEL_NAME[lv][1]}</span><em>{esc(E['ar'])}</em></a>
<a href="plan-{ex}.html">خطة أسبوعية</a><a href="formulas.html">المعادلات</a>{mocknav}</div>
<section class="sec"><h2>شكل الامتحان</h2><ul>{fmt}</ul>
<p class="fine">المصدر: ACCA — صفحة أساسيات {esc(E['full_ar'])} الرسمية.</p></section>
<h2 class="sh">فصول {esc(E['ar'].split(' — ')[0])}</h2>
<div class="grid">{cards}</div>
{mockcta}
<p class="fine">التقدم: <span id="prog">—</span></p>
<script>(function(){{var p=ACCA.prog(),n=0,list=%s;
list.forEach(function(s){{if(p[s])n++;}});
document.getElementById('prog').textContent=n+' / '+list.length+' فصول مكتملة';}})();</script>'''
    body = body % json.dumps([d['slug'] for d in chs])
    return page('%s — إتقان ACCA' % E['ar'], E['tag_ar'], '%s/%s.html' % (SITE, ex), body)

def level_page(kind):
    if kind == 'knowledge':
        exams = ['bt','ma','fa']; live = True
    elif kind == 'skills':
        exams = ['lw','pm','tx','fr','aa','fm']; live = True
    else:
        exams = ['sbl','sbr','afm','apm','atx','aaa']; live = False
    names_ar = {'lw':'LW — قانون الأعمال','pm':'PM — إدارة الأداء','tx':'TX — الضرائب','fr':'FR — التقارير المالية','aa':'AA — المراجعة والتأكيد','fm':'FM — الإدارة المالية',
                'sbl':'SBL — القيادة الاستراتيجية','sbr':'SBR — التقارير الاستراتيجية','afm':'AFM — الإدارة المالية المتقدمة','apm':'APM — إدارة الأداء المتقدمة','atx':'ATX — الضرائب المتقدمة','aaa':'AAA — المراجعة المتقدمة'}
    names_en = {'lw':'Corporate and Business Law','pm':'Performance Management','tx':'Taxation','fr':'Financial Reporting','aa':'Audit and Assurance','fm':'Financial Management',
                'sbl':'Strategic Business Leader','sbr':'Strategic Business Reporting','afm':'Advanced Financial Management','apm':'Advanced Performance Management','atx':'Advanced Taxation','aaa':'Advanced Audit and Assurance'}
    ttl = {'knowledge':('مستوى المعرفة التطبيقية','Applied Knowledge'),'skills':('مستوى المهارات التطبيقية','Applied Skills'),'professional':('المستوى الاحترافي الاستراتيجي','Strategic Professional')}[kind]
    cards = ''
    for x in exams:
        if x in EXAMS:
            E = EXAMS[x]
            cards += '<a class="card" href="%s.html"><b>%s</b><span class="t">%s</span><em>%s</em></a>' % (x, x.upper(), esc(E['ar']), esc(E['tag_ar']))
        else:
            cards += '<div class="card" style="border-top-color:#c9d3dd"><b>%s</b><span class="t">%s</span><em>%s</em><em style="color:#a3232b;font-weight:700">%s</em></div>' % (
                x.upper(), esc(names_ar[x]), esc(names_en[x]), 'المرحلة القادمة' if live else 'المرحلة القادمة')
    note = ('<div class="note">مستوى المعرفة كامل: ثلاثة امتحانات بشرح عربي مفصّل، أمثلة، أسئلة ومحاكي.</div>'
            if kind == 'knowledge' else
            '<div class="note">مستوى المهارات: ستة امتحانات بشرح عربي مفصّل وأمثلة وأسئلة مشروحة ومحاكي، بنفس عمق مستوى المعرفة.</div>'
            if kind == 'skills' else
            '<div class="note">هذا المستوى في المرحلة القادمة. مستوى المعرفة (BT وMA وFA) جاهز الآن بالكامل، ويشتغل كل مستوى لوحده بمبدّل واضح بين المستويات.</div>')
    body = f'''<div class="crumb">مستويات مؤهل ACCA</div>
<h1>{esc(ttl[0])}</h1>
<p class="sub">{esc(ttl[1])}</p>
{note}
<div class="grid">{cards}</div>'''
    return page('%s — إتقان ACCA' % ttl[0], ttl[0] + ' — ' + ttl[1], '%s/%s.html' % (SITE, kind), body)

def build():
    chs = load_chapters()
    for d in chs:
        EXAMS[d['exam']]['chapters'].append(d)
    for ex in EXAMS:
        open(os.path.join(ROOT, ex + '.html'), 'w', encoding='utf-8').write(exam_page(ex, EXAMS[ex]['chapters']))
    for k in ('knowledge','skills','professional'):
        open(os.path.join(ROOT, k + '.html'), 'w', encoding='utf-8').write(level_page(k))
    # index
    kb = EXAMS['bt']['chapters'] + EXAMS['ma']['chapters'] + EXAMS['fa']['chapters']
    lvlcards = ''
    for ex, sub in (('bt','المستوى الأول: أساسيات الأعمال'),('ma','المستوى الأول: المحاسبة الإدارية'),('fa','المستوى الأول: المحاسبة المالية')):
        E = EXAMS[ex]
        lvlcards += '<a class="card" href="%s.html"><b>%s</b><span class="t">%s</span><em>%s</em></a>' % (ex, ex.upper(), esc(E['ar']), esc(E['tag_ar']))
    body = f'''<div class="crumb">شبكة إتقان · مؤهل ACCA</div>
<h1>إتقان ACCA — المؤهل المهني بالعربي</h1>
<p class="sub">شرح عربي مفصّل لكل موضوع في مستوى المعرفة التطبيقية: BT وMA وFA — شجرة فهم لكل فصل، شرح بند بند على المنهج الرسمي، أمثلة رقمية كاملة، معادلات، أسئلة بإجابات مشروحة، محاكي امتحان بالوقت، وملف PDF لكل فصل. مجاني بالكامل.</p>
<div class="chips"><a class="chip gold" href="knowledge.html">ابدأ مستوى المعرفة</a><a class="chip" href="booking.html">التسجيل والرسوم</a><a class="chip" href="exemptions.html">الإعفاءات</a><a class="chip" href="formulas.html">المعادلات</a></div>
<section class="sec"><h2>مؤهل ACCA في سطور</h2>
<ul>
<li>١٣ امتحانًا على ثلاثة مستويات: ٣ في مستوى المعرفة (BT، MA، FA)، و٦ في مستوى المهارات، و٤ في المستوى الاحترافي (اثنان إلزاميان + اثنان اختياريان).</li>
<li>مستوى المعرفة امتحانات على الحاسب بنظام الطلب (on-demand): تحجز وتدخل في أي وقت تقريبًا في مركز معتمد، وليس في مواعيد جلسات مارس/يونيو/سبتمبر/ديسمبر.</li>
<li>كل امتحان في مستوى المعرفة ساعتان و١٠٠ درجة، والنجاح من ٥٠.</li>
<li>بعد الامتحانات: وحدة الأخلاق والمهارات المهنية (EPSM)، وسنوات خبرة عملية (PER) ٣٦ شهرًا، ثم العضوية.</li>
<li>الرسوم: تسجيل أولي £89، اشتراك سنوي £146 (٢٠٢٧)، وامتحانات مستوى المعرفة رسومها يحددها المركز أو منصة الامتحان عن بعد.</li>
</ul>
<p class="fine">الأرقام من صفحات ACCA الرسمية (ديسمبر ٢٠٢٦). راجع <a href="booking.html">صفحة التسجيل والرسوم</a> للتفاصيل والروابط.</p></section>
<h2 class="sh">المستويات</h2>
<div class="grid">{lvlcards}<div class="card" style="border-top-color:#c9d3dd"><b>SKILLS · STRATEGIC</b><span class="t">مستوى المهارات والمستوى الاحترافي</span><em>ستة امتحانات مهارات وأربعة احترافية — المرحلة القادمة</em></div></div>
<div class="cta">المستوى الأول جاهز الآن — {len(kb)} فصلًا كاملًا: <a class="btn" href="knowledge.html">ابدأ من هنا</a></div>
<section class="sec"><h2>كل فصل فيه إيه</h2>
<div class="grid">
<div class="card"><b>01</b><span class="t">شجرة الفهم</span><em>خريطة الفصل كاملة قبل أي تفصيل</em></div>
<div class="card"><b>02</b><span class="t">الفكرة ببساطة</span><em>لماذا يهم الموضوع ومن أين يبدأ الحل</em></div>
<div class="card"><b>03</b><span class="t">التفاصيل بند بند</span><em>كل بند في المنهج الرسمي مشروح</em></div>
<div class="card"><b>04</b><span class="t">مثال رقمي</span><em>أرقام كاملة وقيود وجداول</em></div>
<div class="card"><b>05</b><span class="t">أخطاء شائعة</span><em>أكثر ما يُخطئ فيه الدارسون</em></div>
<div class="card"><b>06</b><span class="t">أسئلة مشروحة</span><em>اختيار من متعدد بإجابة وتعليل</em></div>
<div class="card"><b>07</b><span class="t">ملخص ومعادلات</span><em>مراجعة سريعة قبل الامتحان</em></div>
<div class="card"><b>08</b><span class="t">PDF للتحميل</span><em>الفصل كامل للطباعة والمذاكرة</em></div>
</div></section>'''
    open(os.path.join(ROOT,'index.html'),'w',encoding='utf-8').write(page('إتقان ACCA — شرح مؤهل ACCA بالعربي','شرح عربي مفصّل لمؤهل ACCA: BT وMA وFA بمستوى المعرفة — أمثلة، معادلات، أسئلة مشروحة، محاكي امتحان وPDF مجانًا.',SITE+'/',body))
    # sitemap
    urls = ['index.html','start.html','knowledge.html','skills.html','professional.html','booking.html','exemptions.html','formulas.html','support.html'] + [x+'.html' for x in EXAMS] + [d['slug']+'.html' for d in chs] + ['mock-%s.html'%x for x in EXAMS if has_mock(x)] + ['plan-%s.html'%x for x in EXAMS if any(d['exam']==x for d in chs)]
    sm = '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + ''.join(
        '  <url><loc>%s/%s</loc><changefreq>weekly</changefreq></url>\n' % (SITE, u.replace('index.html','')) for u in urls) + '</urlset>\n'
    open(os.path.join(ROOT,'sitemap.xml'),'w',encoding='utf-8').write(sm)
    open(os.path.join(ROOT,'robots.txt'),'w',encoding='utf-8').write('User-agent: *\nAllow: /\nSitemap: %s/sitemap.xml\n' % SITE)
    open(os.path.join(ROOT,'CNAME'),'w').write('acca.itqan-ifrs.com\n')
    print('built pages; chapters:', len(chs))

if __name__ == '__main__':
    args = sys.argv[1:]
    if args and args[0] == 'chapter':
        for f in args[1:]: print('chapter', build_chapter(f))
    else:
        build()
