# -*- coding: utf-8 -*-
"""Builds weekly unit pages in the same four-part shape: Words / Explanation / Exercise / Unit test.
Content lives in UNITS below; run `python3 build_units.py 2 3 4` to build a batch.
"""
import json, os, sys, html, re

ROOT = os.path.dirname(os.path.abspath(__file__))
_data_path = '/workspace/english-site/data.json'
if os.path.exists(_data_path):
    DATA = json.load(open(_data_path, encoding='utf-8'))
else:
    _html = open(os.path.join(ROOT, 'index.html'), encoding='utf-8').read()
    _marker = 'const DATA = '
    _start = _html.index(_marker) + len(_marker)
    DATA = json.loads(_html[_start:_html.index(';</script>', _start)])
DAYS = DATA['days']
VPLAN = json.load(open(os.path.join(ROOT, 'video_plan.json'), encoding='utf-8'))
from tr import fix as _fix
try:
    VPLAN = _fix(VPLAN)
except Exception:
    pass
AR = '0123456789'
def ar(n): return ''.join(AR[int(c)] for c in str(n))
from urllib.parse import quote

def yg_embed(w): return 'https://youglish.com/pronounce/%s/english/all/emb=1&e_id=yg1&e_comp=9&e_h=-1&e_notif_h=1&e_cur_w=340' % quote(w)
def yg_page(w): return 'https://youglish.com/pronounce/%s/english/us?' % quote(w)
def esc(s): return html.escape(s, quote=True)

def ybtn(w, label='Say it'):
    return ('<button type="button" class="mini speak-word" data-word="%s" title="Hear %s" aria-label="Hear %s">%s</button>'
            % (esc(w), esc(w), esc(w), label))

CSS = open(os.path.join(ROOT, 'unit_css.txt'), encoding='utf-8').read()

JS = ''  # shared behaviour lives in ../../unit-app.js

PAGE = '''<!doctype html>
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
<link rel="manifest" href="../../manifest.json">
<link rel="apple-touch-icon" sizes="180x180" href="../../icons/apple-touch-icon.png">
<link rel="icon" type="image/png" sizes="192x192" href="../../icons/icon-192.png">
<link rel="icon" type="image/png" sizes="512x512" href="../../icons/icon-512.png">
<title>__TITLE__ · English</title>
<link rel="icon" href="data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 64 64'%3E%3Crect width='64' height='64' rx='14' fill='%23FBF4E4'/%3E%3Ctext x='32' y='44' font-family='Tahoma,Arial' font-size='34' font-weight='bold' fill='%23B58B34' text-anchor='middle'%3E%D8%A5%3C/text%3E%3C/svg%3E">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=El+Messiri:wght@400;500;600;700&family=Inter:wght@400;500;600&display=swap" rel="stylesheet">
<link rel="stylesheet" href="../../unit.css">
</head>
<body>
<div id="view" aria-hidden="true">
  <div class="v-bar">
    <button type="button" class="v-close" id="vclose" aria-label="Close">✕</button>
    <div class="v-title"></div>
    <a class="v-ext" target="_blank" rel="noopener" href="#">Open in tab</a>
  </div>
  <div class="v-body">
    <iframe title="Content" allow="autoplay; encrypted-media; picture-in-picture; fullscreen" allowfullscreen referrerpolicy="origin"></iframe>
    <div class="v-fallback"><div class="big">↗</div><p class="v-fb-text">This site does not open inside another page. Tap below to open it in its own tab.</p><a class="btn solid v-fb-btn" target="_blank" rel="noopener" href="#">Open in a tab</a></div>
  </div>
</div>

<header>
  <div class="wrap">
    <div class="top">
      <a class="back" href="/english/">‹ Home</a>
      <h1 class="brand">__UNIT__<small class="latin">__EN__ · <span class="unit-level">__LEVEL__</span></small></h1>
      <button type="button" class="ui-lang-toggle" id="ui-lang-toggle" aria-label="Switch interface language">العربية</button>
    </div>
    <nav>
      <button type="button" data-s="words" class="on">Words</button>
      <button type="button" data-s="explanation">Explanation</button>
      <button type="button" data-s="exercise">Exercise</button>
      <button type="button" data-s="exam">Unit test</button>
    </nav>
  </div>
</header>

<main class="wrap">
<section class="screen on" id="s-words">
  <div class="card hero">
    <h3>Words this week · 100 words</h3>
    <p>20 words a day for five days. Every word comes with a ready sentence, and new words are marked.</p>
  </div>
__WORDS__
</section>
<section class="screen" id="s-explanation">__EXPLANATION__</section>
<section class="screen" id="s-exercise">__EXERCISE__</section>
__EXAM__
</main>
<footer>English · Unit __UNIT_N__ · <a href="../../?s=plan">Back to the plan</a></footer>
<script src="unit-data.js" defer></script>
<script src="../../unit-app.js" defer></script>
<script>if("serviceWorker" in navigator)navigator.serviceWorker.register("../../sw.js").catch(function(){});</script></body>
</html>'''


def fill_item(i, before, ans, after):
    return ('<li><span class="n">%s</span><span class="sen">%s<input class="fill" data-a="%s">%s</span></li>'
            % (ar(i), esc(before), esc(ans), esc(after)))


def mcq_item(name, question, options, correct, note=''):
    opts = ''.join('<label data-v="%s"><input type="radio" name="%s" value="%s"><span class="%s">%s</span></label>'
                   % (chr(97 + k), name, chr(97 + k), 'latin' if any(c.isascii() and c.isalpha() for c in o) else '', esc(o))
                   for k, o in enumerate(options))
    head = '<p style="margin-top:12px"><b>%s</b></p>' % question if question else ''
    return head + '<div class="mcq" data-a="%s">%s</div>' % (correct, opts)


def render(u, n):
    wk = DATA['weeks'][n - 1]
    g = [x for x in VPLAN['grammar'] if x['w'] == n][0]
    unit_levels = {1:'A1',2:'A1',3:'A1',4:'A1',5:'A2',6:'A1–A2',7:'A1',8:'A1',9:'A2–B1',10:'A2–B1',11:'A1',12:'A2–B1',13:'A1–A2',14:'A2',15:'B1',16:'B1–B2'}

    # ---- grammar ----
    def _row(r):
        return '<tr>' + ''.join('<td class="latin">%s</td>' % x for x in r) + '</tr>'
    tbl = ''.join(_row(r) for r in u['table'])
    EXTRA_TH = '<th class="latin">Second form</th>' if any(len(r) > 3 for r in u['table']) else ''
    rules = ''.join('<div class="rule">%s</div>' % r for r in u['rules'])
    notes = ''.join('<p class="note">%s</p>' % r for r in u.get('notes', []))
    video = ''
    if g['id']:
        video = ('<div class="card"><h3>Grammar video</h3>'
                 '<p class="note">%s · %s</p>'
                 '<div class="vfacade" data-vid="%s" data-title="%s" role="button" tabindex="0" aria-label="Play video">'
                 '<img src="https://i.ytimg.com/vi/%s/hqdefault.jpg" alt="%s" loading="lazy">'
                 '<span class="vplay">▶</span></div>'
                 '<p class="note" style="margin-top:8px">%s · %s · engVid</p></div>'
                 % (g['level'], g['why'], g['id'], esc(g['title']), g['id'], esc(g['title']), esc(g['title']), g.get('teacher','Rebecca')))
    else:
        video = ('<div class="card"><h3>Grammar video</h3><p class="note">No Rebecca video for this rule yet.</p></div>')

    grammar = '''
<section class="screen on" id="s-grammar">
  <div class="card hero">
    <span class="unit-tag">Unit %s · week %s</span>
    <h2 class="big">%s<span class="latin">%s</span></h2>
    <p>%s</p>
  </div>
  %s
  <div class="card">
    <h3>Forms</h3>
    <table><tr><th>Case</th><th class="latin">Form</th>{EXTRA_TH}<th>Example</th></tr>%s</table>
    %s
    %s
  </div>
  <div class="card" id="ex1">
    <h3>Exercise 1 · 15 sentences, put the right verb</h3>
    <ul class="ex">%s</ul>
    <div class="btnrow"><button type="button" class="btn solid" data-check="ex1">Check</button><span class="fb" id="ex1-fb"></span></div>
  </div>
  <div class="card" id="ex2">
    <h3>Exercise 2 · negatives and questions (10)</h3>
    <ul class="ex">%s</ul>
    <div class="btnrow"><button type="button" class="btn solid" data-check="ex2">Check</button><span class="fb" id="ex2-fb"></span></div>
  </div>
  <div class="card" id="ex3">
    <h3>Exercise 3 · choose the correct sentence (8)</h3>
    %s
    <div class="btnrow"><button type="button" class="btn solid" data-check="ex3">Check</button><span class="fb" id="ex3-fb"></span></div>
  </div>
</section>''' % (
        ar(n), ar(n), u['title_ar'], esc(u['title_en']), u['intro'], video,
        tbl, rules, notes,
        ''.join(fill_item(i + 1, *x) for i, x in enumerate(u['ex1'])),
        ''.join(fill_item(i + 1, *x) for i, x in enumerate(u['ex2'])),
        ''.join(mcq_item('g%d' % (k + 1), '<b>%s</b>' % ar(k + 1), opts, c)
                for k, (opts, c) in enumerate(u['ex3'])))
    grammar = grammar.replace('{EXTRA_TH}', EXTRA_TH)

    # ---- words ----
    out = []
    for d in range((n - 1) * 5, (n - 1) * 5 + 5):
        day = DAYS[d]
        rows = []
        for w in day['words']:
            gl = u['gloss'].get(w['w'], '')
            rows.append('<li class="wrow"><span class="wmain"><b class="latin">%s</b>'
                        '<span class="wsent latin">%s</span>%s</span>%s</li>'
                        % (esc(w['w']), esc(w['s']), ('<span class="wgloss">%s</span>' % esc(gl)) if gl else '',
                           ybtn(w['w'])))
        out.append('<details class="card daybox"%s><summary><span class="dnum">%s</span>'
                   '<span class="dname">%s<small class="latin">%s</small></span>'
                   '<span class="dcount">%s words</span></summary><ul class="wlist">%s</ul></details>'
                   % (' open' if d == (n - 1) * 5 else '', ar(d - (n - 1) * 5 + 1), u['day_titles'][d - (n - 1) * 5],
                      day['topic'], ar(len(day['words'])), ''.join(rows)))
    words = ''.join(out)

    # ---- lesson ----
    text = ''.join('<p>%s</p>' % esc(p) for p in u['text'])
    qs = ''.join(mcq_item('t%d' % (k + 1), '<b>%s · %s</b>' % (ar(k + 1), q), o, c)
                 for k, (q, o, c) in enumerate(u['qtext']))
    dlg = ''.join('<div class="line"><span class="who">%s:</span><span>%s</span></div>' % (esc(a), esc(b))
                  for a, b in u['dialogue'])
    qd = ''.join(fill_item(k + 1, *x) for k, x in enumerate(u['qdial']))
    lesson = '''
<section class="screen" id="s-lesson">
  <div class="card">
    <h3>Text · %s</h3>
    <p class="note">Read the text once without a dictionary, then answer the questions under it.</p>
    <div class="text-en">%s</div>
  </div>
  <div class="card" id="ex4">
    <h3>Questions on the text</h3>
    %s
    <div class="btnrow"><button type="button" class="btn solid" data-check="ex4">Check</button><span class="fb" id="ex4-fb"></span></div>
  </div>
  <div class="card">
    <h3>Conversation · %s</h3>
    <div class="dlg">%s</div>
    <p class="note">%s</p>
  </div>
  <div class="card" id="ex5">
    <h3>Complete the conversation</h3>
    <ul class="ex">%s</ul>
    <div class="btnrow"><button type="button" class="btn solid" data-check="ex5">Check</button><span class="fb" id="ex5-fb"></span></div>
  </div>
</section>''' % (u['text_title'], text, qs, u['dlg_title'], dlg, u.get('dlg_note', ''), qd)

    # ---- skills ----
    skills = '''
<section class="screen skills" id="s-skills">
  <div class="card">
    <h3><span class="badge">Listening</span> Listen to this week lesson</h3>
    <p>%s</p>
    <div class="btnrow">
      <button type="button" class="mini solid" data-src="%s" data-ext="%s" data-title="ELLLO · Lesson">Open the lesson</button>
    </div>
    <p class="note">%s</p>
  </div>
  <div class="card">
    <h3><span class="badge">Speaking</span> %s</h3>
    <ul class="checklist">%s</ul>
    <p class="note">Record one minute, then listen back: if you forgot the rule, do it again.</p>
  </div>
  <div class="card">
    <h3><span class="badge">Reading</span> the text out loud</h3>
    <p>Go back to "%s" and read it out loud twice. The second time in a minute and a half.</p>
    <div class="btnrow"><button type="button" class="btn" data-go="lesson">Open the text</button></div>
  </div>
  <div class="card">
    <h3><span class="badge">Writing</span> %s</h3>
    <ul class="checklist">%s</ul>
    <p class="note">%s</p>
  </div>
</section>''' % (u['listen_note'], esc(wk['elllo']), esc(wk['elllo']), u['listen_after'],
                  u['speak_title'], ''.join('<li>%s</li>' % x for x in u['speak']),
                  u['text_title'], u['write_title'], ''.join('<li>%s</li>' % x for x in u['write']), u['write_note'])

    # ---- phonics ----
    ph = []
    for k, p in enumerate(u['phonics'], 1):
        phonics_words = ' · '.join(p['words'])
        btns = ''.join(ybtn(w) for w in p['words'])
        pairs = ''.join('<span>%s</span>' % esc(x) for x in p.get('pairs', []))
        vid = ''
        if p.get('vid'):
            vid = ('<div class="vfacade" style="margin-top:10px" data-vid="%s" data-title="%s" role="button" tabindex="0" aria-label="Play video">'
                   '<img src="https://i.ytimg.com/vi/%s/hqdefault.jpg" alt="%s" loading="lazy">'
                   '<span class="vplay">▶</span></div>' % (p['vid'], esc(p['ip']), p['vid'], esc(p['ip'])))
        ph.append('<div class="card"><h3>%s · the sound <span class="latin">%s</span></h3><p>%s</p>'
                  '<div class="snd"><span class="ip">%s</span><span class="ex">%s</span></div>'
                  '<div class="btnrow">%s</div>%s%s</div>'
                  % (ar(k), p['ip'], p['hint'], p['ip'], phonics_words, btns,
                     ('<div class="pair">%s</div>' % pairs) if pairs else '', vid))
    pq = ''.join(mcq_item('p%d' % (k + 1), '<b>%s · %s</b>' % (ar(k + 1), q), o, c)
                 for k, (q, o, c) in enumerate(u['pq']))
    phonics = '''
<section class="screen" id="s-phonics">
  <div class="card hero">
    <h3>Phonics this week · 3 sounds</h3>
    <p>Use 3 sounds from the unit words. Tap the speaker button and repeat each word 3 times out loud.</p>
  </div>
  %s
  <div class="card" id="ex6">
    <h3>Train your ear</h3>
    %s
    <div class="btnrow"><button type="button" class="btn solid" data-check="ex6">Check</button><span class="fb" id="ex6-fb"></span></div>
  </div>
</section>''' % (''.join(ph), pq)

    # ---- exam ----
    exam_html = '''
<section class="screen" id="s-exam">
  <div class="card hero">
    <h3>Unit test %s</h3>
    <p>12 questions on grammar, words, the text and phonics. Answer, then press Check to see your score.</p>
    <p class="note" id="exam-best"></p>
  </div>
  <div id="exam-box"></div>
  <div class="card">
    <div class="btnrow"><button type="button" class="btn solid" id="exam-go">Check the test</button><span class="fb" id="exam-fb"></span></div>
    <div id="exam-review"></div>
  </div>
</section>''' % ar(n)

    def screen_body(markup):
        return markup[markup.index('>') + 1:markup.rfind('</section>')]

    grammar_body = screen_body(grammar)
    g_cut = grammar_body.index('<div class="card" id="ex1">')
    grammar_explanation = grammar_body[:g_cut]
    grammar_exercises = grammar_body[g_cut:]

    lesson_body = screen_body(lesson)

    explanation = grammar_explanation
    exercise = grammar_exercises + lesson_body + screen_body(skills) + screen_body(phonics)

    exam_js = ''  # per-unit exam data now lives in unit-data.js

    page = (PAGE.replace('__TITLE__', 'Unit ' + ar(n))
                .replace('__UNIT__', 'Unit ' + ar(n))
                .replace('__UNIT_N__', ar(n))
                .replace('__EN__', esc(u['title_en']))
                .replace('__LEVEL__', unit_levels[n])
                .replace('__CSS__', CSS)
                .replace('__EXPLANATION__', explanation)
                .replace('__WORDS__', words)
                .replace('__EXERCISE__', exercise)
                .replace('__EXAM__', exam_html)
                .replace('__JS__', JS + exam_js))
    out = os.path.join(ROOT, 'weeks', 'w%d' % n)
    os.makedirs(out, exist_ok=True)
    open(os.path.join(out, 'index.html'), 'w', encoding='utf-8').write(page)
    data_js = ('window.UNIT_N=%d;\nwindow.EXAM=%s;\n'
               % (n, json.dumps(u['exam'], ensure_ascii=False, separators=(',', ':'))))
    open(os.path.join(out, 'unit-data.js'), 'w', encoding='utf-8').write(data_js)
    print('wrote', out, len(page))


if __name__ == '__main__':
    from units_content import UNITS
    for a in sys.argv[1:]:
        n = int(a)
        render(UNITS[n], n)
