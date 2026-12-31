import json, io, os, re

_data_path = '/workspace/english-site/data.json'
if os.path.exists(_data_path):
    d = json.load(open(_data_path, encoding='utf-8'))
else:
    _html = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'index.html'), encoding='utf-8').read()
    _marker = 'const DATA = '
    _start = _html.index(_marker) + len(_marker)
    d = json.loads(_html[_start:_html.index(';</script>', _start)])
from tr import fix as _fix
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
        _group = ['Group 1', 'Group 2',
                  'Group 3', 'Group 4'][_g]
    _weeks.append({'n': _i + 1, 'start': _iso(_s), 'end': _iso(_s + _td(days=6)),
                   'days': _days, 'unit': _unit, 'phase': _phase, 'group': _group})
YEARWEEKS = json.dumps(_weeks, ensure_ascii=False, separators=(',', ':'))

HTML = r'''<!doctype html>
<html lang="en" dir="ltr">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<meta name="theme-color" content="#FBF4E4">
<meta name="application-name" content="English">
<meta name="mobile-web-app-capable" content="yes">
<meta name="apple-mobile-web-app-capable" content="yes">
<meta name="apple-mobile-web-app-status-bar-style" content="default">
<meta name="apple-mobile-web-app-title" content="English">
<link rel="manifest" href="manifest.json">
<link rel="apple-touch-icon" sizes="180x180" href="icons/apple-touch-icon.png">
<link rel="icon" type="image/png" sizes="192x192" href="icons/icon-192.png">
<link rel="icon" type="image/png" sizes="512x512" href="icons/icon-512.png">
<title>English · Year plan</title>
<meta name="description" content="A 16-week English plan: what to do each day, today's words, videos and sites.">
<link rel="icon" href="data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 64 64'%3E%3Crect width='64' height='64' rx='14' fill='%23FBF4E4'/%3E%3Ctext x='32' y='44' font-family='Tahoma,Arial' font-size='34' font-weight='bold' fill='%23B58B34' text-anchor='middle'%3E%D8%A5%3C/text%3E%3C/svg%3E">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=El+Messiri:wght@400;500;600;700&family=Inter:wght@400;500;600&display=swap" rel="stylesheet">
<link rel="stylesheet" href="styles.css">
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
      <button type="button" class="ui-lang-toggle" id="ui-lang-toggle" aria-label="Switch interface language">العربية</button><div class="today-date" id="dateline"></div>
    </div>
    <nav id="tabs" aria-label="Site sections"></nav>
  </div>
</header>

<div class="wrap">
  <main id="main">
  <section class="screen" id="s-today"></section>
  <section class="screen" id="s-plan"></section>
  <section class="screen" id="s-levels"></section>
  <section class="screen" id="s-video"></section>
  <section class="screen" id="s-extras"></section>
  <section class="screen" id="s-site"></section>
  <section class="screen" id="s-book"></section>
  </main>
  <footer>English · 10 Jan to 1 May 2027 · Fridays off</footer>
</div>

<script>const DATA = __DATA__;</script>
<script src="app.js" defer></script>
</body>
</html>
'''

GV = json.dumps([[g['w'],g['unit'],g['title'],g['level'],g['why'],g['id']] for g in VPLAN['grammar']], ensure_ascii=False, separators=(',',':'))
out = HTML.replace('__DATA__', DATA).replace('__GV__', GV).replace('__YW__', YEARWEEKS).replace('__READY__', READY)
APPJS = open(_os.path.join(_os.path.dirname(_os.path.abspath(__file__)), 'app.tpl.js'), encoding='utf-8').read()
APPJS = APPJS.replace('__READY__', READY).replace('__GV__', GV).replace('__YW__', YEARWEEKS)
open(_os.path.join(_os.path.dirname(_os.path.abspath(__file__)), 'app.js'), 'w', encoding='utf-8').write(APPJS)
open(_os.path.join(_os.path.dirname(_os.path.abspath(__file__)), 'index.html'),'w',encoding='utf-8').write(out)
print('written', len(out), 'bytes')
