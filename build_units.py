# -*- coding: utf-8 -*-
"""Builds weekly unit pages (weeks 2..16) in the same shape as week 1:
Grammar (+Rebecca video) / Words / Lesson+Dialogue / Skills / Phonics / Exam.
Content lives in UNITS below; run `python3 build_units.py 2 3 4` to build a batch.
"""
import json, os, sys, html

ROOT = os.path.dirname(os.path.abspath(__file__))
DATA = json.load(open('/workspace/english-site/data.json', encoding='utf-8'))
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
    return ('<button type="button" class="mini" data-src="%s" data-ext="%s" data-title="%s">%s</button>'
            % (esc(yg_embed(w)), esc(yg_page(w)), esc(w), label))

CSS = open(os.path.join(ROOT, 'unit_css.txt'), encoding='utf-8').read()

JS = r'''
const tabs=document.querySelectorAll('nav button');
const screens=document.querySelectorAll('.screen');
function show(id){
  screens.forEach(s=>s.classList.toggle('on',s.id==='s-'+id));
  tabs.forEach(b=>b.classList.toggle('on',b.dataset.s===id));
  window.scrollTo({top:0,behavior:'instant'});
}
tabs.forEach(b=>b.addEventListener('click',()=>show(b.dataset.s)));
show(new URLSearchParams(location.search).get('p')||'grammar');
document.addEventListener('click', function(e){
  var f = e.target.closest ? e.target.closest('.vfacade') : null;
  if(!f) return;
  var id = f.getAttribute('data-vid'), t = f.getAttribute('data-title')||'';
  var d = document.createElement('div'); d.className = 'vframe';
  d.innerHTML = '<iframe src="https://www.youtube-nocookie.com/embed/'+id+'?rel=0&playsinline=1&autoplay=1" title="'+t+'" allow="autoplay; encrypted-media; picture-in-picture; fullscreen" allowfullscreen referrerpolicy="origin"></iframe>';
  f.parentNode.replaceChild(d, f);
});
document.addEventListener('keydown', function(e){
  if((e.key==='Enter'||e.key===' ') && e.target.classList && e.target.classList.contains('vfacade')){ e.preventDefault(); e.target.click(); }
});
document.querySelectorAll('[data-go]').forEach(b=>b.addEventListener('click',()=>show(b.dataset.go)));
const viewEl=document.getElementById('view'), frame=viewEl.querySelector('iframe'), fb=viewEl.querySelector('.v-fallback');
function openView(d){
  viewEl.querySelector('.v-title').textContent=d.title||'';
  viewEl.querySelector('.v-ext').href=d.ext||d.src||'#';
  if(d.blocked==='1'){frame.style.display='none';frame.removeAttribute('src');fb.style.display='block';fb.querySelector('.v-fb-btn').href=d.ext||d.src;}
  else{fb.style.display='none';frame.style.display='block';frame.src=d.src;}
  viewEl.classList.add('on');document.body.style.overflow='hidden';
}
function closeView(){viewEl.classList.remove('on');frame.removeAttribute('src');document.body.style.overflow='';}
document.addEventListener('click',e=>{const b=e.target.closest('[data-src]');if(!b)return;e.preventDefault();openView(b.dataset);});
document.getElementById('vclose').addEventListener('click',closeView);
document.addEventListener('keydown',e=>{if(e.key==='Escape')closeView();});
document.querySelectorAll('[data-check]').forEach(btn=>{
  btn.addEventListener('click',()=>{
    const box=document.getElementById(btn.dataset.check);
    let ok=0,total=0;
    box.querySelectorAll('input.fill').forEach(inp=>{
      total++;
      const ans=(inp.dataset.a||'').split('|').map(s=>s.trim().toLowerCase());
      const val=inp.value.trim().toLowerCase().replace(/\s+/g,' ');
      const good=ans.includes(val);
      inp.classList.toggle('ok',good);inp.classList.toggle('no',!good);
      if(good)ok++;
    });
    box.querySelectorAll('.mcq').forEach(q=>{
      const pick=q.querySelector('input:checked');
      if(!pick)return;
      total++;
      const right=q.dataset.a;
      q.querySelectorAll('label').forEach(l=>l.classList.remove('ok','no'));
      pick.closest('label').classList.add(pick.value===right?'ok':'no');
      if(pick.value===right)ok++;
      else{const t=q.querySelector('label[data-v="'+right+'"]');if(t)t.classList.add('ok');}
    });
    const out=document.getElementById(btn.dataset.check+'-fb');
    if(out){out.textContent=ok+' of '+total+' correct';out.className='fb '+(ok===total?'good':'bad');}
  });
});
'''

PAGE = '''<!doctype html>
<html lang="ar" dir="rtl">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<meta name="theme-color" content="#FBF4E4">
<title>__TITLE__ · English</title>
<link rel="icon" href="data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 64 64'%3E%3Crect width='64' height='64' rx='14' fill='%23FBF4E4'/%3E%3Ctext x='32' y='44' font-family='Tahoma,Arial' font-size='34' font-weight='bold' fill='%23B58B34' text-anchor='middle'%3E%D8%A5%3C/text%3E%3C/svg%3E">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=El+Messiri:wght@400;500;600;700&family=Inter:wght@400;500;600&display=swap" rel="stylesheet">
<style>__CSS__</style>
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
      <h1 class="brand">__UNIT__<small class="latin">__EN__</small></h1>
    </div>
    <nav>
      <button type="button" data-s="grammar" class="on">Grammar</button>
      <button type="button" data-s="words">Words</button>
      <button type="button" data-s="lesson">Lesson</button>
      <button type="button" data-s="skills">Skills</button>
      <button type="button" data-s="phonics">Phonics</button>
      <button type="button" data-s="exam">Unit test</button>
    </nav>
  </div>
</header>

<main class="wrap">
__GRAMMAR__
<section class="screen" id="s-words">
  <div class="card hero">
    <h3>Words this week · 100 words</h3>
    <p>20 words a day for five days. Every word comes with a ready sentence, and new words are marked.</p>
  </div>
__WORDS__
</section>
__LESSON__
__SKILLS__
__PHONICS__
__EXAM__
</main>
<script>__JS__</script>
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
                 '<p class="note">Level: %s · %s</p>'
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
        words = ' · '.join(p['words'])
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
                  % (ar(k), p['ip'], p['hint'], p['ip'], words, btns,
                     ('<div class="pair">%s</div>' % pairs) if pairs else '', vid))
    pq = ''.join(mcq_item('p%d' % (k + 1), '<b>%s · %s</b>' % (ar(k + 1), q), o, c)
                 for k, (q, o, c) in enumerate(u['pq']))
    phonics = '''
<section class="screen" id="s-phonics">
  <div class="card hero">
    <h3>Phonics this week · 3 sounds</h3>
    <p>Every week: 3 sounds from the unit words. Listen to the word in YouGlish and repeat it 3 times out loud.</p>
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

    exam_js = '''
const EXAM=%s;
const PART_TAB={Grammar:'grammar',Words:'words',Lesson:'lesson',Phonics:'phonics'};
(function(){
  const box=document.getElementById('exam-box');
  if(!box)return;
  box.innerHTML=EXAM.map((x,i)=>'<div class="card exam-q" data-i="'+i+'"><h3><span class="badge">'+(i+1)+'</span> '+x.p+'</h3>'+
    '<p class="latin" style="direction:ltr;text-align:left;font-size:15px;color:var(--ink)">'+x.q+'</p>'+
    '<div class="mcq">'+x.o.map((o,j)=>'<label data-v="'+j+'"><input type="radio" name="e'+i+'" value="'+j+'">'+
    '<span class="'+([...o].some(c=>c>='A'&&c<='z')?'latin':'')+'">'+o+'</span></label>').join('')+'</div></div>').join('');
  const bestKey='w%s_exam_best';
  const showBest=()=>{const b=localStorage.getItem(bestKey);if(b)document.getElementById('exam-best').textContent='Your best score so far: '+b+' of '+EXAM.length;};
  showBest();
  document.getElementById('exam-go').addEventListener('click',()=>{
    let ok=0;const wrong=[];
    EXAM.forEach((x,i)=>{
      const q=box.querySelector('.exam-q[data-i="'+i+'"]');
      const pick=q.querySelector('input:checked');
      q.querySelectorAll('label').forEach(l=>l.classList.remove('ok','no'));
      q.querySelector('.mcq label[data-v="'+x.a+'"]').classList.add('ok');
      if(pick&&+pick.value===x.a){ok++;}else{if(pick)pick.closest('label').classList.add('no');wrong.push(x);}
    });
    const fb=document.getElementById('exam-fb');
    fb.textContent=ok+' of '+EXAM.length;
    fb.className='fb '+(ok===EXAM.length?'good':'bad');
    const best=parseInt(localStorage.getItem(bestKey)||'0',10);
    if(ok>best){localStorage.setItem(bestKey,String(ok));}
    showBest();
    const rev=document.getElementById('exam-review');
    if(!wrong.length){rev.innerHTML='<p class="note" style="margin-top:12px">All correct. Close the unit and go to the next day.</p>';}
    else{
      const parts=[...new Set(wrong.map(w=>w.p))];
      rev.innerHTML='<p class="note" style="margin-top:12px">Needs review: '+parts.map(p=>'<button type="button" class="mini" data-go="'+PART_TAB[p]+'">'+p+'</button>').join(' ')+'</p>';
      rev.querySelectorAll('[data-go]').forEach(b=>b.addEventListener('click',()=>show(b.dataset.go)));
    }
  });
})();
''' % (json.dumps(u['exam'], ensure_ascii=False, separators=(',', ':')), n)

    page = (PAGE.replace('__TITLE__', 'Unit ' + ar(n))
                .replace('__UNIT__', 'Unit ' + ar(n))
                .replace('__EN__', esc(u['title_en']))
                .replace('__CSS__', CSS)
                .replace('__GRAMMAR__', grammar)
                .replace('__WORDS__', words)
                .replace('__LESSON__', lesson)
                .replace('__SKILLS__', skills)
                .replace('__PHONICS__', phonics)
                .replace('__EXAM__', exam_html)
                .replace('__JS__', JS + exam_js))
    out = os.path.join(ROOT, 'weeks', 'w%d' % n)
    os.makedirs(out, exist_ok=True)
    open(os.path.join(out, 'index.html'), 'w', encoding='utf-8').write(page)
    print('wrote', out, len(page))


if __name__ == '__main__':
    from units_content import UNITS
    for a in sys.argv[1:]:
        n = int(a)
        render(UNITS[n], n)
