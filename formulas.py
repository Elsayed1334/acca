# -*- coding: utf-8 -*-
import json, os
from build import page, esc, ROOT
from cfg import SITE

def render():
    data = json.load(open(os.path.join(ROOT,'data','formulas.json'), encoding='utf-8'))
    out = ['<div class="crumb">مرجع سريع</div>',
           '<h1>المعادلات والصيغ — BT · MA · FA</h1>',
           '<p class="sub">كل معادلة تحتاجها في مستوى المعرفة، مجمّعة في صفحة واحدة بالعربي مع الصيغة الإنجليزية كما تظهر في الامتحان.</p>']
    exname = {'bt':'BT — تقنية الأعمال','ma':'MA — المحاسبة الإدارية','fa':'FA — المحاسبة المالية'}
    out.append('<div class="chips">' + ''.join('<a class="chip" href="#%s">%s</a>' % (e, exname[e]) for e in ('bt','ma','fa')) + '</div>')
    for ex in ('bt','ma','fa'):
        out.append('<h2 class="sh" id="%s">%s</h2>' % (ex, exname[ex]))
        for g in [x for x in data['groups'] if x['exam']==ex]:
            rows = ''.join('<tr><td>%s</td><td dir="ltr" style="text-align:left;font-family:Consolas,monospace">%s</td></tr>' % (esc(a), esc(c)) for a,c in g['items'])
            out.append('<section class="sec"><h2>%s</h2><div class="tw"><table><thead><tr><th>البند</th><th>الصيغة</th></tr></thead><tbody>%s</tbody></table></div></section>' % (esc(g['title_ar']), rows))
    out.append('<div class="printfoot"><span class="ar">إتقان ACCA — شبكة إتقان</span></div>')
    open(os.path.join(ROOT,'formulas.html'),'w',encoding='utf-8').write(
        page('المعادلات والصيغ — إتقان ACCA','كل معادلات ACCA لمستوى المعرفة BT وMA وFA بالعربي والإنجليزي في صفحة واحدة.', SITE+'/formulas.html', ''.join(out)))

if __name__ == '__main__':
    render(); print('formulas ok')
