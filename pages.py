# -*- coding: utf-8 -*-
"""الصفحات الثابتة: التسجيل والرسوم، الإعفاءات، المعادلات، الدعم، 404، والمحاكي."""
import json, os
from build import page, esc, ROOT
from cfg import SITE, EXAMS

def write(name, title, desc, body):
    open(os.path.join(ROOT, name), 'w', encoding='utf-8').write(page(title, desc, '%s/%s' % (SITE, name), body))

# ============ التسجيل والرسوم ============
booking = '''
<div class="crumb">مؤهل ACCA</div>
<h1>التسجيل والرسوم — دليل ACCA كامل</h1>
<p class="sub">من إنشاء حساب myACCA إلى أول امتحان: الخطوات، الرسوم الرسمية، مواعيد الجلسات، ونظام امتحانات مستوى المعرفة على الحاسب.</p>
<div class="chips"><a class="chip" href="#reg">التسجيل</a><a class="chip" href="#fees">الرسوم</a><a class="chip" href="#entry">حجز الامتحان</a><a class="chip" href="#sessions">الجلسات</a><a class="chip" href="#after">بعد الامتحانات</a><a class="chip gold" href="#links">المصادر الرسمية</a></div>

<section class="sec" id="reg"><h2>١) التسجيل كطالب</h2>
<ol>
<li><b>أنشئ حساب myACCA</b> من موقع ACCA الرسمي (accaglobal.com) ببريد إلكتروني تستخدمه فعلًا؛ كل مراسلات ACCA ونتائجك ودخولك للامتحان عليه.</li>
<li><b>قدّم طلب التسجيل كطالب</b> واختر المؤهل (ACCA Qualification). تدفع رسوم التسجيل الأولي (£89) مرة واحدة.</li>
<li><b>ارفع إثبات الهوية</b> (جواز سفر أو بطاقة هوية وطنية سارية) وأي مستندات مؤهلاتك إن كنت تطلب إعفاءات (شهادة الجامعة وكشف الدرجات).</li>
<li><b>انتظر تقييم الإعفاءات</b> إن كنت مؤهلًا لها؛ ACCA تعتمد الإعفاءات على المؤهل نفسه والجهة المانحة، لا على الخبرة العملية.</li>
<li><b>استلم رقم الطالب</b> (Student number) وبريد القبول، ثم فعّل اشتراكك السنوي (£146 لسنة ٢٠٢٧).</li>
<li><b>سجّل في الامتحان</b> من myACCA، وادفع رسوم الامتحان، واحفظ إيصالاتك.</li>
</ol>
<div class="note">الاسم في الطلب لازم يطابق الاسم في جواز السفر حرفًا بحرف. الاختلاف في الاسم هو أكثر سبب لتأجيل دخول الطالب للامتحان، لأن الاسم على إشعار الدخول (docket) يُطابق بالهوية في المركز.</div>
</section>

<section class="sec" id="fees"><h2>٢) الرسوم الرسمية (٢٠٢٦–٢٠٢٧)</h2>
<div class="tw"><table><thead><tr><th>البند</th><th>الرسم</th><th>ملاحظات</th></tr></thead><tbody>
<tr><td>التسجيل الأولي</td><td>£89</td><td>مرة واحدة عند الانضمام</td></tr>
<tr><td>إعادة التسجيل</td><td>£89</td><td>إذا حُذف اسمك لعدم سداد الرسوم، مع سداد المتأخرات</td></tr>
<tr><td>الاشتراك السنوي ٢٠٢٧</td><td>£146</td><td>مستحق في ١ يناير كل سنة لبقاء حالة الطالب</td></tr>
<tr><td>رسم إعفاء — مستوى المعرفة (BT، MA، FA)</td><td>£86</td><td>لكل امتحان يُعفى منه</td></tr>
<tr><td>رسم إعفاء — مستوى المهارات</td><td>£114</td><td>لكل امتحان يُعفى منه</td></tr>
<tr><td>امتحانات مستوى المعرفة</td><td>يحددها المركز</td><td>امتحانات على الحاسب بنظام الطلب؛ الرسوم تحددها المراكز المعتمدة أو منصة الامتحان عن بُعد</td></tr>
<tr><td>مستوى المهارات — دخول عادي (مارس ٢٠٢٧)</td><td>£160</td><td>الدخول المتأخر £409</td></tr>
<tr><td>SBL — القيادة الاستراتيجية</td><td>£282</td><td>الدخول المتأخر £467</td></tr>
<tr><td>SBR — التقارير الاستراتيجية</td><td>£208</td><td>الدخول المتأخر £467</td></tr>
<tr><td>الامتحانات الاختيارية (AFM، APM، ATX، AAA)</td><td>£208</td><td>الدخول المتأخر £467</td></tr>
<tr><td>وحدة الأخلاق والمهارات المهنية (EPSM)</td><td>£83</td><td>تُؤدى بعد مستوى المعرفة وقبل المستوى الاحترافي</td></tr>
</tbody></table></div>
<p>الرسوم بالجنيه الإسترليني، وتُدفع من myACCA. أي رسوم إضافية للمركز أو للامتحان عن بُعد تُدفع للمركز نفسه. راجع صفحة الرسوم الرسمية قبل الدفع لأن ACCA تحدّثها سنويًا.</p>
<div class="warn">لا تحجز امتحانًا قبل التأكد من حالة اشتراكك السنوي؛ الاشتراك غير المسدد يمنع دخول الامتحان مهما دفعت رسوم الامتحان.</div>
</section>

<section class="sec" id="entry"><h2>٣) حجز الامتحان — مستوى المعرفة على الحاسب</h2>
<ul>
<li>BT وMA وFA امتحانات <b>على الحاسب بنظام الطلب (on-demand CBE)</b>: لا ترتبط بجلسات مارس/يونيو/سبتمبر/ديسمبر، وتحجزها في مركز معتمد في بلدك أو عبر الامتحان عن بُعد حيث يتاح.</li>
<li>الحجز من myACCA: اختر الامتحان، ثم المركز أو الموعد عن بُعد، ثم ادفع، ثم استلم تأكيد الحجز.</li>
<li>مدة كل امتحان ساعتان، والنتيجة تظهر عادة في myACCA خلال أيام قليلة من أداء الامتحان (وليست في موعد نتائج الجلسات).</li>
<li>النجاح من ٥٠ درجة من ١٠٠. الدرجة النهائية لا تُقرَّب لصالحك: ٤٩ ليست نجاحًا.</li>
</ul>
<div class="note">نصيحة عملية: احجز BT أولًا، ثم MA وFA. الترتيب الموصى به من ACCA في مستوى المعرفة هو BT ثم MA ثم FA، لأن MA يبني على مفاهيم التكلفة التي تظهر في BT، وFA يبني على القيد المزدوج الذي يظهر في MA.</div>
</section>

<section class="sec" id="sessions"><h2>٤) جلسات الامتحانات (للمستويات التالية)</h2>
<ul>
<li>أربع جلسات في السنة: مارس، يونيو، سبتمبر، ديسمبر.</li>
<li>جلسات مارس وسبتمبر: مستوى المهارات والمستوى الاحترافي فقط (وبنسخ محدودة).</li>
<li>جلسات يونيو وديسمبر: كل نسخ هذه الامتحانات متاحة.</li>
<li>مواعيد الجلسة القادمة (مارس ٢٠٢٧): الامتحانات ١–٥ مارس ٢٠٢٧، والدخول العادي يُغلق ١ فبراير ٢٠٢٧ الساعة ٢٣:٥٩ بتوقيت جرينتش، والمتأخر يُغلق ٨ فبراير ٢٠٢٧.</li>
<li>إشعار الدخول (docket) يُحمَّل من myACCA بعد إغلاق الدخول العادي بنحو ثلاثة أسابيع، وفيه المركز ورقم المقعد.</li>
</ul>
<p>ملاحظة مهمة لمن يبدأ الآن: ACCA تنتقل إلى مؤهل جديد أول امتحاناته في ٢٠٢٧، وآخر جلسة للمهارات والمستوى الاحترافي بالشكل الحالي هي يونيو ٢٠٢٧. امتحانات مستوى المعرفة (BT، MA، FA) مستمرة بالمنهج الحالي (سبتمبر ٢٠٢٦ – يونيو ٢٠٢٧) وتُحدَّث موادها في ٢٠٢٧.</p>
</section>

<section class="sec" id="after"><h2>٥) بعد الامتحانات: EPSM والخبرة العملية</h2>
<ul>
<li><b>EPSM</b> — وحدة الأخلاق والمهارات المهنية، إلزامية (£83)، تُبدأ بعد مستوى المعرفة وقبل المستوى الاحترافي.</li>
<li><b>PER</b> — ٣٦ شهرًا خبرة عملية في أدوار محاسبية معتمدة، تُسجَّل في myACCA مع أداء ومراجعة من مشرف مؤهل.</li>
<li>عند إكمال الامتحانات + EPSM + PER تصبح عضوًا (ACCA member) وتستخدم لقب ACCA.</li>
</ul>
</section>

<section class="sec" id="links"><h2>٦) المصادر الرسمية</h2>
<ul>
<li><a href="https://www.accaglobal.com/gb/en/qualifications/accountancy-career/fees/fees-charges.html" target="_blank" rel="noopener">الرسوم والاشتراكات — ACCA</a></li>
<li><a href="https://www.accaglobal.com/gb/en/student/getting-started/important-dates.html" target="_blank" rel="noopener">المواعيد المهمة وجلسات الامتحانات — ACCA</a></li>
<li><a href="https://www.accaglobal.com/gb/en/student/exam-entry-and-administration/exam-timetables.html" target="_blank" rel="noopener">جدول الامتحانات — ACCA</a></li>
<li><a href="https://www.accaglobal.com/gb/en/study-with-acca/getting-started/apply-now.html" target="_blank" rel="noopener">التقديم كطالب ACCA</a></li>
<li><a href="https://www.accaglobal.com/gb/en/student/exam-support-resources/fundamentals-exams-study-resources/f1/session-cbe-introduction/bt-essentials.html" target="_blank" rel="noopener">BT — شكل الامتحان</a> · <a href="https://www.accaglobal.com/gb/en/student/exam-support-resources/fundamentals-exams-study-resources/f2/session-cbe-introduction/ma-essentials.html" target="_blank" rel="noopener">MA</a> · <a href="https://www.accaglobal.com/gb/en/student/exam-support-resources/fundamentals-exams-study-resources/f3/session-cbe-introduction/financial-accounting-fa-essentials-on-one-page.html" target="_blank" rel="noopener">FA</a></li>
<li><a href="https://www.accaglobal.com/gb/en/campaigns/accountancy-redefined/future-acca-qualification/timeline.html" target="_blank" rel="noopener">الخط الزمني للمؤهل الجديد — ACCA</a></li>
</ul>
<p class="fine">الرسوم والمواعيد منقولة من صفحات ACCA الرسمية في ٣٠ ديسمبر ٢٠٢٦. ACCA تغيّر الرسوم سنويًا، فراجع الصفحة الرسمية قبل الدفع.</p>
</section>
'''

# ============ الإعفاءات ============
exempt = '''
<div class="crumb">مؤهل ACCA</div>
<h1>الإعفاءات — من أين تبدأ ومن أي امتحان</h1>
<p class="sub">متى تُعفى، ومن يمنح الإعفاء، وكم يكلف، وهل الأفضل لك أن تأخذ الإعفاء أو تمتحن فعلًا.</p>
<div class="chips"><a class="chip" href="#what">ما المتاح</a><a class="chip" href="#how">كيف تطلبها</a><a class="chip" href="#cost">التكلفة</a><a class="chip" href="#decide">تأخذها أم لا</a><a class="chip gold" href="#links2">الحاسبة الرسمية</a></div>

<section class="sec" id="what"><h2>١) ما الذي يُعفى منه؟</h2>
<ul>
<li>الإعفاءات تُمنح في مستوى التأسيس (Foundations) وفي امتحانات مستوى المعرفة والمهارات التسعة (BT، MA، FA، LW، PM، TX، FR، AA، FM).</li>
<li><b>لا إعفاء</b> في المستوى الاحترافي (SBL، SBR، والاختيارية) لأي مؤهل.</li>
<li><b>لا إعفاء</b> مقابل الخبرة العملية: الخبرة تُحسب في PER وليست بديلًا عن امتحان.</li>
<li>الإعفاء يُمنح على أساس المؤهل الدراسي أو المهني نفسه (الجامعة، الجهة المانحة، سنة التخرج، والدرجات في بعض الحالات)، وليس على أساس ما تعرفه.</li>
</ul>
<div class="note">حاصل على بكالوريوس محاسبة من جامعة معتمدة عند ACCA قد يحصل على إعفاء من ٣ إلى ٩ امتحانات حسب الجامعة وسنة التخرج. الحاسبة الرسمية هي المرجع الوحيد، لأن ACCA تراجع اتفاقيات الجامعات باستمرار.</div>
</section>

<section class="sec" id="how"><h2>٢) كيف تطلب الإعفاء</h2>
<ol>
<li>افتح <a href="https://www.accaglobal.com/gb/en/help/exemptions-calculator.html" target="_blank" rel="noopener">حاسبة الإعفاءات</a> واختر بلدك وجامعتك وسنة التخرج لتعرف الإعفاءات المتاحة قبل التسجيل.</li>
<li>سجّل كطالب وارفع المستندات: شهادة التخرج وكشف الدرجات الرسمي (وأي شهادة مهنية تريد احتسابها). الترجمة معتمدة إذا كانت المستندات بغير الإنجليزية.</li>
<li>ACCA تقيّم وتُعلن الإعفاءات في myACCA. لو أضفت مؤهلًا بعد التسجيل، يمكنك طلب إعفاءات إضافية في أي وقت.</li>
<li>ادفع رسوم الإعفاء خلال <b>٣٠ يومًا</b> من منحها، وإلا قد تُلغى.</li>
<li>لو غيّرت رأيك وأردت إلغاء الإعفاء والمذاكرة والامتحان، أخطر ACCA خلال <b>١٤ يومًا</b> من منح الإعفاء، وإلا لا يُرد الرسم.</li>
</ol>
</section>

<section class="sec" id="cost"><h2>٣) التكلفة</h2>
<ul>
<li>رسم لكل امتحان يُعفى منه: <b>£86</b> في مستوى المعرفة (BT، MA، FA)، و<b>£114</b> في مستوى المهارات.</li>
<li>إعفاءات مستوى التأسيس (FA1، FA2، MA1، MA2) مجانية.</li>
<li>الإعفاء لا يعفيك من الاشتراك السنوي ولا من رسوم التسجيل.</li>
</ul>
<div class="calc"><div style="font-weight:800;margin:0 0 6px">مثال: بكالوريوس محاسبة يمنح إعفاء ٣ امتحانات معرفة و٣ مهارات</div>
<div class="cl"><span>٣ × £86 (معرفة)</span><b>£258</b></div>
<div class="cl"><span>٣ × £114 (مهارات)</span><b>£342</b></div>
<div class="cl"><span>الإجمالي</span><b>£600</b></div></div>
</section>

<section class="sec" id="decide"><h2>٤) تأخذ الإعفاء أم تمتحن؟</h2>
<p>الإعفاء يوفّر وقتًا ومالًا، لكنه يخلق فجوة معرفية تظهر لاحقًا. القاعدة العملية:</p>
<ul>
<li><b>خُذ الإعفاء</b> لو درست المادة حديثًا (خلال ٣–٤ سنوات) وبدرجة جيدة، ولن تحتاجها كأساس مباشر للامتحان التالي.</li>
<li><b>امتحن بدلًا من الإعفاء</b> لو المادة أساس لما بعدها: FA أساس FR، وMA أساس PM، وAA أساس AAA. كثير من الطلاب يُعفون من FA ثم يتعثرون في FR لأن القيد المزدوج لم يتمرنوا عليه.</li>
<li>الإعفاء لا يعطيك درجة ولا يظهر في سجلك كنجاح؛ سجلك يوضح «exempt». بعض أصحاب العمل يسألون عن الامتحانات التي أديتها فعلًا.</li>
<li>الطالب الذي يبدأ من مستوى المعرفة كاملًا يبني أساسه بنفسه، والموقع ده معمول لذلك: كل فصل في BT وMA وFA بشرح عربي وأمثلة وأسئلة.</li>
</ul>
<div class="warn">لو أخذت إعفاء من مستوى المعرفة كله، تبدأ من مستوى المهارات مباشرة، لكن EPSM تُبدأ بعد مستوى المعرفة — يعني الإعفاء لا يعفيك من EPSM.</div>
</section>

<section class="sec" id="links2"><h2>٥) المصادر الرسمية</h2>
<ul>
<li><a href="https://www.accaglobal.com/gb/en/help/exemptions-calculator.html" target="_blank" rel="noopener">حاسبة الإعفاءات — ACCA</a></li>
<li><a href="https://www.accaglobal.com/gb/en/student/getting-started/exemptions.html" target="_blank" rel="noopener">معلومات الإعفاءات وشروطها — ACCA</a></li>
<li><a href="https://www.accaglobal.com/gb/en/qualifications/accountancy-career/fees/fees-charges.html" target="_blank" rel="noopener">رسوم الإعفاءات — ACCA</a></li>
</ul>
<p class="fine">الملخص منقول من صفحات ACCA الرسمية في ٣٠ ديسمبر ٢٠٢٦. شروط الإعفاء وتفاصيله تُقرأ من الحاسبة والصفحة الرسمية قبل الطلب.</p>
</section>
'''

# ============ الدعم ============
support = '''
<div class="crumb">إتقان ACCA</div>
<h1>ادعم الموقع</h1>
<p class="sub">إتقان ACCA مجاني بالكامل، ويفضل مجانيًا: كل فصل وكل سؤال وكل ملف PDF مفتوح للجميع بدون حساب وبدون إعلانات.</p>
<section class="sec"><h2>أفضل دعم: شارك الفصل مع زميل</h2>
<p>لو الفصل ساعدك، ابعت اللينك لزميل بيذاكر ACCA، أو شاركه في جروب المحاسبين. الوصول أهم من أي حاجة تانية، والموقع بيكبر بالكلمة الحلوة.</p>
<div class="chips"><a class="chip gold" href="knowledge.html">مستوى المعرفة</a><a class="chip" href="index.html">الرئيسية</a></div>
</section>
<section class="sec"><h2>الموقع جزء من شبكة إتقان</h2>
<p>شبكة إتقان مواقع مجانية للمحاسبين بالعربي: IFRS، SOCPA، CMA، CIA، CPA، CFA · FMVA، ESAA، وQuiz للامتحانات. كلها بنفس القاعدة: شرح كامل، أمثلة، أسئلة، وبدون رسوم.</p>
<p><a href="https://sites.itqan-ifrs.com/" target="_blank" rel="noopener">كل مواقع شبكة إتقان</a></p>
</section>
<section class="sec"><h2>تنبيه</h2>
<p>الموقع تعليمي مستقل وغير تابع لـ ACCA. ACCA علامة مسجلة، والمنهج الرسمي متاح مجانًا على موقع ACCA. المحتوى هنا من تأليفنا وليس بديلًا عن مواد ACCA أو مراكز التدريب.</p>
</section>
'''

# ============ 404 ============
nf = '''
<div class="crumb">404</div>
<h1>الصفحة مش موجودة</h1>
<p class="sub">الرابط اللي فتحته مالوش صفحة على إتقان ACCA.</p>
<div class="chips"><a class="chip gold" href="index.html">الرئيسية</a><a class="chip" href="knowledge.html">مستوى المعرفة</a><a class="chip" href="formulas.html">المعادلات</a></div>
'''

write('booking.html','التسجيل والرسوم — إتقان ACCA','دليل التسجيل في ACCA: الرسوم الرسمية ٢٠٢٦–٢٠٢٧، مواعيد الجلسات، حجز امتحانات مستوى المعرفة على الحاسب، EPSM وPER.', booking)
write('exemptions.html','الإعفاءات — إتقان ACCA','كل ما يخص إعفاءات ACCA: ما يُعفى، كيف تطلبها، تكلفتها، وهل تأخذها أم تمتحن. مع حاسبة الإعفاءات الرسمية.', exempt)
write('support.html','ادعم الموقع — إتقان ACCA','إتقان ACCA مجاني بالكامل. أفضل دعم هو مشاركة الفصول مع زملائك.', support)
write('404.html','الصفحة غير موجودة — إتقان ACCA','الصفحة المطلوبة غير موجودة على إتقان ACCA.', nf)
print('static pages ok')
