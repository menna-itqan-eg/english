# -*- coding: utf-8 -*-
"""Small Arabic -> simple English map for build-time strings."""
MAP = {
'أول قاعدة، وشرحها بالإنجليزي المبسط مع أمثلة عن حياتك':'The first rule, in simple English with examples from your own life',
'نفس قاعدة الأسبوع، ومن سلسلة الأزمنة اللي بتبني على بعضها':'The same rule, from the tense series that builds on itself',
'بعد المضارع البسيط مباشرة في نفس السلسلة':'Right after the present simple, in the same series',
'أول زمن ماضي، ونفس ترتيب السلسلة':'The first past tense, in the same order as the series',
'يكمّل الماضي، وبيقارن بينه وبين الماضي البسيط':'Finishes the past and compares it with the past simple',
'قاعدة الكميات بنفس ترتيب الوحدة، ومعاها فيديو لو حبت تزوّد شرح':'The quantity rule in the same order as the unit, plus a video for more',
'قاعدة الكميات بنفس ترتيب الوحدة، ومعاها فيديو FEW/LITTLE لو حبت تزوّد':'The quantity rule in the same order as the unit, plus a FEW / LITTLE video for more',
'آدم لأدوات التعريف، وبطء ووضوح في الكلام مع أمثلة كتير':'Adam on articles: slow, clear speech with many examples',
'شرح آدم لأدوات التعريف، وبطء ووضوح في الكلام مع أمثلة كتير':'Adam on articles: slow, clear speech with many examples',
'الفرق بين صفة الملكية وضميرها، وهو نفس لبس الوحدة':'The difference between the possessive adjective and pronoun, the same confusion as the unit',
'قواعد المودالز العامة الأول، وبعدها فيديو':'General modal rules first, then a video',
'قواعد المودالز العامة الأول، وبعدها فيديو CAN/COULD':'General modal rules first, then a CAN / COULD video',
'يبدأ بـ لأنه الأكثر استخدامًا، وبعده شرح كامل':'Starts with the most used one, then the full explanation',
'يبدأ بـ SHOULD لأنه الأكثر استخدامًا، وبعده must/have to':'Starts with SHOULD because it is used most, then must / have to',
'للمقارنة والتفضيل في فيديو واحد':'Comparison and superlative in one video',
'شرح كامل للمقارنة والتفضيل في فيديو واحد':'The full explanation of comparison and superlative in one video',
'أصعب زمن في المرحلة، وبيجي بعد ما الأزمنة البسيطة ثبتت':'The hardest tense in this phase, after the simple tenses are solid',
'مقارنة بين شكلين للمستقبل':'Two future forms compared',
'مقارنة بين شكلين للمستقبل، مستوى أعلى من اللي قبله':'Two future forms compared, one level above the last',
'مستوى أعلى من اللي قبله':'One level above the last',
'شرح آدم لجمل الشرط، وبطء ووضوح مع أمثلة من الحياة اليومية':'Adam on conditionals: slow, clear, with everyday examples',
'إيما بتشرح المبني للمجهول بأمثلة بسيطة من الأخبار':'Emma explains the passive with simple news examples',
'مراجعة سريعة لكل الأزمنة اللي درستيها في السنة، وأحسن ختام للخطة':'A quick review of every tense you studied this year, and the best close to the plan',
}
def fix(o):
    if isinstance(o, str):
        if o in MAP: return MAP[o]
        if o.endswith('.') and o[:-1] in MAP: return MAP[o[:-1]] + '.'
        return {'جديدة':'New','مراجعة':'Review'}.get(o, o)
    if isinstance(o, list): return [fix(x) for x in o]
    if isinstance(o, dict): return {k: fix(v) for k, v in o.items()}
    return o
