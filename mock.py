# -*- coding: utf-8 -*-
"""يبني محاكي الامتحان لكل مستوى من بنك أسئلة الفصول + أسئلة متعددة المهام."""
import json, glob, os, random
from build import page, esc, ROOT, load_chapters
from cfg import SITE, EXAMS

SPEC = {'bt': dict(a1=16, a2=30, mtq=6, mtq_marks=4, mins=120),
        'ma': dict(a1=0,  a2=35, mtq=3, mtq_marks=10, mins=120),
        'fa': dict(a1=0,  a2=35, mtq=2, mtq_marks=15, mins=120),
        'lw': dict(a1=20, a2=25, mtq=5, mtq_marks=6, mins=120),
        'pm': dict(a1=0,  a2=15, mtq=3, mtq_marks=10, mins=180),
        'tx': dict(a1=0,  a2=15, mtq=3, mtq_marks=10, mins=180),
        'fr': dict(a1=0,  a2=15, mtq=3, mtq_marks=10, mins=180),
        'aa': dict(a1=0,  a2=15, mtq=3, mtq_marks=10, mins=180),
        'fm': dict(a1=0,  a2=15, mtq=3, mtq_marks=10, mins=180)}

def build(ex):
    chs = [d for d in load_chapters() if d['exam'] == ex]
    bank = []
    for d in chs:
        for q in d['mcq']:
            bank.append(dict(q, src=d['slug']))
    mtqs = []
    p = os.path.join(ROOT, 'data', 'mock-%s.json' % ex)
    if os.path.exists(p):
        mtqs = json.load(open(p, encoding='utf-8'))['mtq']
    spec = SPEC[ex]
    body = f'''<div class="crumb">{esc(EXAMS[ex]['ar'])}</div>
<h1>محاكي {esc(EXAMS[ex]['ar'].split(' — ')[0])} — امتحان بالوقت الحقيقي</h1>
<p class="sub">نفس زمن الامتحان: {esc(EXAMS[ex]['time_ar'])}. القسم أ أسئلة موضوعية، والقسم ب أسئلة متعددة المهام على سيناريو، وكلها بدرجاتها الرسمية. اختر الإجابة ثم اضغط «سلّم الامتحان» لتصحيح كل سؤال بشرحه. الأسئلة الإنشائية الطويلة تُتدرَّب في تمارين الفصول المحسوبة.</p>
<div class="bar"><span id="clock">⏱ 02:00:00</span><span id="cnt">٠ / ٠</span><button class="b" id="submit" type="button">سلّم الامتحان</button><button class="b" id="restart" type="button" style="background:#e8d3ae">إعادة</button></div>
<div id="exam"></div>
<div id="result"></div>
<div class="printfoot"><span class="ar">إتقان ACCA — شبكة إتقان</span></div>
<script>
var BANK = {json.dumps(bank, ensure_ascii=False)};
var MTQ = {json.dumps(mtqs, ensure_ascii=False)};
var SPEC = {json.dumps(spec)};
(function(){{
  var L = document.documentElement.lang || 'ar';
  function pick(n, arr){{ var c = arr.slice(); for(var i=c.length-1;i>0;i--){{var j=Math.floor(Math.random()*(i+1));var t=c[i];c[i]=c[j];c[j]=t;}} return c.slice(0,n); }}
  var A = pick(SPEC.a1+SPEC.a2, BANK);
  var one = A.slice(0, SPEC.a1), two = A.slice(SPEC.a1);
  var qs = [];
  one.forEach(function(q){{ qs.push({{q:q, marks:1}}); }});
  two.forEach(function(q){{ qs.push({{q:q, marks:2}}); }});
  var mt = pick(SPEC.mtq, MTQ);
  var total = qs.reduce(function(s,x){{return s+x.marks;}},0) + mt.length*SPEC.mtq_marks;
  var answers = {{}};
  function h(s){{ return String(s).replace(/&/g,'&amp;').replace(/</g,'&lt;').replace(/>/g,'&gt;'); }}
  var out = [];
  out.push('<h2 class="sh">'+(L==='ar'?'القسم أ':'Section A')+'</h2>');
  qs.forEach(function(x, i){{
    var q = x.q, opts = q['o_'+(L==='ar'?'ar':'en')];
    out.push('<div class="q" id="q'+i+'"><div class="qs">'+(i+1)+'. '+h(q['q_'+(L==='ar'?'ar':'en')])+' <span style="color:#8a6a33;font-size:14px">('+x.marks+(L==='ar'?' درجة':' mark')+')</span></div>');
    opts.forEach(function(o,k){{ out.push('<button class="opt" type="button" data-q="'+i+'" data-i="'+k+'">'+'ABCD'[k]+') '+h(o)+'</button>'); }});
    out.push('<div class="why" id="w'+i+'"></div></div>');
  }});
  out.push('<h2 class="sh">'+(L==='ar'?'القسم ب — أسئلة متعددة المهام':'Section B — multi-task questions')+'</h2>');
  var off = qs.length;
  mt.forEach(function(m, mi){{
    out.push('<div class="sec"><h3>'+h(m['scenario_'+(L==='ar'?'ar':'en')])+'</h3>');
    m.items.forEach(function(it, ii){{
      var idx = off + mi*100 + ii;
      out.push('<div class="q" id="q'+idx+'"><div class="qs">'+(mi+1)+'.'+(ii+1)+' '+h(it['q_'+(L==='ar'?'ar':'en')])+' <span style="color:#8a6a33;font-size:14px">('+it.marks+(L==='ar'?' درجة':' mark')+')</span></div>');
      it['o_'+(L==='ar'?'ar':'en')].forEach(function(o,k){{ out.push('<button class="opt" type="button" data-q="'+idx+'" data-i="'+k+'">'+'ABCD'[k]+') '+h(o)+'</button>'); }});
      out.push('<div class="why" id="w'+idx+'"></div></div>');
    }});
    out.push('</div>');
  }});
  document.getElementById('exam').innerHTML = out.join('');
  document.getElementById('exam').addEventListener('click', function(e){{
    var b = e.target.closest('.opt'); if(!b || done) return;
    var qi = b.dataset.q;
    answers[qi] = +b.dataset.i;
    var box = b.parentElement;
    box.querySelectorAll('.opt').forEach(function(o){{ o.style.borderColor=''; o.style.background=''; }});
    b.style.borderColor = '#d79d49'; b.style.background = '#fffaf0';
    var n = Object.keys(answers).length, all = qs.length + mt.reduce(function(s,m){{return s+m.items.length;}},0);
    document.getElementById('cnt').textContent = n + ' / ' + all;
  }});
  var done = false, left = SPEC.mins*60, timer;
  function tick(){{
    var m = Math.floor(left/60), s = left%60;
    document.getElementById('clock').textContent = '⏱ ' + String(m).padStart(2,'0') + ':' + String(s).padStart(2,'0');
    if(left<=0){{ submit(); return; }}
    left--; 
  }}
  timer = setInterval(tick, 1000); tick();
  function submit(){{
    if(done) return; done = true; clearInterval(timer);
    var score = 0, all = 0;
    qs.forEach(function(x,i){{
      all += x.marks;
      var w = document.getElementById('w'+i), box = document.getElementById('q'+i);
      box.querySelectorAll('.opt').forEach(function(o){{
        if(+o.dataset.i===x.q.a) o.classList.add('right');
        else if(answers[i]===+o.dataset.i) o.classList.add('wrong');
      }});
      if(answers[i]===x.q.a) score += x.marks;
      w.innerHTML = '<b>'+(L==='ar'?'الإجابة الصحيحة: ':'Correct answer: ')+'ABCD'[x.q.a]+'</b><br>'+h(x.q['why_'+(L==='ar'?'ar':'en')]);
      w.classList.add('show');
    }});
    mt.forEach(function(m, mi){{
      m.items.forEach(function(it, ii){{
        var idx = off + mi*100 + ii;
        all += it.marks;
        var w = document.getElementById('w'+idx);
        document.getElementById('q'+idx).querySelectorAll('.opt').forEach(function(o){{
          if(+o.dataset.i===it.a) o.classList.add('right');
          else if(answers[idx]===+o.dataset.i) o.classList.add('wrong');
        }});
        if(answers[idx]===it.a) score += it.marks;
        w.innerHTML = '<b>'+(L==='ar'?'الإجابة الصحيحة: ':'Correct answer: ')+'ABCD'[it.a]+'</b><br>'+h(it['why_'+(L==='ar'?'ar':'en')]);
        w.classList.add('show');
      }});
    }});
    var pct = Math.round(score/all*100);
    document.getElementById('result').innerHTML = '<div class="cta" style="font-size:20px">'+
      (L==='ar'?'نتيجتك: ':'Your score: ')+'<b>'+score+' / '+all+'</b> ('+pct+'%) — '+
      (pct>=50 ? (L==='ar'?'نجاح':'pass') : (L==='ar'?'أقل من ٥٠':'below 50')) +'</div>';
    document.getElementById('result').scrollIntoView({{behavior:'smooth'}});
  }}
  document.getElementById('submit').addEventListener('click', submit);
  document.getElementById('restart').addEventListener('click', function(){{ location.reload(); }});
}})();
</script>'''
    open(os.path.join(ROOT, 'mock-%s.html' % ex), 'w', encoding='utf-8').write(
        page('محاكي %s — إتقان ACCA' % EXAMS[ex]['ar'], 'محاكي امتحان %s بالوقت الحقيقي: القسم أ موضوعي والقسم ب متعدد المهام، بتصحيح وشرح.' % ex.upper(),
             '%s/mock-%s.html' % (SITE, ex), body))

if __name__ == '__main__':
    for ex in SPEC: build(ex); print('mock', ex)
