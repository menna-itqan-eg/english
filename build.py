import json, io

d = json.load(open('/workspace/english-site/data.json', encoding='utf-8'))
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
_READY = [n for n in range(1, 17) if _os.path.exists(_os.path.join(_os.path.dirname(_os.path.abspath(__file__)), 'weeks', 'w%d' % n, 'index.html'))]
READY = json.dumps(_READY)


from datetime import date as _date, timedelta as _td
_START = _date(2027,1,10)
_DAYNAMES = ['الأحد','الاثنين','الثلاثاء','الأربعاء','الخميس','الجمعة','السبت']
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
        _group = ['مجموعة ١ · لحد B1+', 'مجموعة ٢ · لحد B2',
                  'مجموعة ٣ · لحد B2+', 'مجموعة ٤ · لحد C1'][_g]
    _weeks.append({'n': _i + 1, 'start': _iso(_s), 'end': _iso(_s + _td(days=6)),
                   'days': _days, 'unit': _unit, 'phase': _phase, 'group': _group})
YEARWEEKS = json.dumps(_weeks, ensure_ascii=False, separators=(',', ':'))

HTML = r'''<!doctype html>
<html lang="ar" dir="rtl">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<meta name="theme-color" content="#FBF4E4">
<title>إنجليزي · خطة السنة</title>
<meta name="description" content="خطة إنجليزي ١٦ أسبوع: مطلوب منك كل يوم، كلمات النهاردة، الفيديوهات والمواقع.">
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
  font-family:"El Messiri","Segoe UI",Tahoma,system-ui,sans-serif;
  font-size:15.5px; line-height:1.7; letter-spacing:0;
  padding-bottom:calc(24px + env(safe-area-inset-bottom));
}
.latin{font-family:"Inter","El Messiri",system-ui,sans-serif; letter-spacing:0}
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
.h2done{font-family:"El Messiri",sans-serif;font-size:11px;color:#A8A29A;background:transparent;border:1px solid #E8E4DC;border-radius:999px;padding:3px 11px;cursor:pointer;margin-inline-start:auto}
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
/* ── direction ١ «اللي بيفضى» ── */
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
    <button type="button" class="v-close" id="vclose" aria-label="قفل">✕</button>
    <div class="v-title"></div>
    <a class="v-ext" target="_blank" rel="noopener" href="#">فتح في تاب</a>
  </div>
  <div class="v-body">
    <iframe title="المحتوى" allow="autoplay; encrypted-media; picture-in-picture; fullscreen" allowfullscreen referrerpolicy="origin"></iframe>
    <div class="v-fallback"><div class="big">↗</div><p class="v-fb-text"></p><a class="btn solid v-fb-btn" target="_blank" rel="noopener" href="#">افتحي في تاب</a></div>
  </div>
</div>
<div class="wrap">
    <div class="brandrow">
      <h1 class="brand">إنجليزي<small>خطة السنة · من A1 لـ C1</small></h1>
      <div class="today-date" id="dateline"></div>
    </div>
    <nav id="tabs" aria-label="أقسام الموقع"></nav>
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
  <footer>إنجليزي · من ١٠ يناير لـ ١ مايو ٢٠٢٧ · كل الجمعة راحة</footer>
</div>

<script>
const DATA = __DATA__;
const WEEKS = DATA.weeks, DAYS = DATA.days;
const START = new Date(2027, 0, 10);
const FRIDAY = 5;
const DOW = ['الأحد','الاثنين','الثلاثاء','الأربعاء','الخميس','الجمعة','السبت'];
const MON = ['يناير','فبراير','مارس','أبريل','مايو','يونيو','يوليو','أغسطس','سبتمبر','أكتوبر','نوفمبر','ديسمبر'];
const AR = ['٠','١','٢','٣','٤','٥','٦','٧','٨','٩'];
const ar = n => String(n).replace(/[0-9]/g, c => AR[+c]);
const STUDY = (() => {
  const out = [], d = new Date(START);
  while (out.length < 96) { if (d.getDay() !== FRIDAY) out.push(new Date(d)); d.setDate(d.getDate() + 1); }
  return out;
})();
const cap = t => t ? t.charAt(0).toUpperCase() + t.slice(1) : t;
const yg = w => 'https://youglish.com/pronounce/' + encodeURIComponent(w) + '/english/us?';

const TABS = [['today','النهاردة'],['plan','الخطة'],['year','السنة'],['video','فيديو'],['pod','بودكاست'],['site','مواقع'],['book','كتب'],['exam','امتحانات']];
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
  ? vbtn(label, { src: unitHref(n), ext: unitHref(n), title: 'الوحدة ' + ar(n), solid: solid })
  : '<span class="btn soon">الوحدة لسه بتتجهز</span>';
const unitRow = (n, inner) => unitHref(n)
  ? '<a class="linkrow" href="' + unitHref(n) + '" data-src="' + unitHref(n) + '" data-ext="' + unitHref(n) + '" data-title="الوحدة ' + ar(n) + '">' + inner + '<span class="chev">‹</span></a>'
  : '<div class="linkrow soon">' + inner + '<span class="soon-tag">لسه بتتجهز</span></div>';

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
    fb.querySelector('.v-fb-text').textContent = 'الموقع ده مش بيسمح إنه يفتح جوه صفحة تانية. دوسي تحت عشان يفتح في تاب لوحده.';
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
  if (!confirm('هيتشال كل التقدم المحفوظ على الجهاز. متأكدة؟')) return;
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
    '<span class="pl-n">' + (note || (ar(pct) + '٪')) + '</span></div>';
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
  const more = '<nav class="h2more" aria-label="أقسام الموقع"><a href="?s=plan">الخطة</a><a href="?s=year">السنة</a><a href="?s=video">فيديو</a><a href="?s=pod">بودكاست</a><a href="?s=site">مواقع</a><a href="?s=book">كتب</a><a href="?s=exam">امتحانات</a></nav>';
  const foot = (dayN, total, words) => {
    const pct = TOTAL_TASKS ? Math.round(doneTotal() / TOTAL_TASKS * 100) : 0;
    return '<div class="h2foot"><span>' + ar(pct) + '٪ من السنة</span>' +
      '<span class="h2bars">' + Array.from({length: 20}, (_, i) => '<i class="' + (i < Math.round(pct / 5) ? 'on' : '') + '"></i>').join('') + '</span>' +
      '<span>' + ar(dayN) + ' من ' + ar(total) + ' يوم</span></div>' +
      '<div class="h2reset"><button type="button" id="h2reset">امسحي التقدم</button></div>';
  };

  if (!info && midnight < START) {
    const left = Math.ceil((START - midnight) / 86400000);
    return '<div class="h2"><div class="h2date">' + DOW[START.getDay()] + ' · ' + ar(START.getDate()) + ' ' + MON[START.getMonth()] + ' ' + ar(2027) + '</div>' +
      '<div class="h2unit">الخطة لسه ما بدأتش · فاضل ' + ar(left) + ' يوم</div>' +
      '<div class="h2hero"><b>0</b><div><span>مهام النهاردة</span><em>البداية ' + ar(START.getDate()) + ' ' + MON[START.getMonth()] + '</em></div></div>' +
      '<div class="h2card"><div class="h2ct">أول حاجة هتعمليها</div><div class="h2task"><div class="h2tt">الوحدة ١ · ' + WEEKS[0].unit.ar + '</div>' +
      '<div class="h2lrow">' + linksHTML([{label:'افتحي الوحدة', href:'weeks/w1/index.html', title:'الوحدة ١'}]) + '</div></div></div>' +
      more + foot(0, 96, 0) + '</div>';
  }
  if (!info && midnight.getDay() === FRIDAY) {
    const nextIdx = STUDY.findIndex(d => d.getTime() > midnight.getTime());
    const nWeek = Math.floor(nextIdx / 6) + 1, nUnit = WEEKS[nWeek - 1].unit;
    return '<div class="h2"><div class="h2date">' + DOW[midnight.getDay()] + ' ' + ar(midnight.getDate()) + ' ' + MON[midnight.getMonth()] + '</div>' +
      '<div class="h2unit">راحة · مفيش مهام النهاردة</div>' +
      '<div class="h2hero"><b>0</b><div><span>مهام النهاردة</span><em>الجمعة راحة</em></div></div>' +
      '<div class="h2card"><div class="h2ct">بكرة السبت</div><div class="h2task"><div class="h2tt">مراجعة الأسبوع · الوحدة ' + ar(nUnit.n) + '</div>' +
      '<div class="h2tn latin">' + nUnit.en + '</div></div></div>' + more + foot(nextIdx, 96, 0) + '</div>';
  }
  if (!info) {
    return '<div class="h2"><div class="h2date">' + ar(STUDY[95].getDate()) + ' ' + MON[STUDY[95].getMonth()] + ' ' + ar(2027) + '</div>' +
      '<div class="h2unit">خلصت الـ١٦ أسبوع</div><div class="h2hero"><b>' + ar(0) + '</b><div><span>مهام فاضلة</span><em>وخلصت الخطة</em></div></div>' +
      '<div class="h2card"><div class="h2ct">اللي جاي</div><div class="h2task"><div class="h2tt">المرحلة ٢ · من B1 لـ C1</div>' +
      '<div class="h2lrow">' + linksHTML([{label:'السنة كلها', href:'?s=year', title:'السنة'}]) + '</div></div></div>' + more + foot(96, 96, 0) + '</div>';
  }

  const wk = info.wk, u = wk.unit, day = DAYS[info.wordDay - 1];
  const tasks = info.review ? [
    {id:'rev-words', t:'مراجعة كلمات الأسبوع', d:'٢٠ دقيقة', n:'كلمات ' + ar((info.week - 1) * 5 + 1) + ' لـ ' + ar(info.week * 5) + '، بصوت عالي ومعاها الجملة.', l:[]},
    {id:'rev-gram', t:'القاعدة', d:'٢٠ دقيقة', n:'', l:[{label:'الوحدة ' + ar(u.n), href:'weeks/w' + u.n + '/index.html', title:'الوحدة ' + ar(u.n)}]},
    {id:'rev-shadow', t:'الشادوينج', d:'٣٠ دقيقة', n:'', l:[{label:'Easy English', href:wk.easy, src:ytSrc(wk.easy), ext:ytWatch(wk.easy), title:'Easy English'}, {label:'ELLLO', href:wk.elllo, title:'ELLLO'}]},
    {id:'rev-speak', t:'الكلام بصوت عالي', d:'١٥ دقيقة', n:'أسئلة · ' + cap(wk.eslTopic), l:[{label:'الأسئلة', href:wk.esl, title:'أسئلة ' + cap(wk.eslTopic)}]},
    {id:'rev-rec', t:'تسجيلك', d:'١٠ دقايق', n:'اسمعي تسجيل أول أسبوع وتسجيل النهاردة ورا بعض.', l:[]}
  ] : [
    {id:'dalilk', t:'دليلك للانجليزي', d:'٣٠ دقيقة', n:'من الدقيقة اللي وقفتي عندها.', l:[{label:'الفيديو', href:wk.dalilk, src:ytSrc(wk.dalilk), ext:ytWatch(wk.dalilk), title:'دليلك للانجليزي'}]},
    {id:'shadow', t:'الشادوينج', d:'٤٥ دقيقة', n:'٥ دقايق راجعي أصعب جزء.', l:[{label:'Easy English', href:wk.easy, src:ytSrc(wk.easy), ext:ytWatch(wk.easy), title:'Easy English'}, {label:'ELLLO', href:wk.elllo, title:'ELLLO'}]},
    {id:'istory', t:'الكلمة بقصة', d:'٣٠ دقيقة', n:'٥ كلمات من القصة، وكل واحدة في YouGlish.', l:[{label:'iStoria', href:'https://istoria.app', title:'iStoria'}]},
    {id:'write', t:'السكريبت والتصحيح', d:'٣٠ دقيقة', n:'٥ جمل في الكشكول، واقريهم بصوت عالي.', l:[{label:'QuillBot', href:'https://quillbot.com/grammar-check', title:'QuillBot'}]},
    {id:'speak', t:'الأسئلة بصوت عالي', d:'١٥ دقيقة', n:'٥ أسئلة، سجلي إجاباتك.', l:[{label:'أسئلة · ' + cap(wk.eslTopic), href:wk.esl, title:'أسئلة ' + cap(wk.eslTopic)}]}
  ];
  const doneIds = getDone(midnight);
  const left = tasks.filter(t => doneIds.indexOf(t.id) < 0);
  const gone = tasks.filter(t => doneIds.indexOf(t.id) >= 0);
  const leftRows = left.map(t => '<div class="h2task" data-task="' + t.id + '">' +
      '<div class="h2tt"><span>' + t.t + '</span><em>' + t.d + '</em><button type="button" class="h2done" data-done="' + t.id + '">خلصت</button></div>' +
      (t.n ? '<div class="h2tn">' + t.n + '</div>' : '') +
      (t.l.length ? '<div class="h2lrow">' + linksHTML(t.l) + '</div>' : '') +
      '</div>').join('');
  const goneLine = gone.length ? '<div class="h2gone"><span>اتشالوا من الشاشة</span>' + gone.map(t => '<s>' + t.t + '</s>').join('') + '</div>' : '';
  const wordsBlock = info.review ? '' :
    '<div class="h2words"><div class="h2ct">كلمات النهاردة · ' + ar(day.words.length) + '</div>' +
    '<div class="h2wgrid">' + day.words.slice(0, 8).map(w => '<a href="' + ygPage(w.w) + '" data-src="' + ygEmbed(w.w) + '" data-ext="' + ygPage(w.w) + '" data-title="' + w.w + '"><b class="latin">' + w.w + '</b><span>' + w.t + '</span></a>').join('') + '</div>' +
    '<a class="h2l" href="?s=book">كل كلمات اليوم</a></div>';
  return '<div class="h2" id="h2home" data-day="' + midnight.toISOString().slice(0, 10) + '">' +
    '<div class="h2date">' + DOW[midnight.getDay()] + ' ' + ar(midnight.getDate()) + ' ' + MON[midnight.getMonth()] + ' · يوم ' + ar(info.idx) + ' من ٩٦</div>' +
    '<div class="h2unit">' + u.ar + ' · الوحدة ' + ar(u.n) + ' <span class="latin">' + u.en + '</span></div>' +
    '<div class="h2hero"><b>' + left.length + '</b><div><span>مهام فاضلة</span><em>' + (left.length ? 'وخلاص النهاردة' : 'خلصتي كل حاجة النهاردة') + '</em></div></div>' +
    '<div class="h2list">' + (leftRows || '<div class="h2empty">مفيش حاجة فاضلة. الشاشة فضيت.</div>') + '</div>' +
    goneLine + wordsBlock + more + foot(info.idx, 96, info.review ? 0 : (info.wordDay * 20)) + '</div>';
}

function planHTML() {
  const wkDone = Math.max(0, Math.min(16, Math.floor((now - START) / (7 * 86400000)) + 1));
  return '<section class="card"><h4 class="group">الخطة · ١٦ أسبوع</h4><ul class="rows">' + WEEKS.map(w =>
    '<li><span class="num">' + ar(w.w) + '</span><span class="body"><b class="latin">' + w.unit.en + '</b>' +
    '<span class="note">' + w.unit.ar + '</span>' +
    '<span class="links">' + unit(w.w, 'الوحدة') + vid('دليلك', w.dalilk, 'دليلك · أسبوع ' + ar(w.w)) + vid('Easy English', w.easy, 'Easy English · أسبوع ' + ar(w.w)) +
    site('ELLLO', w.elllo, 'ELLLO') + site(cap(w.eslTopic), w.esl, cap(w.eslTopic)) + '</span></span></li>').join('') + '</ul>' +
    pLine('الوحدات · ' + ar(wkDone) + ' من ' + ar(16), Math.round(wkDone / 16 * 100)) + '</section>';
}

const GV = __GV__;
const ytById = id => 'https://www.youtube-nocookie.com/embed/' + id + '?rel=0&playsinline=1&modestbranding=1';
function grammarVideosHTML(){
  return '<section class="card"><h4 class="group">فيديو القاعدة · وحدة لكل أسبوع</h4>' +
    '<ul class="rows">' + GV.map(([w, unit, title, level, why, id]) =>
      '<li><span class="num">' + ar(w) + '</span><span class="body"><b>' + title + '</b>' +
      '<span class="note latin" style="display:block">' + unit + '</span>' +
      '<span class="note" style="display:block">المستوى: ' + level + ' · ' + why + '</span>' +
      '<span class="links">' + (id ? '<button type="button" class="btn" data-src="' + ytById(id) + '" data-ext="https://www.youtube.com/watch?v=' + id + '" data-title="' + title + '">شوفي الفيديو</button>' : '<span class="note">مفيش فيديو من Rebecca للقاعدة دي — مستنية قرارك</span>') + '</span>' +
      '</span></li>').join('') + '</ul></section>';
}

function videoHTML() {
  const yasmin = [
    ['دليلك الكامل عشان تتعلم انجليزي', 'المصادر والخطط والطرق المجانية', 'https://www.youtube.com/watch?v=GMJlKB1aoxo'],
    ['اتكلم زي الأجانب في أقل من ٣٠ يوم', 'خطة شهر', 'https://www.youtube.com/watch?v=2KwLswwWgHk'],
    ['٢٠ دقيقة كل يوم', 'كل الطرق والمواقع المجانية', 'https://www.youtube.com/watch?v=MWzc9GBPetc'],
    ['ليه بنفهم إنجليزي ومش بنتكلم بيه؟', 'المشكلة والحل', 'https://www.youtube.com/watch?v=eY9Pz-HmMD4'],
    ['٣ حاجات تحسّن الكلام من غير ما تتكلم مع حد', 'تدريب منفرد', 'https://www.youtube.com/watch?v=sV3Jnce2BTI']
  ];
  return grammarVideosHTML() + '<section class="card"><h4 class="group">دليلك للانجليزي</h4>' +
    '<p class="sub">١٠٠ ساعة، ٣٠ دقيقة كل يوم من نفس الفيديو. كل أسبوع ليه توقيت بداية في تبويب الخطة.</p>' +
    '<div class="links">' + vid('الفيديو', 'https://www.youtube.com/watch?v=nSrjNHK6slw', 'دليلك للانجليزي', true) +
    site('القناة', 'https://www.youtube.com/@dalilk4english', 'قناة دليلك للانجليزي') + '</div></section>' +
    '<section class="card"><h4 class="group">Easy English · فيديو كل أسبوع</h4>' + WEEKS.map(w =>
      '<a class="linkrow" href="' + w.easy + '" data-src="' + ytSrc(w.easy) + '" data-ext="' + ytWatch(w.easy) + '" data-title="Easy English · أسبوع ' + ar(w.w) + '"><span class="num">' + ar(w.w) + '</span><span class="body"><b>فيديو الأسبوع ' + ar(w.w) + '</b></span><span class="chev">‹</span></a>').join('') + '</section>' +
    '<section class="card"><h4 class="group">ياسمين خالد</h4>' + yasmin.map(([t, d, u]) =>
      '<a class="linkrow" href="' + u + '" data-src="' + ytSrc(u) + '" data-ext="' + ytWatch(u) + '" data-title="' + t + '"><span class="body"><b>' + t + '</b><span class="note">' + d + '</span></span><span class="chev">‹</span></a>').join('') + '</section>';
}
function siteHTML() {
  const sites = [
    ['ELLLO', 'استماع · درس الأسبوع + كويز', 'https://www.elllo.org/english/grammar/index-level1.htm'],
    ['ESL Discussions', 'أسئلة كلام لكل موضوع', 'https://esldiscussions.com'],
    ['iStoria', 'قصة قصيرة · الكلمة في سياق', 'https://istoria.app'],
    ['QuillBot', 'تصحيح الجمل قبل ما تقوليها', 'https://quillbot.com/grammar-check'],
    ['YouGlish', 'الكلمة في مئات الفيديوهات', 'https://youglish.com'],
    ['Easy English', 'فيديو الشادوينج', 'https://www.youtube.com/@easyenglish551'],
    ['ياسمين خالد', 'الطريقة والخطط', 'https://www.youtube.com/@yassminkhalid']
  ];
  return '<section class="card"><h4 class="group">مواقع التمرين</h4>' + sites.map(([n, w, u]) => {
    const blocked = Object.keys(BLOCKED).some(d => u.indexOf(d) > -1);
    return '<a class="linkrow" href="' + u + '" data-src="' + u + '" data-ext="' + u + '" data-title="' + n + '"' + (blocked ? ' data-blocked="1"' : '') + '><span class="body"><b class="latin">' + n + '</b><span class="note">' + w + '</span></span><span class="chev">‹</span></a>';
  }).join('') + '</section>';
}
function podcastHTML() {
  const shows = [
    ['BBC 6 Minute English', 'A2 – B1', '٦ دقايق', 'حلقة قصيرة كل أسبوع، اتنين بيتكلموا عن موضوع واحد بلغة واضحة وسريعة شوية. أحسن حاجة تبدأي بيها.',
     'https://www.bbc.co.uk/learningenglish/english/features/6-minute-english'],
    ['VOA Learning English', 'A1 – B1', '٥ – ١٥ دقيقة', 'كلام بطيء وواضح جدًا، والنص مكتوب جنب الصوت. مناسبة لأول ٣ شهور.',
     'https://learningenglish.voanews.com/podcasts'],
    ['ESL Pod', 'A2 – B2', '١٥ – ٢٠ دقيقة', 'الدكتور جيف بيشرح الكلام العامي كلمة كلمة، وبعدها بيعيد المحادثة بسرعة طبيعية.',
     'https://eslpod.com/'],
    ['Culips', 'B1 – B2', '١٥ – ٢٥ دقيقة', 'محادثات طبيعية بين متحدثين أصليين، ومعاها شرح للتعبيرات. للمرحلة الوسطانية.',
     'https://www.culips.com/'],
    ['All Ears English', 'B1 – C1', '١٥ – ٢٠ دقيقة', 'اتنين أمريكان بيتكلموا بسرعة طبيعية عن الحياة اليومية. للمرحلة الأخيرة قبل C1.',
     'https://www.allearsenglish.com/']
  ];
  const rows = shows.map(([n, lv, dur, why, u]) =>
    '<a class="linkrow" href="' + u + '" data-src="' + u + '" data-ext="' + u + '" data-title="' + n + '" data-blocked="1">' +
    '<span class="body"><b class="latin">' + n + '</b><span class="note">' + lv + ' · ' + dur + '</span>' +
    '<span class="note">' + why + '</span></span><span class="chev">‹</span></a>').join('');
  const phases = [
    ['أسابيع ١ – ١٦', 'VOA + 6 Minute English', 'حلقة واحدة في اليوم، ١٠ دقايق، مرة من غير نص ومرة بالنص.'],
    ['أسابيع ١٧ – ٣٤', '6 Minute English + ESL Pod', 'حلقة 6 Minute English كل يوم، وحلقة ESL Pod مرة في الأسبوع بتركيز كامل.'],
    ['أسابيع ٣٥ – ٥٢', 'Culips + All Ears English', 'حلقة كل يوم بالسرعة الطبيعية، ومعاها تسجيل صوتي ليكي بتلخيص اللي سمعتيه.']
  ];
  return '<section class="card hero"><h3>البودكاست · اسمعي كل يوم</h3>' +
    '<p class="sub">السمع هو أسرع حاجة تفتح الودن. الهدف: ١٠ دقايق كل يوم، مش أكتر، بس كل يوم.</p>' +
    '<p class="note">الطريقة: اسمعي الحلقة مرة كاملة من غير ما توقفي · اسمعيها تاني وانتي بتقرأي النص لو موجود · بعدها قولي ٣ جمل بصوت عالي عن اللي فهمتيه.</p></section>' +
    '<section class="card"><h4 class="group">البرامج · بالترتيب من الأسهل</h4>' + rows + '</section>' +
    '<section class="card"><h4 class="group">إمتى تسمعي إيه</h4>' +
    phases.map(([w, s2, d]) => '<div class="exam"><span>' + w + '</span><span class="d latin">' + s2 + '</span></div>' +
      '<p class="note">' + d + '</p>').join('') + '</section>' +
    '<section class="card"><h4 class="group">لو مش لاقية وقت</h4>' +
    '<p class="sub">١٠ دقايق في المواصلات أو وانتي بتعملي شغل البيت بتحسب. الأهم إنها كل يوم، مش ساعة مرة في الأسبوع.</p></section>';
}
function bookHTML() {
  return '<section class="card"><h4 class="group">كتاب القواعد · ١٦ وحدة</h4>' +
    '<p class="sub">كل وحدة صفحة كاملة: قواعد وفيديو، كلمات، درس ومحادثة، مهارات، فونتكس، وامتحان في الآخر.</p>' +
    WEEKS.map(w => unitRow(w.w, '<span class="num">' + ar(w.w) + '</span><span class="body"><b class="latin">' + w.unit.en + '</b><span class="note">' + w.unit.ar + '</span></span>')).join('') + '</section>' +
    '<section class="card"><h4 class="group">كتاب الكلمات · ٨٠ يوم</h4>' +
    '<p class="sub">٢٠ كلمة كل يوم، منها ٧ لـ ٩ جديدة. كلمات النهاردة بتظهر في تبويب النهاردة.</p>' +
    '<ul class="rows">' + DAYS.map(d => '<li><span class="num">' + ar(d.d) + '</span><span class="body"><b>' + d.topic + '</b>' +
      '<span class="note">' + ar(d.words.length) + ' كلمة · أسبوع ' + ar(d.week) + '</span></span></li>').join('') + '</ul></section>';
}
function examHTML() {
  const exams = [['تاريخ مصري قديم', 'السبت ٢٦ ديسمبر'], ['آثار وحضارة فرعونية', 'الاثنين ٢٨ ديسمبر'], ['Computer Science', 'الأربعاء ٣٠ ديسمبر'],
    ['مبادئ الترميم العضوي', 'السبت ٢ يناير'], ['اللغة العربية', 'الاثنين ٤ يناير'], ['الحضارة اليونانية والرومانية', 'السبت ٩ يناير']];
  return '<section class="card"><h4 class="group">امتحاناتك</h4>' + exams.map(([n, d]) =>
    '<div class="exam"><span>' + n + '</span><span class="d">' + d + '</span></div>').join('') + '</section>' +
    '<section class="card"><h4 class="group">امتحان المستوى</h4>' +
    '<p class="sub">قبل ١٠ يناير: امتحان تحديد المستوى، ٤٠ سؤال في حوالي ٢٠ دقيقة، وسجلي النتيجة على ورقة لوحدها.</p>' +
    '<p class="sub">آخر أسبوع، من ٢٥ أبريل لـ ١ مايو: أعيدي نفس الامتحان وقارني.</p></section>' +
    '<section class="card"><h4 class="group">كل ٤ أسابيع</h4>' +
    '<p class="sub">٢٠ كلمة من الأربع أسابيع، اكتبي معنى كل واحدة وجملة من غير ما تبصي، وسجلي ٣ دقايق كلام متواصل.</p></section>';
}

document.getElementById('s-today').innerHTML = todayHTML();
document.getElementById('s-plan').innerHTML = planHTML();
document.getElementById('s-video').innerHTML = videoHTML() + '<section class="card">' + pLine('الفيديوهات · ' + ar(Math.min(16, seenCount('seen:yt:'))) + ' من ' + ar(16), Math.round(Math.min(16, seenCount('seen:yt:')) / 16 * 100)) + '</section>';

const YW = __YW__;
const DN = ['الأحد','الاثنين','الثلاثاء','الأربعاء','الخميس','السبت'];
const MON2 = ['يناير','فبراير','مارس','أبريل','مايو','يونيو','يوليو','أغسطس','سبتمبر','أكتوبر','نوفمبر','ديسمبر'];
function dLabel(iso){const d=new Date(iso+'T12:00:00');return ar(d.getDate())+' '+MON2[d.getMonth()];}
function yearHTML(){
  const rows = YW.map(w => {
    const badge = w.phase === 1 ? 'مرحلة ١' : 'مرحلة ٢';
    const sub = w.phase === 1 ? (w.unit || 'مراجعة') : (w.group + ' · B1→C1');
    const T_WORD = ['دليلك للانجليزي · ٣٠ د','شادوينج · ٤٥ د','الكلمة بقصة · ٣٠ د','سكريبت وتصحيح · ٣٠ د','أسئلة بصوت عالي · ١٥ د'];
    const T_REV  = ['مراجعة كلمات الأسبوع · ٢٠ د','القاعدة · ٢٠ د','شادوينج · ٣٠ د','كلام بصوت عالي · ١٥ د','تسجيلك · ١٠ د'];
    const T_P2   = ['قواعد','كلمات','درس ومحادثة','مهارات','كلام بصوت عالي ٥ دقايق'];
    const days = w.days.map(dd => {
      if (dd.rest) return '<li class="day rest"><div class="dhead"><span class="dn">' + dd.name + '</span><span class="dd">' + dLabel(dd.date) + '</span><span class="dt">راحة · مفيش مهام</span></div></li>';
      const tasks = w.phase === 1 ? (dd.review ? T_REV : T_WORD) : T_P2;
      const chips = tasks.map(t => '<span class="chip">' + t + '</span>').join('');
      if (w.phase === 1) {
        return '<li class="day"><a href="?d=' + dd.date + '"><div class="dhead"><span class="dn">' + dd.name + '</span><span class="dd">' + dLabel(dd.date) + '</span><span class="dt">' + (dd.review ? 'مراجعة الأسبوع' : 'مهام اليوم') + '</span><span class="chev">‹</span></div><div class="dtasks">' + chips + '</div></a></li>';
      }
      return '<li class="day"><div class="dhead"><span class="dn">' + dd.name + '</span><span class="dd">' + dLabel(dd.date) + '</span><span class="dt">' + (dd.review ? 'مراجعة الأسبوع' : 'مهام اليوم') + '</span></div><div class="dtasks">' + chips + '</div></li>';
    }).join('');
    return '<details class="wk"><summary><span class="wn">' + ar(w.n) + '</span>' +
      '<span class="wmain"><b class="latin">' + (w.phase === 1 ? (w.unit || 'Review') : (w.group || 'Review')) + '</b><span class="wsub">' + dLabel(w.start) + ' → ' + dLabel(w.end) + ' · ' + (w.phase === 1 ? 'مرحلة ١' : 'مرحلة ٢') + '</span></span>' +
      '<span class="wbadge p' + w.phase + '">' + badge + '</span></summary>' +
      '<ul class="days">' + days + '<li class="day exam"><span class="dn">امتحان</span><span class="dd">آخر الأسبوع</span><span class="dt">امتحان قصير على الأسبوع</span></li></ul></details>';
  }).join('');
  return '<section class="card hero"><h3>السنة · ٥٢ أسبوع</h3>' +
    '<p>كل أسبوع ٦ أيام شغل والجمعة راحة. افتحي أي أسبوع تشوفي أيامه ومهام كل يوم، وفي آخر كل أسبوع امتحان قصير.</p>' +
    '<div class="yr"><div class="yr-row"><span class="yr-dot on"></span><b>المرحلة ١ · من A1 لـ B1</b><span class="yr-meta">١٠ يناير → ١ مايو ٢٠٢٧ · ١٦ أسبوع · تفصيل يوم بيوم</span><span class="yr-now">انتي هنا</span></div>' +
    '<div class="yr-row"><span class="yr-dot"></span><b>المرحلة ٢ · من B1 لـ C1</b><span class="yr-meta">مايو ٢٠٢٧ → يناير ٢٠٢٨ · ٣٦ أسبوع · أسبوع بأسبوع</span></div></div></section>' +
    '<section class="card"><h4 class="group">المرحلة ٢ · أربع مجموعات</h4>' +
    [['مجموعة ١', 'B1+', '٩ أسابيع', 'قواعد الباقية، كلام بصوت عالي كل يوم، ومهمة كلام واحدة في الأسبوع.'],
     ['مجموعة ٢', 'B2', '٩ أسابيع', 'قراءة أطول وكتابة، ومحادثة أسبوعية ١٥ دقيقة مع شريك كلام.'],
     ['مجموعة ٣', 'B2+', '٩ أسابيع', 'سمع بسرعة طبيعية، مناقشات، وتصحيح نطق بالتركيز على الفونتكس الصعب.'],
     ['مجموعة ٤', 'C1', '٩ أسابيع', 'التركيز على الكلام والسمع: محادثة مرتين في الأسبوع، عرض قصير، وتسجيل صوتي أسبوعي.']]
      .map(([g, lv, wks, d]) => '<div class="exam"><span>' + g + ' <b class="latin">' + lv + '</b></span><span class="d">' + wks + '</span></div><p class="note">' + d + '</p>').join('') +
    '<p class="note">في آخر مجموعة، ومعاكم كلام كفاية، أحسن خطوة تبقى محادثة أسبوعية مع مدرّس أونلاين أو شريك كلام من برّه — دي أسرع طريقة توصلي C1 بجد.</p></section>' +
    '<section class="card"><h4 class="group">الأسابيع</h4>' + rows + '</section>';
}
document.getElementById('s-year').innerHTML = yearHTML() + '<section class="card">' + pLine('الأسابيع · ' + ar(Math.max(1, Math.min(52, Math.floor((now - START) / (7 * 86400000)) + 1))) + ' من ' + ar(52), Math.round(Math.max(1, Math.min(52, Math.floor((now - START) / (7 * 86400000)) + 1)) / 52 * 100)) + '</section>';

document.querySelectorAll('[data-go]').forEach(b=>b.addEventListener('click',()=>show(b.dataset.go)));
document.getElementById('s-site').innerHTML = siteHTML() + '<section class="card">' + pLine('السنة كلها', yearPct()) + '</section>';
document.getElementById('s-pod').innerHTML = podcastHTML() + '<section class="card">' + pLine('السنة كلها', yearPct()) + '</section>';
document.getElementById('s-book').innerHTML = bookHTML() + '<section class="card">' + pLine('السنة كلها', yearPct()) + '</section>';
document.getElementById('s-exam').innerHTML = examHTML() + '<section class="card">' + pLine('السنة كلها', yearPct()) + '</section>';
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
