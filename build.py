import json, io

d = json.load(open('/workspace/english-site/data.json', encoding='utf-8'))
_MAP=json.loads(r'''{"أول قاعدة، وشرحها بالإنجليزي المبسط مع أمثلة عن حياتك": "The first rule, explained in simple English with examples from your own life", "نفس قاعدة الأسبوع، ومن سلسلة الأزمنة اللي بتبني على بعضها": "The same rule, from the tense series that builds on itself", "بعد المضارع البسيط مباشرة في نفس السلسلة": "Right after the present simple, in the same series", "أول زمن ماضي، ونفس ترتيب السلسلة": "The first past tense, in the same order as the series", "يكمّل الماضي، وبيقارن بينه وبين الماضي البسيط": "Finishes the past and compares it with the past simple", "قاعدة الكميات بنفس ترتيب الوحدة، ومعاها فيديو لو حبت تزوّد شرح": "The quantity rule in the same order as the unit, plus a video for more", "آدم لأدوات التعريف، وبطء ووضوح في الكلام مع أمثلة كتير": "Adam on articles: slow, clear speech with many examples", "الفرق بين صفة الملكية وضميرها، وهو نفس لبس الوحدة": "The difference between the possessive adjective and pronoun, the same confusion as the unit", "قواعد المودالز العامة الأول، وبعدها فيديو": "General modal rules first, then a video", "يبدأ بـ لأنه الأكثر استخدامًا، وبعده شرح كامل": "Starts with the most used one, then the full explanation", "للمقارنة والتفضيل في فيديو واحد": "Comparison and superlative in one video", "أصعب زمن في المرحلة، وبيجي بعد ما الأزمنة البسيطة ثبتت": "The hardest tense in this phase, after the simple tenses are solid", "مقارنة بين شكلين للمستقبل": "Two future forms compared", "مستوى أعلى من اللي قبله": "One level above the last", "شرح آدم لجمل الشرط، وبطء ووضوح مع أمثلة من الحياة اليومية": "Adam on conditionals: slow, clear, with everyday examples", "إيما بتشرح المبني للمجهول بأمثلة بسيطة من الأخبار": "Emma explains the passive with simple news examples", "مراجعة سريعة لكل الأزمنة اللي درستيها في السنة، وأحسن ختام للخطة": "A quick review of every tense you studied this year, and the best close to the plan"}''')
def _fix(o):
    if isinstance(o,str):
        return _MAP.get(o,'New' if o=='جديدة' else ('Review' if o=='مراجعة' else o))
    if isinstance(o,list): return [_fix(x) for x in o]
    if isinstance(o,dict): return {k:_fix(v) for k,v in o.items()}
    return o
d=_fix(d)
for _w in d['weeks']:
    _u=_w.get('unit') or {}
    if _u.get('en'): _u['ar']=_u['en']
_weeks_clean = []
for _w in d['weeks']:
    _w2 = dict(_w)
    _u = dict(_w2.get('unit', {}))
    _u.pop('href', None)
    _w2['unit'] = _u
    _weeks_clean.append(_w2)
DATA = json.dumps({'weeks': _weeks_clean, 'days': d['days']}, ensure_ascii=False, separators=(',', ':'))
import os as _os
VPLAN = json.load(open(_os.path.join(_os.path.dirname(_os.path.abspath(__file__)), 'video_plan.json'), encoding='utf-8'))
VPLAN = _fix(VPLAN)
_READY = [n for n in range(1, 17) if _os.path.exists(_os.path.join(_os.path.dirname(_os.path.abspath(__file__)), 'weeks', 'w%d' % n, 'index.html'))]
READY = json.dumps(_READY)


from datetime import date as _date, timedelta as _td
_START = _date(2027,1,10)
_DAYNAMES = ['Sun','Mon','Tue','Wed','Thu','Fri','Sat']
def _iso(d): return d.isoformat()
_weeks = []
for _i in range(52):
    _s = _START + _td(days=7*_i)
    _days = []
    for _k in range(7):
        _d = _s + _td(days=_k)
        _days.append({'name': _DAYNAMES[_k], 'date': _iso(_d), 'rest': _k == 5, 'review': _k == 6})
    _unit = ''
    if _i < 16:
        _unit = d['weeks'][_i]['unit']['en']
    if _i < 16:
        _phase = 1; _group = ''
    else:
        _phase = 2
        _j = _i - 16
        _g = _j // 9
        _group = ['Group 1 · up to B1+', 'Group 2 · up to B2',
                  'Group 3 · up to B2+', 'Group 4 · up to C1'][_g]
    _weeks.append({'n': _i + 1, 'start': _iso(_s), 'end': _iso(_s + _td(days=6)),
                   'days': _days, 'unit': _unit, 'phase': _phase, 'group': _group})
YEARWEEKS = json.dumps(_weeks, ensure_ascii=False, separators=(',', ':'))

HTML = r'''<!doctype html>
<html lang="en" dir="ltr">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<meta name="theme-color" content="#FBF4E4">
<title>English · Year plan</title>
<meta name="description" content="A 16-week English plan: what to do each day, today's words, videos and sites.">
<link rel="icon" href="data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 64 64'%3E%3Crect width='64' height='64' rx='14' fill='%23FBF4E4'/%3E%3Ctext x='32' y='44' font-family='Tahoma,Arial' font-size='34' font-weight='bold' fill='%23B58B34' text-anchor='middle'%3E%D8%A5%3C/text%3E%3C/svg%3E">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=El+Messiri:wght@400;500;600;700&family=Inter:wght@400;500;600&display=swap" rel="stylesheet">
<style>
:root{
  --cream:#FBF4E4; --paper:#FFFDF8; --line:#EBDFC2; --line-soft:#F2E9D4;
  --gold:#B58B34; --gold-deep:#8C6820; --gold-wash:#F5E9CC;
  --ink:#2E2618; --ink-2:#5C5140; --muted:#867654;
  --r:16px; --shadow:0 1px 2px rgba(70,52,12,.05), 0 6px 20px -14px rgba(70,52,12,.35);
}
*{box-sizing:border-box}
html{-webkit-text-size-adjust:100%}
body{
  margin:0; background:var(--cream); color:var(--ink);
  font-family:"Inter","Segoe UI",system-ui,sans-serif;
  font-size:15.5px; line-height:1.7; letter-spacing:0;
  padding-bottom:calc(24px + env(safe-area-inset-bottom));
}
.latin{font-family:"Inter",system-ui,sans-serif; letter-spacing:0}
a{color:inherit;text-decoration:none}
.wrap{max-width:520px;margin:0 auto;padding:0 16px}

/* header */
header{
  position:sticky;top:0;z-index:20;
  background:rgba(251,244,228,.94);backdrop-filter:saturate(1.4) blur(10px);
  border-bottom:1px solid var(--line);
  padding:14px 0 0;
}
.brandrow{display:flex;align-items:baseline;justify-content:space-between;gap:12px}
.brand{font-size:22px;font-weight:700;letter-spacing:0;margin:0}
.brand small{display:block;font-size:12.5px;font-weight:500;color:var(--muted);margin-top:1px;letter-spacing:0}
.today-date{font-size:12.5px;color:var(--muted);white-space:nowrap}
nav{display:flex;gap:5px;overflow-x:auto;padding:12px 0 11px;scrollbar-width:none;-ms-overflow-style:none}
nav::-webkit-scrollbar{display:none}
nav button{
  flex:0 0 auto;font:inherit;font-size:12.5px;font-weight:500;
  padding:9px 2px;border:0;border-bottom:2px solid transparent;border-radius:0;
  background:transparent;color:#A8A29A;cursor:pointer;
  transition:color .15s,border-color .15s;
}
nav button:hover{color:#141310}
nav button.on{background:transparent;border-color:transparent;border-bottom-color:#141310;color:#141310;font-weight:600}

/* cards */
.screen{display:none;padding-top:16px}
.screen.on{display:block}
.card{
  background:var(--paper);border:1px solid var(--line);border-radius:var(--r);
  padding:18px;margin-bottom:14px;box-shadow:var(--shadow);
}
.card.hero{border-color:#DFC98F;box-shadow:0 1px 2px rgba(70,52,12,.06), 0 10px 26px -18px rgba(120,88,20,.5)}
.rowtop{display:flex;align-items:flex-start;justify-content:space-between;gap:10px}
h2{font-size:19px;line-height:1.35;margin:0;font-weight:600;letter-spacing:0}
h3{font-size:16px;margin:0 0 2px;font-weight:600}
.pill{
  flex:0 0 auto;font-size:12px;font-weight:500;color:var(--gold-deep);
  background:var(--gold-wash);border:1px solid #E8D6A8;border-radius:999px;padding:3px 10px;white-space:nowrap;
}
.meta{font-size:13px;color:var(--muted);margin:6px 0 0}
.unit-en{font-size:16.5px;font-weight:600;margin:14px 0 0;line-height:1.45}
.unit-ar{font-size:13px;color:var(--muted);margin:3px 0 0}
.sub{font-size:13px;color:var(--ink-2);margin:6px 0 0}
.note{font-size:12.5px;color:var(--muted);line-height:1.65}

/* blocks */
ol.blocks{list-style:none;margin:16px 0 0;padding:0}
ol.blocks li{display:flex;gap:12px;padding:13px 0;border-top:1px solid var(--line-soft)}
ol.blocks li:first-child{border-top:0;padding-top:6px}
.num{
  flex:0 0 26px;height:26px;border-radius:9px;background:var(--gold-wash);
  color:var(--gold-deep);font-size:12.5px;font-weight:600;
  display:flex;align-items:center;justify-content:center;margin-top:1px;
}
.body{flex:1;min-width:0}
.bt{font-size:14.5px;font-weight:600;display:block}
.time{font-size:12px;font-weight:500;color:var(--muted);margin-inline-start:6px}
.links{display:flex;flex-wrap:wrap;gap:8px;margin-top:8px}
.btn{
  display:inline-flex;align-items:center;gap:6px;font-size:13px;font-weight:500;
  color:var(--gold-deep);background:#FFFCF3;border:1px solid #E4D2A4;border-radius:10px;
  padding:7px 12px;line-height:1.4;
}
.btn.solid{background:var(--gold);border-color:var(--gold);color:#fff;font-weight:600}
.btn:active{transform:translateY(1px)}

/* words */
.words{list-style:none;margin:12px 0 0;padding:0;border-top:1px solid var(--line-soft)}
.words li{border-bottom:1px solid var(--line-soft)}
.words a{display:block;padding:11px 0}
.words b{display:block;font-size:15.5px;font-weight:600;color:var(--ink);direction:ltr;text-align:left;line-height:1.4}
.words span{display:block;font-size:12.5px;color:var(--muted);direction:ltr;text-align:left;line-height:1.5;margin-top:1px}
.words a:active b{color:var(--gold-deep)}

/* search */
.search{display:flex;gap:9px;margin-top:12px}
.search input{
  flex:1;min-width:0;font:inherit;font-size:15px;direction:ltr;text-align:left;
  border:1px solid var(--line);border-radius:12px;background:#FFFCF3;padding:11px 13px;color:var(--ink);
}
.search input:focus{outline:none;border-color:var(--gold);box-shadow:0 0 0 3px rgba(181,139,52,.14)}
.search .btn{padding:11px 16px;border-radius:12px}

/* progress */
.prog{height:7px;background:var(--line-soft);border-radius:99px;overflow:hidden;margin-top:12px}
.prog i{display:block;height:100%;background:linear-gradient(90deg,#C9A249,#B58B34);border-radius:99px}
.progmeta{display:flex;justify-content:space-between;font-size:12px;color:var(--muted);margin-top:7px}

/* generic rows */
.rows{list-style:none;margin:8px 0 0;padding:0}
.rows li{display:flex;gap:12px;align-items:flex-start;padding:12px 0;border-top:1px solid var(--line-soft)}
.rows li:first-child{border-top:0;padding-top:2px}
.rows .num{flex:0 0 26px}
.rows .body b{font-size:14.5px;font-weight:600;display:block;line-height:1.45}
.rows .body .note{margin-top:2px}
.rows .body .links{margin-top:7px}
h4.group{font-size:13px;font-weight:600;color:var(--muted);margin:22px 0 0;letter-spacing:0}
h4.group:first-child{margin-top:0}

.linkrow{display:flex;align-items:center;gap:10px;padding:13px 0;border-top:1px solid var(--line-soft)}
.linkrow:first-child{border-top:0;padding-top:2px}
.linkrow .body{flex:1;min-width:0}
.linkrow .chev{color:#CDB87F;font-size:19px;line-height:1;flex:0 0 auto}
.linkrow:active b{color:var(--gold-deep)}

/* rest / empty states */
.rest{text-align:center;padding:18px 6px 8px}
.rest .big{font-size:34px;line-height:1;color:var(--gold);margin-bottom:10px}


.btn.soon{display:inline-block;font-size:12px;color:var(--muted);border:1px dashed var(--line);border-radius:10px;padding:7px 12px;background:transparent}
.linkrow.soon{opacity:.7}
.soon-tag{font-size:10.5px;color:var(--muted);border:1px solid var(--line);border-radius:999px;padding:2px 8px;flex:0 0 auto}
/* year */
.yearline{font-size:12.5px;color:var(--muted);background:var(--paper);border:1px solid var(--line);
  border-radius:12px;padding:9px 12px;margin:0 0 12px;line-height:1.6}
.yearline b{color:var(--gold-deep);font-weight:600}
.yl-sep{color:var(--line)}
.yr{display:grid;gap:8px;margin-top:12px}
.yr-row{display:flex;align-items:center;gap:8px;flex-wrap:wrap;background:var(--paper);
  border:1px solid var(--line);border-radius:12px;padding:10px 12px}
.yr-row b{font-size:13.5px;font-weight:600}
.yr-dot{width:9px;height:9px;border-radius:50%;background:var(--line);flex:0 0 auto}
.yr-dot.on{background:var(--gold)}
.yr-meta{font-size:12px;color:var(--muted);width:100%;padding-right:17px}
.yr-now{font-size:11px;font-weight:600;color:#fff;background:var(--gold);border-radius:999px;padding:2px 8px;margin-right:auto}


/* year weeks */
.wk{background:var(--paper);border:1px solid var(--line);border-radius:14px;margin-bottom:8px;overflow:hidden}
.wk>summary{list-style:none;cursor:pointer;display:flex;align-items:center;gap:10px;padding:12px 14px}
.wk>summary::-webkit-details-marker{display:none}
.wn{width:28px;height:28px;border-radius:9px;background:var(--gold-wash);color:var(--gold-deep);font-size:12.5px;font-weight:700;display:grid;place-items:center;flex:0 0 auto}
.wmain{flex:1;min-width:0}
.wmain b{display:block;font-size:14px;font-weight:600}
.wsub{display:block;font-size:11.5px;color:var(--muted)}
.wbadge{font-size:10.5px;font-weight:600;border-radius:999px;padding:2px 8px;flex:0 0 auto}
.wbadge.p1{background:var(--gold);color:#fff}
.wbadge.p2{background:var(--gold-wash);color:var(--gold-deep)}
.days{padding:0 12px 10px}

.day{display:block;padding:9px 6px;border-top:1px solid var(--line-soft);font-size:13px}
.dhead{display:flex;align-items:center;gap:8px}
.day a{display:block}
.dtasks{display:flex;flex-wrap:wrap;gap:4px;margin:6px 0 0;padding-right:60px}
.chip{font-size:10.5px;color:var(--ink-2);background:var(--cream);border:1px solid var(--line-soft);border-radius:999px;padding:2px 7px}

.day .dn{font-weight:600;min-width:52px;font-size:12.5px}
.day .dd{color:var(--muted);font-size:11.5px;min-width:64px}
.day .dt{flex:1;color:var(--ink-2);font-size:12.5px}
.day .chev{color:var(--muted)}
.day.rest{opacity:.62}
.day.exam .dt{color:var(--gold-deep);font-weight:600}

/* exams */
.exam{display:flex;justify-content:space-between;gap:12px;padding:11px 0;border-top:1px solid var(--line-soft);font-size:14px}
.exam:first-child{border-top:0;padding-top:2px}
.exam .d{color:var(--gold-deep);font-size:12.5px;font-weight:500;white-space:nowrap}

footer{text-align:center;font-size:11.5px;color:var(--muted);padding:22px 0 6px;line-height:1.8}
@media (min-width:700px){
  body{font-size:16px}
  .wrap{max-width:600px}
  .card{padding:22px}
}

/* in-page viewer */
#view{position:fixed;inset:0;z-index:80;background:#FBF4E4;display:none;flex-direction:column;height:100dvh}
#view.on{display:flex}
.v-bar{display:flex;align-items:center;gap:10px;padding:10px 14px;border-bottom:1px solid var(--line);background:rgba(251,244,228,.97);backdrop-filter:blur(8px)}
.v-title{flex:1;min-width:0;font-size:14.5px;font-weight:600;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.v-close,.v-ext{flex:0 0 auto;display:inline-flex;align-items:center;justify-content:center;height:34px;min-width:34px;border-radius:10px;border:1px solid var(--line);background:var(--paper);color:var(--gold-deep);font:inherit;font-size:13px;padding:0 10px;cursor:pointer}
.v-body{flex:1;min-height:0;position:relative;background:#fff}
.v-body iframe{position:absolute;inset:0;width:100%;height:100%;border:0;background:#fff}
.v-fallback{display:none;position:absolute;inset:0;padding:28px 22px;text-align:center;background:var(--paper)}
.v-fallback .big{font-size:30px;color:var(--gold);margin-bottom:10px}
.v-fallback p{font-size:14px;color:var(--ink-2);line-height:1.75;margin:0 0 16px}
.v-fallback .btn{font-size:14px;padding:11px 18px}

/* ---------- home: the screen that empties ---------- */
.h2{max-width:640px;margin:0 auto;padding:26px 18px 40px}
.h2date{font-family:Inter,system-ui,sans-serif;font-size:11px;letter-spacing:.14em;color:#BDB8AD;text-transform:uppercase}
.h2unit{font-size:13px;color:#8C877C;margin-top:8px;line-height:1.8}
.h2unit .latin{display:block;font-size:12px;color:#A8A29A;margin-top:2px}
.h2hero{display:flex;align-items:flex-end;gap:14px;margin:16px 0 4px}
.h2hero b{font-family:Inter,system-ui,sans-serif;font-size:76px;font-weight:600;line-height:.85;letter-spacing:-.04em;color:#141310}
.h2hero div{padding-bottom:7px}
.h2hero span{display:block;font-size:16px;color:#141310}
.h2hero em{display:block;font-style:normal;font-size:11.5px;color:#BDB8AD;margin-top:3px}
.h2list{margin-top:22px}
.h2task{padding:16px 0;border-bottom:1px solid #F1EFEA;position:relative}
.h2task:first-child{padding-top:6px}
.h2tt{font-size:15.5px;color:#141310;display:flex;align-items:baseline;gap:10px}
.h2tt em{font-style:normal;font-family:Inter,system-ui,sans-serif;font-size:11px;color:#BDB8AD;margin-inline-start:8px}
.h2tn{font-size:12px;color:#A8A29A;margin-top:4px;line-height:1.8}
.h2lrow{display:flex;flex-wrap:wrap;gap:6px;margin-top:9px}
.h2l{font-size:12px;color:#5C5140;text-decoration:none;border-bottom:1px solid #E2DED6;padding-bottom:1px}
.h2l:hover{border-color:#8C6820;color:#141310}
.h2done{font-family:"Inter",sans-serif;font-size:11px;color:#A8A29A;background:transparent;border:1px solid #E8E4DC;border-radius:999px;padding:3px 11px;cursor:pointer;margin-inline-start:auto}
.h2done:hover{border-color:#141310;color:#141310}
.h2gone{margin-top:14px;padding-top:12px;border-top:1px dashed #EDEAE3;font-size:12px;color:#C6C1B8;display:flex;flex-wrap:wrap;gap:10px;align-items:baseline}
.h2gone span{font-family:Inter,system-ui,sans-serif;font-size:10px;letter-spacing:.12em;text-transform:uppercase;color:#D2CDC4}
.h2gone s{color:#D2CDC4}
.h2empty{padding:18px 0;color:#BDB8AD;font-size:13.5px}
.h2card{margin-top:20px;border:1px solid #F0EDE7;border-radius:12px;padding:14px 16px}
.h2ct{font-family:Inter,system-ui,sans-serif;font-size:10px;letter-spacing:.14em;text-transform:uppercase;color:#C6C1B8;margin-bottom:10px}
.h2words{margin-top:24px}
.h2wgrid{display:grid;grid-template-columns:repeat(2,1fr);gap:2px 16px}
.h2wgrid a{display:flex;justify-content:space-between;align-items:baseline;gap:8px;padding:8px 0;border-bottom:1px solid #F4F1EB;text-decoration:none;color:#141310;font-size:13.5px}
.h2wgrid a b{font-family:Inter,system-ui,sans-serif;font-size:13px;font-weight:500;direction:ltr}
.h2wgrid a span{font-size:11px;color:#BDB8AD}
.h2more{display:flex;flex-wrap:wrap;gap:14px;margin-top:30px;padding-top:16px;border-top:1px solid #F1EFEA}
.h2more a{font-size:12px;color:#A8A29A;text-decoration:none}
.h2more a:hover{color:#141310}
.h2foot{display:flex;align-items:center;justify-content:space-between;gap:12px;margin-top:18px;font-family:Inter,system-ui,sans-serif;font-size:10.5px;color:#C6C1B8}
.h2bars{display:flex;gap:3px;align-items:flex-end}
.h2bars i{width:4px;height:14px;background:#F0EDE7;border-radius:1px;display:block}
.h2bars i.on{background:#141310}
@media (max-width:520px){.h2{padding:20px 16px 34px}.h2hero b{font-size:68px}.h2wgrid{grid-template-columns:1fr 1fr;gap:0 12px}}
/* ── direction 1: what is left ── */
:root{--line:#EDE3CC;--line-soft:#F1E9D7;--shadow:none;--r:14px}
.card{background:#FFFDF7;border:1px solid var(--line);border-radius:14px;box-shadow:none;padding:16px 16px 14px;margin-bottom:10px}
.card.hero{border-color:var(--line);box-shadow:none}
h2{font-size:17.5px;font-weight:600;line-height:1.4}
h3{font-size:15px;font-weight:600}
.pill{background:transparent;border:0;border-radius:0;padding:0;font-size:11.5px;color:var(--gold-deep);letter-spacing:.03em}
.num{background:transparent;border-radius:0;width:22px;flex-basis:22px;color:var(--gold);font-family:"Inter",system-ui,sans-serif;font-size:13px;font-weight:600}
.rows .num{flex-basis:22px}
.btn{border-radius:9px;background:#fff;border-color:var(--line);font-size:12.5px;padding:6px 11px;color:var(--gold-deep)}
.btn.solid{background:var(--ink);border-color:var(--ink);color:#fff}
h4.group{font-size:11.5px;letter-spacing:.07em;color:var(--gold-deep);border-top:1px solid var(--line);padding-top:14px;margin:24px 0 0}
h4.group:first-child{border-top:0;padding-top:0;margin-top:0}
.yearline,.yr-row,.wk{box-shadow:none;background:#FFFDF7;border-color:var(--line);border-radius:12px}
.wn{background:transparent;color:var(--gold);font-family:"Inter",system-ui,sans-serif;border-radius:0;width:22px;font-size:12px}
.wbadge.p1{background:var(--ink);color:#fff}
.wbadge.p2{background:transparent;color:var(--gold-deep);border:1px solid var(--line)}
.chip{background:transparent;border-color:var(--line-soft);color:var(--muted)}
.words a{padding:10px 0}
.search input{background:#fff;border-color:var(--line);border-radius:9px}
.prog{height:5px}
.screen{padding-top:14px}
footer{padding:20px 0 4px}
/* quiet link rows */
.rows li{padding:15px 0}
.rows .links{gap:14px;margin-top:7px}
.rows .links .btn{border:0;background:transparent;padding:0;font-size:12px;font-weight:500;color:var(--muted);
  border-radius:0;text-decoration:underline;text-decoration-color:#E3D4AF;text-underline-offset:3px;text-decoration-thickness:1px}
.rows .links .btn:hover{color:var(--gold-deep)}
.rows .num{color:#BCA97B;font-size:12px}
.rows .body b{font-size:14px}


/* year rows */
.wk{background:#FFFDF7;border-color:var(--line)}
.wk>summary{padding:13px 14px;gap:11px}
.wn{width:20px;font-size:12.5px;color:#BCA97B}
.wmain b{font-size:13.5px;font-weight:600}
.wsub{font-size:11px;color:var(--muted);margin-top:1px}
.wbadge{font-size:10px;font-weight:500;color:var(--muted);background:transparent;border:0;padding:0}
.wbadge.p1{background:transparent;color:var(--gold-deep)}
.yr-row{border-color:var(--line)}

/* linkrow (sites, books) */
.linkrow{padding:13px 0;align-items:baseline}
.linkrow .body b{display:block;font-size:14px;font-weight:600;line-height:1.45}
.linkrow .body .note{display:block;margin-top:1px;font-size:12px}
.linkrow .chev{font-size:15px;color:#CFC0A0}

.h2reset{text-align:center;margin-top:12px}
.h2reset button{font:inherit;font-size:10.5px;color:#C6C1B8;background:none;border:0;padding:2px 4px;cursor:pointer;text-decoration:underline;text-underline-offset:3px}
.h2reset button:hover{color:#8C6820}

.pline{display:flex;align-items:center;gap:10px;margin-top:16px;padding-top:14px;border-top:1px solid var(--line-soft);
  font-family:Inter,system-ui,sans-serif;font-size:10.5px;color:var(--muted)}
.pl-l{flex:0 0 auto}
.pl-bar{flex:1;height:3px;background:#F0EDE7;border-radius:2px;overflow:hidden}
.pl-bar i{display:block;height:100%;background:#141310;border-radius:2px}
.pl-n{flex:0 0 auto;color:#141310}
</style>
</head>
<body>
<header>
  <div id="view" aria-hidden="true">
  <div class="v-bar">
    <button type="button" class="v-close" id="vclose" aria-label="Close">✕</button>
    <div class="v-title"></div>
    <a class="v-ext" target="_blank" rel="noopener" href="#">Open in tab</a>
  </div>
  <div class="v-body">
    <iframe title="Content" allow="autoplay; encrypted-media; picture-in-picture; fullscreen" allowfullscreen referrerpolicy="origin"></iframe>
    <div class="v-fallback"><div class="big">↗</div><p class="v-fb-text"></p><a class="btn solid v-fb-btn" target="_blank" rel="noopener" href="#">Open in a tab</a></div>
  </div>
</div>
<div class="wrap">
    <div class="brandrow">
      <h1 class="brand">English<small>Year plan · A1 to C1</small></h1>
      <div class="today-date" id="dateline"></div>
    </div>
    <nav id="tabs" aria-label="Site sections"></nav>
  </div>
</header>

<div class="wrap">
  <section class="screen" id="s-today"></section>
  <section class="screen" id="s-plan"></section>
  <section class="screen" id="s-year"></section>
  <section class="screen" id="s-video"></section>
  <section class="screen" id="s-pod"></section>
  <section class="screen" id="s-site"></section>
  <section class="screen" id="s-book"></section>
  <section class="screen" id="s-exam"></section>
  <footer>English · 10 Jan to 1 May 2027 · Fridays off</footer>
</div>

<script>
const DATA = __DATA__;
const WEEKS = DATA.weeks, DAYS = DATA.days;
const START = new Date(2027, 0, 10);
const FRIDAY = 5;
const DOW = ['Sun','Mon','Tue','Wed','Thu','Fri','Sat'];
const MON = ['Jan','Feb','Mar','Apr','May','Jun','Jul','Aug','Sep','Oct','Nov','Dec'];
const AR = ['0','1','2','3','4','5','6','7','8','9'];
const ar = n => String(n).replace(/[0-9]/g, c => AR[+c]);
const STUDY = (() => {
  const out = [], d = new Date(START);
  while (out.length < 96) { if (d.getDay() !== FRIDAY) out.push(new Date(d)); d.setDate(d.getDate() + 1); }
  return out;
})();
const cap = t => t ? t.charAt(0).toUpperCase() + t.slice(1) : t;
const yg = w => 'https://youglish.com/pronounce/' + encodeURIComponent(w) + '/english/us?';

const TABS = [['today','Today'],['plan','Plan'],['year','Year'],['video','Video'],['pod','Podcast'],['site','Sites'],['book','Books'],['exam','Exams']];
const tabsEl = document.getElementById('tabs');
tabsEl.innerHTML = TABS.map(([id,label]) => '<button type="button" data-s="'+id+'">'+label+'</button>').join('');
function show(id){
  document.querySelectorAll('.screen').forEach(el => el.classList.toggle('on', el.id === 's-' + id));
  tabsEl.querySelectorAll('button').forEach(b => b.classList.toggle('on', b.dataset.s === id));
  window.scrollTo({top:0,behavior:'instant'});
}
tabsEl.querySelectorAll('button').forEach(b => b.addEventListener('click', () => show(b.dataset.s)));

const SIM = new URLSearchParams(location.search).get('d');
const now = SIM ? new Date(SIM + 'T12:00:00') : new Date();
document.getElementById('dateline').textContent = DOW[now.getDay()] + ' · ' + ar(now.getDate()) + ' ' + MON[now.getMonth()];

function dayInfo(dt){
  const i = STUDY.findIndex(d => d.getTime() === dt.getTime());
  if (i < 0) return null;
  const week = Math.floor(i / 6) + 1, pos = i % 6, review = pos === 5;
  return { idx:i+1, week, pos, review, wordDay:(week-1)*5 + (pos+1), wk:WEEKS[week-1] };
}

/* ---------- helpers ---------- */
const YT = u => {
  const m = String(u).match(/(?:v=|youtu\.be\/|embed\/)([A-Za-z0-9_-]{11})/);
  const t = String(u).match(/[?&]t=(\d+)/);
  return { id: m ? m[1] : '', start: t ? +t[1] : 0 };
};
const ytSrc = u => { const { id, start } = YT(u); return 'https://www.youtube-nocookie.com/embed/' + id + '?rel=0&playsinline=1&modestbranding=1' + (start ? '&start=' + start : ''); };
const ytWatch = u => 'https://www.youtube.com/watch?v=' + YT(u).id + (YT(u).start ? '&t=' + YT(u).start + 's' : '');
const ygEmbed = w => 'https://youglish.com/pronounce/' + encodeURIComponent(w) + '/english/all/emb=1&e_id=yg1&e_comp=9&e_h=-1&e_notif_h=1&e_cur_w=340';
const ygPage = w => 'https://youglish.com/pronounce/' + encodeURIComponent(w) + '/english/us?';

const BLOCKED = { 'istoria.app': 1, 'quillbot.com': 1, 'bbc.co.uk': 1, 'voanews.com': 1, 'eslpod.com': 1, 'allearsenglish.com': 1 };
function vbtn(label, o) {
  const attrs = ['data-src="' + (o.src || '') + '"', 'data-title="' + (o.title || label).replace(/"/g, '&quot;') + '"', 'data-ext="' + (o.ext || o.src || '') + '"'];
  if (o.blocked) attrs.push('data-blocked="1"');
  return '<button type="button" class="btn' + (o.solid ? ' solid' : '') + '" ' + attrs.join(' ') + '>' + label + '</button>';
}
const vid = (label, url, title, solid) => vbtn(label, { src: ytSrc(url), ext: ytWatch(url), title: title, solid });
const site = (label, url, title, solid) => {
  const blocked = Object.keys(BLOCKED).some(d => url.indexOf(d) > -1);
  return vbtn(label, { src: url, ext: url, title: title || label, solid: solid, blocked: blocked });
};
const READY = __READY__;
const unitHref = n => READY.indexOf(n) > -1 ? 'weeks/w' + n + '/index.html' : '';
const unit = (n, label, solid) => unitHref(n)
  ? vbtn(label, { src: unitHref(n), ext: unitHref(n), title: 'Unit ' + ar(n), solid: solid })
  : '<span class="btn soon">Unit coming soon</span>';
const unitRow = (n, inner) => unitHref(n)
  ? '<a class="linkrow" href="' + unitHref(n) + '" data-src="' + unitHref(n) + '" data-ext="' + unitHref(n) + '" data-title="Unit ' + ar(n) + '">' + inner + '<span class="chev">‹</span></a>'
  : '<div class="linkrow soon">' + inner + '<span class="soon-tag">coming soon</span></div>';

/* ---------- viewer ---------- */
const viewEl = document.getElementById('view');
function openView(d) {
  const frame = viewEl.querySelector('iframe');
  const fb = viewEl.querySelector('.v-fallback');
  viewEl.querySelector('.v-title').textContent = d.title || '';
  viewEl.querySelector('.v-ext').href = d.ext || d.src || '#';
  const blocked = d.blocked === '1';
  if (blocked) {
    frame.style.display = 'none';
    frame.removeAttribute('src');
    fb.style.display = 'block';
    fb.querySelector('.v-fb-text').textContent = 'This site does not open inside another page. Tap below to open it in its own tab.';
    fb.querySelector('.v-fb-btn').href = d.ext || d.src;
  } else {
    fb.style.display = 'none';
    frame.style.display = 'block';
    frame.src = d.src;
  }
  viewEl.classList.add('on');
  viewEl.setAttribute('aria-hidden', 'false');
  document.body.style.overflow = 'hidden';
}
function closeView() {
  viewEl.classList.remove('on');
  viewEl.setAttribute('aria-hidden', 'true');
  const frame = viewEl.querySelector('iframe');
  frame.removeAttribute('src');
  document.body.style.overflow = '';
}
document.addEventListener('click', e => {
  const b = e.target.closest('[data-src]');
  if (!b) return;
  e.preventDefault();
  try { if (b.dataset && b.dataset.src && b.dataset.src.indexOf('youtube') >= 0) localStorage.setItem('seen:yt:' + (b.dataset.title || b.dataset.src), '1'); } catch (err) {}
  openView(b.dataset);
});
document.getElementById('vclose').addEventListener('click', closeView);
document.addEventListener('click', function (e) {
  const b = e.target.closest ? e.target.closest('[data-done]') : null;
  if (!b) return;
  const host = document.getElementById('h2home');
  if (!host) return;
  const day = host.getAttribute('data-day');
  let arr = [];
  try { arr = JSON.parse(localStorage.getItem('done:' + day) || '[]'); } catch (err) { arr = []; }
  const id = b.getAttribute('data-done');
  if (arr.indexOf(id) < 0) arr.push(id);
  try { localStorage.setItem('done:' + day, JSON.stringify(arr)); } catch (err) {}
  document.getElementById('s-today').innerHTML = todayHTML();
});
document.addEventListener('click', function (e) {
  const r = e.target.closest ? e.target.closest('#h2reset') : null;
  if (!r) return;
  if (!confirm('This deletes all saved progress on this device. Are you sure?')) return;
  try { Object.keys(localStorage).filter(k => k.indexOf('done:') === 0).forEach(k => localStorage.removeItem(k)); } catch (err) {}
  const host = document.getElementById('s-today');
  if (host) host.innerHTML = todayHTML();
});
document.addEventListener('keydown', e => { if (e.key === 'Escape') closeView(); });
if ('serviceWorker' in navigator) navigator.serviceWorker.register('sw.js').catch(() => {});

/* ---------- today ---------- */
const TOTAL_TASKS = STUDY.length * 5;
function doneTotal(){
  let n = 0;
  try {
    for (const k in localStorage) {
      if (k.indexOf('done:') !== 0) continue;
      try { const a = JSON.parse(localStorage.getItem(k) || '[]'); if (Array.isArray(a)) n += a.length; } catch (e) {}
    }
  } catch (e) {}
  return Math.min(n, TOTAL_TASKS);
}
function yearPct(){ return TOTAL_TASKS ? Math.round(doneTotal() / TOTAL_TASKS * 100) : 0; }
function seenCount(prefix){
  let n = 0;
  try { for (const k in localStorage) if (k.indexOf(prefix) === 0) n++; } catch (e) {}
  return n;
}
function pLine(label, pct, note){
  return '<div class="pline"><span class="pl-l">' + label + '</span>' +
    '<span class="pl-bar"><i style="width:' + Math.max(0, Math.min(100, pct)) + '%"></i></span>' +
    '<span class="pl-n">' + (note || (ar(pct) + '%')) + '</span></div>';
}
function todayHTML() {
  const q = new URLSearchParams(location.search).get('d');
  let midnight = new Date(now.getFullYear(), now.getMonth(), now.getDate());
  if (q && /^\d{4}-\d{2}-\d{2}$/.test(q)) { const p = q.split('-'); midnight = new Date(+p[0], +p[1] - 1, +p[2]); }
  const info = dayInfo(midnight);
  const KEY = d => 'done:' + d.toISOString().slice(0, 10);
  const getDone = d => { try { return JSON.parse(localStorage.getItem(KEY(d)) || '[]'); } catch (e) { return []; } };
  const setDone = (d, a) => { try { localStorage.setItem(KEY(d), JSON.stringify(a)); } catch (e) {} };
  const linksHTML = ls => ls.map(l => '<a class="h2l" href="' + l.href + '" data-src="' + (l.src || l.href) + '" data-ext="' + (l.ext || l.href) + '" data-title="' + (l.title || l.label) + '">' + l.label + '</a>').join('');
  const more = '<nav class="h2more" aria-label="Site sections"><a href="?s=plan">Plan</a><a href="?s=year">Year</a><a href="?s=video">Video</a><a href="?s=pod">Podcast</a><a href="?s=site">Sites</a><a href="?s=book">Books</a><a href="?s=exam">Exams</a></nav>';
  const foot = (dayN, total, words) => {
    const pct = TOTAL_TASKS ? Math.round(doneTotal() / TOTAL_TASKS * 100) : 0;
    return '<div class="h2foot"><span>' + ar(pct) + '% of the year</span>' +
      '<span class="h2bars">' + Array.from({length: 20}, (_, i) => '<i class="' + (i < Math.round(pct / 5) ? 'on' : '') + '"></i>').join('') + '</span>' +
      '<span>Day ' + ar(dayN) + ' of ' + ar(total) + '</span></div>' +
      '<div class="h2reset"><button type="button" id="h2reset">Reset progress</button></div>';
  };

  if (!info && midnight < START) {
    const left = Math.ceil((START - midnight) / 86400000);
    return '<div class="h2"><div class="h2date">' + DOW[START.getDay()] + ' · ' + ar(START.getDate()) + ' ' + MON[START.getMonth()] + ' ' + ar(2027) + '</div>' +
      '<div class="h2unit">Plan not started · ' + ar(left) + ' days to go</div>' +
      '<div class="h2hero"><b>0</b><div><span>Tasks for today</span><em>Starts ' + ar(START.getDate()) + ' ' + MON[START.getMonth()] + '</em></div></div>' +
      '<div class="h2card"><div class="h2ct">First thing to do</div><div class="h2task"><div class="h2tt">Unit 1 · ' + WEEKS[0].unit.en + '</div>' +
      '<div class="h2lrow">' + linksHTML([{label:'Open the unit', href:'weeks/w1/index.html', title:'Unit 1'}]) + '</div></div></div>' +
      more + foot(0, 96, 0) + '</div>';
  }
  if (!info && midnight.getDay() === FRIDAY) {
    const nextIdx = STUDY.findIndex(d => d.getTime() > midnight.getTime());
    const nWeek = Math.floor(nextIdx / 6) + 1, nUnit = WEEKS[nWeek - 1].unit;
    return '<div class="h2"><div class="h2date">' + DOW[midnight.getDay()] + ' ' + ar(midnight.getDate()) + ' ' + MON[midnight.getMonth()] + '</div>' +
      '<div class="h2unit">Rest day · no tasks today</div>' +
      '<div class="h2hero"><b>0</b><div><span>Tasks for today</span><em>Friday off</em></div></div>' +
      '<div class="h2card"><div class="h2ct">Tomorrow, Saturday</div><div class="h2task"><div class="h2tt">Week review · Unit ' + ar(nUnit.n) + '</div>' +
      '<div class="h2tn latin">' + nUnit.en + '</div></div></div>' + more + foot(nextIdx, 96, 0) + '</div>';
  }
  if (!info) {
    return '<div class="h2"><div class="h2date">' + ar(STUDY[95].getDate()) + ' ' + MON[STUDY[95].getMonth()] + ' ' + ar(2027) + '</div>' +
      '<div class="h2unit">16 weeks done</div><div class="h2hero"><b>' + ar(0) + '</b><div><span>tasks left</span><em>plan complete</em></div></div>' +
      '<div class="h2card"><div class="h2ct">What is next</div><div class="h2task"><div class="h2tt">Phase 2 · B1 to C1</div>' +
      '<div class="h2lrow">' + linksHTML([{label:'Whole year', href:'?s=year', title:'Year'}]) + '</div></div></div>' + more + foot(96, 96, 0) + '</div>';
  }

  const wk = info.wk, u = wk.unit, day = DAYS[info.wordDay - 1];
  const tasks = info.review ? [
    {id:'rev-words', t:'Week word review', d:'20 min', n:'Words ' + ar((info.week - 1) * 5 + 1) + '–' + ar(info.week * 5) + ', out loud, with the sentence.', l:[]},
    {id:'rev-gram', t:'Grammar', d:'20 min', n:'', l:[{label:'Unit ' + ar(u.n), href:'weeks/w' + u.n + '/index.html', title:'Unit ' + ar(u.n)}]},
    {id:'rev-shadow', t:'Shadowing', d:'30 min', n:'', l:[{label:'Easy English', href:wk.easy, src:ytSrc(wk.easy), ext:ytWatch(wk.easy), title:'Easy English'}, {label:'ELLLO', href:wk.elllo, title:'ELLLO'}]},
    {id:'rev-speak', t:'Speaking out loud', d:'15 min', n:'Questions · ' + cap(wk.eslTopic), l:[{label:'Questions', href:wk.esl, title:'Questions · ' + cap(wk.eslTopic)}]},
    {id:'rev-rec', t:'Your recording', d:'10 min', n:'Listen to your week-1 recording, then the one from today, back to back.', l:[]}
  ] : [
    {id:'dalilk', t:'Dalilk English', d:'30 min', n:'From the minute you stopped at.', l:[{label:'Video', href:wk.dalilk, src:ytSrc(wk.dalilk), ext:ytWatch(wk.dalilk), title:'Dalilk English'}]},
    {id:'shadow', t:'Shadowing', d:'45 min', n:'5 min: review the hardest part.', l:[{label:'Easy English', href:wk.easy, src:ytSrc(wk.easy), ext:ytWatch(wk.easy), title:'Easy English'}, {label:'ELLLO', href:wk.elllo, title:'ELLLO'}]},
    {id:'istory', t:'Word in a story', d:'30 min', n:'5 words from the story, each one in YouGlish.', l:[{label:'iStoria', href:'https://istoria.app', title:'iStoria'}]},
    {id:'write', t:'Script and check', d:'30 min', n:'5 sentences in your notebook, read them out loud.', l:[{label:'QuillBot', href:'https://quillbot.com/grammar-check', title:'QuillBot'}]},
    {id:'speak', t:'Questions out loud', d:'15 min', n:'5 questions, record your answers.', l:[{label:'Questions · ' + cap(wk.eslTopic), href:wk.esl, title:'Questions · ' + cap(wk.eslTopic)}]}
  ];
  const doneIds = getDone(midnight);
  const left = tasks.filter(t => doneIds.indexOf(t.id) < 0);
  const gone = tasks.filter(t => doneIds.indexOf(t.id) >= 0);
  const leftRows = left.map(t => '<div class="h2task" data-task="' + t.id + '">' +
      '<div class="h2tt"><span>' + t.t + '</span><em>' + t.d + '</em><button type="button" class="h2done" data-done="' + t.id + '">Done</button></div>' +
      (t.n ? '<div class="h2tn">' + t.n + '</div>' : '') +
      (t.l.length ? '<div class="h2lrow">' + linksHTML(t.l) + '</div>' : '') +
      '</div>').join('');
  const goneLine = gone.length ? '<div class="h2gone"><span>cleared from the screen</span>' + gone.map(t => '<s>' + t.t + '</s>').join('') + '</div>' : '';
  const wordsBlock = info.review ? '' :
    '<div class="h2words"><div class="h2ct">Words for today · ' + ar(day.words.length) + '</div>' +
    '<div class="h2wgrid">' + day.words.slice(0, 8).map(w => '<a href="' + ygPage(w.w) + '" data-src="' + ygEmbed(w.w) + '" data-ext="' + ygPage(w.w) + '" data-title="' + w.w + '"><b class="latin">' + w.w + '</b><span>' + w.t + '</span></a>').join('') + '</div>' +
    '<a class="h2l" href="?s=book">All the words for today</a></div>';
  return '<div class="h2" id="h2home" data-day="' + midnight.toISOString().slice(0, 10) + '">' +
    '<div class="h2date">' + DOW[midnight.getDay()] + ' ' + ar(midnight.getDate()) + ' ' + MON[midnight.getMonth()] + ' · day ' + ar(info.idx) + ' of 96</div>' +
    '<div class="h2unit">Unit ' + ar(u.n) + ' <span class="latin">' + u.en + '</span></div>' +
    '<div class="h2hero"><b>' + left.length + '</b><div><span>tasks left</span><em>' + (left.length ? 'and that is today' : 'all done for today') + '</em></div></div>' +
    '<div class="h2list">' + (leftRows || '<div class="h2empty">Nothing left. The screen is empty.</div>') + '</div>' +
    goneLine + wordsBlock + more + foot(info.idx, 96, info.review ? 0 : (info.wordDay * 20)) + '</div>';
}

function planHTML() {
  const wkDone = Math.max(0, Math.min(16, Math.floor((now - START) / (7 * 86400000)) + 1));
  return '<section class="card"><h4 class="group">Plan · 16 weeks</h4><ul class="rows">' + WEEKS.map(w =>
    '<li><span class="num">' + ar(w.w) + '</span><span class="body"><b class="latin">' + w.unit.en + '</b>' +
    '<span class="note">' + w.unit.ar + '</span>' +
    '<span class="links">' + unit(w.w, 'Unit') + vid('Dalilk', w.dalilk, 'Dalilk · week ' + ar(w.w)) + vid('Easy English', w.easy, 'Easy English · week ' + ar(w.w)) +
    site('ELLLO', w.elllo, 'ELLLO') + site(cap(w.eslTopic), w.esl, cap(w.eslTopic)) + '</span></span></li>').join('') + '</ul>' +
    pLine('Units · ' + ar(wkDone) + ' of ' + ar(16), Math.round(wkDone / 16 * 100)) + '</section>';
}

const GV = __GV__;
const ytById = id => 'https://www.youtube-nocookie.com/embed/' + id + '?rel=0&playsinline=1&modestbranding=1';
function grammarVideosHTML(){
  return '<section class="card"><h4 class="group">Grammar video · one unit a week</h4>' +
    '<ul class="rows">' + GV.map(([w, unit, title, level, why, id]) =>
      '<li><span class="num">' + ar(w) + '</span><span class="body"><b>' + title + '</b>' +
      '<span class="note latin" style="display:block">' + unit + '</span>' +
      '<span class="note" style="display:block">Level: ' + level + ' · ' + why + '</span>' +
      '<span class="links">' + (id ? '<button type="button" class="btn" data-src="' + ytById(id) + '" data-ext="https://www.youtube.com/watch?v=' + id + '" data-title="' + title + '">Watch video</button>' : '<span class="note">No Rebecca video for this rule yet</span>') + '</span>' +
      '</span></li>').join('') + '</ul></section>';
}

function videoHTML() {
  const yasmin = [
    ['A full guide to learning English', 'Sources, plans and free ways', 'https://www.youtube.com/watch?v=GMJlKB1aoxo'],
    ['Speak like a native in under 30 days', 'One-month plan', 'https://www.youtube.com/watch?v=2KwLswwWgHk'],
    ['20 minutes every day', 'All free methods and sites', 'https://www.youtube.com/watch?v=MWzc9GBPetc'],
    ['Why we understand English but do not speak it', 'The problem and the fix', 'https://www.youtube.com/watch?v=eY9Pz-HmMD4'],
    ['3 ways to improve speaking on your own', 'Solo practice', 'https://www.youtube.com/watch?v=sV3Jnce2BTI']
  ];
  return grammarVideosHTML() + '<section class="card"><h4 class="group">Dalilk English</h4>' +
    '<p class="sub">100 hours, 30 minutes a day from the same video. Each week has its start time in the Plan tab.</p>' +
    '<div class="links">' + vid('Video', 'https://www.youtube.com/watch?v=nSrjNHK6slw', 'Dalilk English', true) +
    site('Channel', 'https://www.youtube.com/@dalilk4english', 'Dalilk English channel') + '</div></section>' +
    '<section class="card"><h4 class="group">Easy English · one video a week</h4>' + WEEKS.map(w =>
      '<a class="linkrow" href="' + w.easy + '" data-src="' + ytSrc(w.easy) + '" data-ext="' + ytWatch(w.easy) + '" data-title="Easy English · week ' + ar(w.w) + '"><span class="num">' + ar(w.w) + '</span><span class="body"><b>Week ' + ar(w.w) + ' video</b></span><span class="chev">‹</span></a>').join('') + '</section>' +
    '<section class="card"><h4 class="group">Yasmin Khalid</h4>' + yasmin.map(([t, d, u]) =>
      '<a class="linkrow" href="' + u + '" data-src="' + ytSrc(u) + '" data-ext="' + ytWatch(u) + '" data-title="' + t + '"><span class="body"><b>' + t + '</b><span class="note">' + d + '</span></span><span class="chev">‹</span></a>').join('') + '</section>';
}
function siteHTML() {
  const sites = [
    ['ELLLO', 'Listening · weekly lesson + quiz', 'https://www.elllo.org/english/grammar/index-level1.htm'],
    ['ESL Discussions', 'Speaking questions by topic', 'https://esldiscussions.com'],
    ['iStoria', 'Short story · word in context', 'https://istoria.app'],
    ['QuillBot', 'Check sentences before you say them', 'https://quillbot.com/grammar-check'],
    ['YouGlish', 'The word in hundreds of videos', 'https://youglish.com'],
    ['Easy English', 'Shadowing video', 'https://www.youtube.com/@easyenglish551'],
    ['Yasmin Khalid', 'Method and plans', 'https://www.youtube.com/@yassminkhalid']
  ];
  return '<section class="card"><h4 class="group">Practice sites</h4>' + sites.map(([n, w, u]) => {
    const blocked = Object.keys(BLOCKED).some(d => u.indexOf(d) > -1);
    return '<a class="linkrow" href="' + u + '" data-src="' + u + '" data-ext="' + u + '" data-title="' + n + '"' + (blocked ? ' data-blocked="1"' : '') + '><span class="body"><b class="latin">' + n + '</b><span class="note">' + w + '</span></span><span class="chev">‹</span></a>';
  }).join('') + '</section>';
}
function podcastHTML() {
  const shows = [
    ['BBC 6 Minute English', 'A2 – B1', '6 min', 'A short episode every week: two people talk about one topic in clear, fairly quick English. The best place to start.',
     'https://www.bbc.co.uk/learningenglish/english/features/6-minute-english'],
    ['VOA Learning English', 'A1 – B1', '5 – 15 min', 'Slow, very clear speech, with the text next to the audio. Good for the first 3 months.',
     'https://learningenglish.voanews.com/podcasts'],
    ['ESL Pod', 'A2 – B2', '15 – 20 min', 'Dr Jeff explains everyday English word by word, then repeats the conversation at natural speed.',
     'https://eslpod.com/'],
    ['Culips', 'B1 – B2', '15 – 25 min', 'Natural talk between native speakers, with notes on the expressions. For the middle stage.',
     'https://www.culips.com/'],
    ['All Ears English', 'B1 – C1', '15 – 20 min', 'Two Americans talk at natural speed about daily life. For the last stage before C1.',
     'https://www.allearsenglish.com/']
  ];
  const rows = shows.map(([n, lv, dur, why, u]) =>
    '<a class="linkrow" href="' + u + '" data-src="' + u + '" data-ext="' + u + '" data-title="' + n + '" data-blocked="1">' +
    '<span class="body"><b class="latin">' + n + '</b><span class="note">' + lv + ' · ' + dur + '</span>' +
    '<span class="note">' + why + '</span></span><span class="chev">‹</span></a>').join('');
  const phases = [
    ['Weeks 1 – 16', 'VOA + 6 Minute English', 'One episode a day, 10 minutes: once without the text, once with it.'],
    ['Weeks 17 – 34', '6 Minute English + ESL Pod', 'One 6 Minute English episode every day, and one ESL Pod episode a week with full focus.'],
    ['Weeks 35 – 52', 'Culips + All Ears English', 'One episode a day at natural speed, plus a short recording of you summarising what you heard.']
  ];
  return '<section class="card hero"><h3>Podcast · listen every day</h3>' +
    '<p class="sub">Listening opens your ear faster than anything. The goal: 10 minutes a day, no more, but every day.</p>' +
    '<p class="note">How: listen once all the way through without stopping · listen again while you read the text if there is one · then say 3 sentences out loud about what you understood.</p></section>' +
    '<section class="card"><h4 class="group">Shows · easiest first</h4>' + rows + '</section>' +
    '<section class="card"><h4 class="group">What to listen to when</h4>' +
    phases.map(([w, s2, d]) => '<div class="exam"><span>' + w + '</span><span class="d latin">' + s2 + '</span></div>' +
      '<p class="note">' + d + '</p>').join('') + '</section>' +
    '<section class="card"><h4 class="group">If you have no time</h4>' +
    '<p class="sub">10 minutes on the bus or while doing housework counts. What matters is every day, not one hour a week.</p></section>';
}
function bookHTML() {
  return '<section class="card"><h4 class="group">Grammar book · 16 units</h4>' +
    '<p class="sub">Each unit is a full page: grammar and video, words, lesson and conversation, skills, phonics, and a short test at the end.</p>' +
    WEEKS.map(w => unitRow(w.w, '<span class="num">' + ar(w.w) + '</span><span class="body"><b class="latin">' + w.unit.en + '</b><span class="note">' + w.unit.ar + '</span></span>')).join('') + '</section>' +
    '<section class="card"><h4 class="group">Word book · 80 days</h4>' +
    '<p class="sub">20 words a day, 7 to 9 of them new. Today\'s words show in the Today tab.</p>' +
    '<ul class="rows">' + DAYS.map(d => '<li><span class="num">' + ar(d.d) + '</span><span class="body"><b>' + d.topic + '</b>' +
      '<span class="note">' + ar(d.words.length) + ' words · week ' + ar(d.week) + '</span></span></li>').join('') + '</ul></section>';
}
function examHTML() {
  const exams = [['Ancient Egyptian History', 'Sat 26 Dec'], ['Pharaonic Art and Civilisation', 'Mon 28 Dec'], ['Computer Science', 'Wed 30 Dec'],
    ['Principles of Organic Conservation', 'Sat 2 Jan'], ['Arabic Language', 'Mon 4 Jan'], ['Greek and Roman Civilisation', 'Sat 9 Jan']];
  return '<section class="card"><h4 class="group">Your exams</h4>' + exams.map(([n, d]) =>
    '<div class="exam"><span>' + n + '</span><span class="d">' + d + '</span></div>').join('') + '</section>' +
    '<section class="card"><h4 class="group">Level test</h4>' +
    '<p class="sub">Before 10 January: a placement test, 40 questions in about 20 minutes. Write the score on its own sheet.</p>' +
    '<p class="sub">In the last week, 25 April to 1 May: take the same test again and compare.</p></section>' +
    '<section class="card"><h4 class="group">Every 4 weeks</h4>' +
    '<p class="sub">20 words from the four weeks: write the meaning and one sentence for each without looking, then record 3 minutes of talking.</p></section>';
}

document.getElementById('s-today').innerHTML = todayHTML();
document.getElementById('s-plan').innerHTML = planHTML();
document.getElementById('s-video').innerHTML = videoHTML() + '<section class="card">' + pLine('Videos · ' + ar(Math.min(16, seenCount('seen:yt:'))) + ' of ' + ar(16), Math.round(Math.min(16, seenCount('seen:yt:')) / 16 * 100)) + '</section>';

const YW = __YW__;
const DN = ['Sun','Mon','Tue','Wed','Thu','Fri','Sat'];
const MON2 = ['Jan','Feb','Mar','Apr','May','Jun','Jul','Aug','Sep','Oct','Nov','Dec'];
function dLabel(iso){const d=new Date(iso+'T12:00:00');return ar(d.getDate())+' '+MON2[d.getMonth()];}
function yearHTML(){
  const rows = YW.map(w => {
    const badge = w.phase === 1 ? 'Phase 1' : 'Phase 2';
    const sub = w.phase === 1 ? (w.unit || 'Review') : (w.group + ' · B1→C1');
    const T_WORD = ['Dalilk · 30m','Shadowing · 45m','Word in a story · 30m','Script and check · 30m','Questions out loud · 15m'];
    const T_REV  = ['Week word review · 20m','Grammar · 20m','Shadowing · 30m','Speaking out loud · 15m','Your recording · 10m'];
    const T_P2   = ['Grammar','Words','Lesson and conversation','Skills','Speaking out loud 5 min'];
    const days = w.days.map(dd => {
      if (dd.rest) return '<li class="day rest"><div class="dhead"><span class="dn">' + dd.name + '</span><span class="dd">' + dLabel(dd.date) + '</span><span class="dt">Rest · no tasks</span></div></li>';
      const tasks = w.phase === 1 ? (dd.review ? T_REV : T_WORD) : T_P2;
      const chips = tasks.map(t => '<span class="chip">' + t + '</span>').join('');
      if (w.phase === 1) {
        return '<li class="day"><a href="?d=' + dd.date + '"><div class="dhead"><span class="dn">' + dd.name + '</span><span class="dd">' + dLabel(dd.date) + '</span><span class="dt">' + (dd.review ? 'Week review' : 'Today\'s tasks') + '</span><span class="chev">‹</span></div><div class="dtasks">' + chips + '</div></a></li>';
      }
      return '<li class="day"><div class="dhead"><span class="dn">' + dd.name + '</span><span class="dd">' + dLabel(dd.date) + '</span><span class="dt">' + (dd.review ? 'Week review' : 'Today\'s tasks') + '</span></div><div class="dtasks">' + chips + '</div></li>';
    }).join('');
    return '<details class="wk"><summary><span class="wn">' + ar(w.n) + '</span>' +
      '<span class="wmain"><b class="latin">' + (w.phase === 1 ? (w.unit || 'Review') : (w.group || 'Review')) + '</b><span class="wsub">' + dLabel(w.start) + ' → ' + dLabel(w.end) + ' · ' + (w.phase === 1 ? 'Phase 1' : 'Phase 2') + '</span></span>' +
      '<span class="wbadge p' + w.phase + '">' + badge + '</span></summary>' +
      '<ul class="days">' + days + '<li class="day exam"><span class="dn">Exam</span><span class="dd">End of week</span><span class="dt">Short test on the week</span></li></ul></details>';
  }).join('');
  return '<section class="card hero"><h3>Year · 52 weeks</h3>' +
    '<p>Six working days a week, Friday off. Open any week to see its days and each day\'s tasks; every week ends with a short test.</p>' +
    '<div class="yr"><div class="yr-row"><span class="yr-dot on"></span><b>Phase 1 · A1 to B1</b><span class="yr-meta">10 Jan → 1 May 2027 · 16 weeks · day by day</span><span class="yr-now">you are here</span></div>' +
    '<div class="yr-row"><span class="yr-dot"></span><b>Phase 2 · B1 to C1</b><span class="yr-meta">May 2027 → Jan 2028 · 36 weeks · week by week</span></div></div></section>' +
    '<section class="card"><h4 class="group">Phase 2 · four groups</h4>' +
    [['Group 1', 'B1+', '9 weeks', 'The rest of the grammar, speaking out loud every day, and one speaking task a week.'],
     ['Group 2', 'B2', '9 weeks', 'Longer reading and writing, plus a 15-minute conversation with a speaking partner each week.'],
     ['Group 3', 'B2+', '9 weeks', 'Natural-speed listening, discussion, and pronunciation work on the hard phonics.'],
     ['Group 4', 'C1', '9 weeks', 'Focus on speaking and listening: two conversations a week, a short presentation, and a weekly recording.']]
      .map(([g, lv, wks, d]) => '<div class="exam"><span>' + g + ' <b class="latin">' + lv + '</b></span><span class="d">' + wks + '</span></div><p class="note">' + d + '</p>').join('') +
    '<p class="note">In the last group, once you have enough speaking, the best next step is a weekly conversation with an online teacher or a speaking partner from outside. That is the fastest way to really reach C1.</p></section>' +
    '<section class="card"><h4 class="group">Weeks</h4>' + rows + '</section>';
}
document.getElementById('s-year').innerHTML = yearHTML() + '<section class="card">' + pLine('Weeks · ' + ar(Math.max(1, Math.min(52, Math.floor((now - START) / (7 * 86400000)) + 1))) + ' of ' + ar(52), Math.round(Math.max(1, Math.min(52, Math.floor((now - START) / (7 * 86400000)) + 1)) / 52 * 100)) + '</section>';

document.querySelectorAll('[data-go]').forEach(b=>b.addEventListener('click',()=>show(b.dataset.go)));
document.getElementById('s-site').innerHTML = siteHTML() + '<section class="card">' + pLine('Whole year', yearPct()) + '</section>';
document.getElementById('s-pod').innerHTML = podcastHTML() + '<section class="card">' + pLine('Whole year', yearPct()) + '</section>';
document.getElementById('s-book').innerHTML = bookHTML() + '<section class="card">' + pLine('Whole year', yearPct()) + '</section>';
document.getElementById('s-exam').innerHTML = examHTML() + '<section class="card">' + pLine('Whole year', yearPct()) + '</section>';
show(new URLSearchParams(location.search).get('s') || 'today');

const q = document.getElementById('ygq'), go = document.getElementById('yggo');
go.addEventListener('click', () => {
  const w = (q.value || '').trim();
  if (!w) { q.focus(); return; }
  openView({ src: ygEmbed(w), ext: ygPage(w), title: w });
});
q.addEventListener('keydown', e => { if (e.key === 'Enter') go.click(); });
</script>
</body>
</html>
'''

GV = json.dumps([[g['w'],g['unit'],g['title'],g['level'],g['why'],g['id']] for g in VPLAN['grammar']], ensure_ascii=False, separators=(',',':'))
out = HTML.replace('__DATA__', DATA).replace('__GV__', GV).replace('__YW__', YEARWEEKS).replace('__READY__', READY)
open('/workspace/gh-site/index.html','w',encoding='utf-8').write(out)
print('written', len(out), 'bytes')
