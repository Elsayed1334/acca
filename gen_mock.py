# -*- coding: utf-8 -*-
"""يبني ملفات mock-<ex>.json للمرحلة الثانية: سيناريو لكل محور + أسئلة من بنك الفصل."""
import json, os
ROOT = os.path.dirname(os.path.abspath(__file__))

SC = {
 'lw-01': ("شركة «الأفق» للتجارة تلقت مطالبة من مورّد بسبب تأخر سداد، وتفكر في التسوية الودية قبل اللجوء للمحكمة.",
           "Al-Ufuq Trading received a supplier claim over late payment and is considering settlement before going to court."),
 'lw-02': ("شركة «نماء» وقعت عقد توريد مع مورد لم يحدد السعر بدقة، ثم رفض المورد التسليم بعد ارتفاع التكاليف.",
           "Namaa signed a supply contract without a precise price term; the supplier then refused delivery after costs rose."),
 'lw-03': ("زار أحد عملاء متجر «السلام» فرعًا وانزلق على أرضية مبللة، وأصيب؛ ويريد المطالبة بالتعويض.",
           "A customer slipped on a wet floor in a Salama store and was injured; he wants compensation."),
 'lw-04': ("مجموعة «البناء» تريد تأسيس شركة جديدة بمساهمين اثنين، وتناقش رأس المال والتمويل والمسؤولية.",
           "Al-Bina group plans a new company with two shareholders and is discussing capital, funding and liability."),
 'lw-05': ("مدير في شركة «الوفاء» باع أصلًا للشركة التي يملكها دون إفصاح، وتناقش الجمعية العامة المسؤولية والحوكمة.",
           "A Wafa director sold an asset to a company he owns without disclosure; the general meeting is discussing duties and governance."),
 'pm-01': ("مصنع «الصناعة الدقيقة» يجمع بيانات تشغيل من خطوط الإنتاج لقياس الجودة والإنتاجية، والإدارة تريد تقارير أسبوعية.",
           "Precision Manufacturing collects machine data from its lines to measure quality and productivity, and wants weekly reports."),
 'pm-02': ("شركة «الغذاء الطازج» تنتج أصنافًا متعددة وتشكو من أن التخصيص التقليدي يخفي التكلفة الحقيقية لكل صنف.",
           "Fresh Food produces several lines and finds traditional overhead allocation hides the true cost of each product."),
 'pm-03': ("شركة «الرخام» لديها طلب يفوق الطاقة الإنتاجية، وتناقش أي منتج تُعطي الأولوية له وكيف تسعّر العقد الخاص.",
           "Al-Rakham has demand beyond capacity and is deciding which product to prioritise and how to price a special contract."),
 'pm-04': ("مصنع «الأسلاك» يخطط للسنة القادمة، ويحتاج موازنة مرنة ومنحنى تعلم لفريق جديد على خط التجميع.",
           "Wire Factory is planning next year and needs a flexible budget and a learning curve for a new assembly team."),
 'pm-05': ("مجموعة «التوزيع» لديها ثلاثة أقسام تتبادل منتجات داخليًا، وتناقش تقييم أداء كل قسم وسعر التحويل.",
           "A distribution group has three divisions trading internally and is reviewing divisional performance and transfer pricing."),
 'tx-01': ("مقيم يعمل لحسابه ويحصل على دخل من نشاط تجاري ومن استثمار، ويستعد لإقراره الضريبي.",
           "A resident earns income from a trade and an investment and is preparing his tax return."),
 'tx-02': ("شركة «التقنية» وظفت مهندسًا براتب وبدلات وسيارة، وتريد معرفة التكلفة الحقيقية والبدلات الخاضعة.",
           "A technology firm hired an engineer with salary, allowances and a car, and wants the true cost and taxable allowances."),
 'tx-03': ("مستثمر يبيع أصلًا تجاريًا اشتراه قبل سنوات ويريد معرفة المكسب والضريبة وفرص التأجيل.",
           "An investor sells a business asset bought years ago and wants the gain, the tax and deferral options."),
 'tx-04': ("شركة «المقاولات» أنهت سنتها المالية بربح محاسبي، وتحتاج تسوية ضريبية قبل تقديم الإقرار.",
           "A contracting company closed its year with an accounting profit and needs a tax reconciliation before filing."),
 'tx-05': ("شركة «التجزئة» مسجلة في ضريبة القيمة المضافة وتبيع سلعًا خاضعة ومعفاة، وتريد مراجعة إقرارها ربع السنوي.",
           "A retailer registered for VAT sells standard-rated and exempt goods and wants its quarterly return reviewed."),
 'fr-01': ("مجلس إدارة شركة «النور» يناقش سياسة الإفصاح وجودة المعلومة قبل إصدار القوائم السنوية.",
           "Al-Noor's board is discussing disclosure and information quality before issuing the annual statements."),
 'fr-02': ("شركة «الحلول» تبيع نظامًا مع تركيب وصيانة بعقد واحد، وتناقش كيف توزع الإيراد على السنوات.",
           "A solutions company sells a system with installation and maintenance in one contract and is deciding how to allocate revenue."),
 'fr-03': ("شركة «الشحن» استأجرت مستودعًا طويل الأجل، وأعادت تقييم أصولها، وتحتاج معالجة الإيجار والانخفاض.",
           "A logistics firm leased a warehouse long term, revalued its assets, and needs the lease and impairment treatment."),
 'fr-04': ("مجموعة «الاستثمار» اشترت ٨٠٪ من شركة تابعة و٣٠٪ من شركة أخرى، وتعدّ القوائم المجمعة.",
           "An investment group bought 80% of a subsidiary and 30% of another company and is preparing consolidated statements."),
 'fr-05': ("محلل يقرأ قوائم شركة «التجزئة» ويقارن نسبها بالسنة الماضية وبمنافس قبل قرار استثماري.",
           "An analyst reads a retailer's statements and compares ratios with last year and a competitor before investing."),
 'aa-01': ("شركة «العقار» طلبت مراجعة قوائمها لأول مرة، ومجلسها يسأل عن نطاق المراجعة ومسؤولياته.",
           "A real estate company engaged an auditor for the first time and its board asks about scope and responsibilities."),
 'aa-02': ("مدقق يخطط لمراجعة شركة تصنيع، ويحدد المخاطر والأهمية النسبية قبل بدء العمل الميداني.",
           "An auditor plans a manufacturing audit and is setting risks and materiality before fieldwork."),
 'aa-03': ("مدقق يختبر دورة المشتريات والمخزون في شركة تجارية ويصمم إجراءات التحقق.",
           "An auditor tests the purchases and inventory cycle of a trading company and designs verification procedures."),
 'aa-04': ("شركة «الخدمات» تعاني خسائر متكررة وسيولة ضعيفة، والمدقق يقيم الاستمرارية والرأي المناسب.",
           "A services company has recurring losses and weak liquidity; the auditor is assessing going concern and the opinion."),
 'aa-05': ("مكتب مراجعة يقدم خدمات استشارية لعميل يراجعه أيضًا، ويناقش الاستقلال والضمانات.",
           "An audit firm also provides consultancy to an audit client and is reviewing independence and safeguards."),
 'fm-01': ("شركة عائلية تفكر في طرح أسهمها وتناقش هدف الإدارة المالية وأثر القرار على الأطراف.",
           "A family business considers listing its shares and discusses the financial objective and stakeholder effects."),
 'fm-02': ("شركة توزيع تعاني ضغطًا نقديًا بسبب أيام ذمم ومخزون مرتفعة، وتدرس تقصير الدورة.",
           "A distributor faces cash pressure from high receivable and inventory days and is reviewing the cash cycle."),
 'fm-03': ("شركة «الطاقة» تقيّم مشروع توسعة باستثمار كبير وتدفقات خمس سنوات، وتقارن الطرق.",
           "An energy firm appraises an expansion with a large investment and five-year flows and is comparing methods."),
 'fm-04': ("شركة تخطط لتمويل توسعة بمزيج من دين وحقوق ملكية، وتحسب تكلفة رأس المال.",
           "A company plans to fund expansion with debt and equity and is computing its cost of capital."),
 'fm-05': ("شركة تستورد مواد بعملة أجنبية ولديها قرض بفائدة متغيرة، وتناقش التحوط.",
           "A company imports in a foreign currency and has a floating-rate loan, and is discussing hedging."),
}

SPEC = {'lw': dict(n=5, items=6, marks=1),
        'pm': dict(n=3, items=5, marks=2),
        'tx': dict(n=3, items=5, marks=2),
        'fr': dict(n=3, items=5, marks=2),
        'aa': dict(n=3, items=5, marks=2),
        'fm': dict(n=3, items=5, marks=2)}

def main():
    for ex, sp in SPEC.items():
        slugs = sorted([f[:-5] for f in os.listdir(os.path.join(ROOT,'data'))
                        if f.startswith(ex+'-') and f.endswith('.json') and 'mock' not in f])
        out = []
        for i in range(sp['n']):
            slug = slugs[i % len(slugs)]
            ch = json.load(open(os.path.join(ROOT,'data',slug+'.json'), encoding='utf-8'))
            items = []
            for q in ch['mcq'][:sp['items']]:
                it = dict(q); it['marks'] = sp['marks']; items.append(it)
            sa, se = SC[slug]
            out.append({'scenario_ar': sa, 'scenario_en': se, 'items': items})
        json.dump({'mtq': out}, open(os.path.join(ROOT,'data','mock-%s.json'%ex),'w',encoding='utf-8'),
                  ensure_ascii=False, indent=1)
        print('mock data', ex, len(out), 'mtq', sum(len(m['items']) for m in out), 'items')

if __name__ == '__main__':
    main()
