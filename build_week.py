# -*- coding: utf-8 -*-
"""Builds a weekly unit page: weeks/w<N>/index.html
Five parts: Grammar / Words / Lesson (text + dialogue) / Skills / Phonics.
Week 1 is written in full here; weeks 2..16 get their own content blocks later.
"""
import json, os, html

ROOT = os.path.dirname(os.path.abspath(__file__))
DATA = json.load(open('/workspace/english-site/data.json', encoding='utf-8'))
VPLAN = json.load(open(os.path.join(ROOT, 'video_plan.json'), encoding='utf-8'))
from tr import fix as _fix
try:
    VPLAN = _fix(VPLAN)
except Exception:
    pass
DAYS = DATA['days']

AR = '0123456789'
def ar(n):
    return ''.join(AR[int(c)] for c in str(n))

# ---------- Arabic glosses for the week-1 word list ----------
GLOSS = {'name':'what people call you','first name':'your name, not the family name','surname':'your family name','nickname':'a short friendly name',
 'old':'how many years you have','birthday':'the day you were born','address':'where you live',
 'nationality':'the country you belong to','born':'came into life','hometown':'the town you were born in',
 'college':'school after high school','course':'one subject you study','student':'a person who studies','classmate':'a person in your class',
 'neighbour':'a person living near you','form':'a paper with questions','single':'not married','married':'has a husband or wife',
 'introduce':'tell someone your name',
 'photo':'a picture','dress':'clothes for a woman','hair':'the top of your head','curly':'not straight, with circles','straight':'not curly',
 'grey':'the colour between black and white','eyes':'the two things you see with','smile':'a happy face','face':'the front of your head','beautiful':'very nice to look at',
 'pretty':'nice to look at','handsome':'good-looking, about a man','slim':'thin in a good way','thin':'not fat','short':'not tall',
 'tall':'high, not short','beard':'hair on the chin','moustache':'hair above the mouth','glasses':'you wear them to see','look like':'have the same face as',
 'friendly':'kind to people','polite':'says please and thank you','rude':'not polite','quiet':'does not talk much','serious':'not funny',
 'funny':'makes you laugh','shy':'afraid to talk to people','kind':'good to other people','honest':'says the truth','lazy':'does not want to work',
 'hard-working':'works a lot','patient':'can wait and stay calm','nervous':'worried, not calm','generous':'gives a lot to people',
 'stubborn':'will not change his mind','reliable':'you can trust him','selfish':'thinks only about himself','confident':'sure about himself',
 'sensible':'thinks before he acts','moody':'his feelings change a lot',
 'greet':'say hello','shake hands':'hold hands to say hello','stranger':'a person you do not know',
 'guest':'a person you invite home','welcome':'say hello and be nice','comfortable':'feeling good and easy','invitation':'a paper that asks you to come',
 'conversation':'two people talking',
 'goodbye':'the words you say when you leave','take care':'look after yourself','keep in touch':'talk to each other later',
 'see you soon':'we will meet again soon','later':'after some time','lovely':'very nice','hurry':'move fast',
 'sorry':'the word you say after a mistake','meet':'see someone for the first time','talk':'speak','friend':'a person you like',
}

DAY_TITLES = {1:'Name and details',2:'Looks',3:'Character',4:'Meeting new people',5:'Hello and goodbye'}

def yg_embed(w):
    from urllib.parse import quote
    return 'https://youglish.com/pronounce/%s/english/all/emb=1&e_id=yg1&e_comp=9&e_h=-1&e_notif_h=1&e_cur_w=340' % quote(w)

def yg_page(w):
    from urllib.parse import quote
    return 'https://youglish.com/pronounce/%s/english/us?' % quote(w)

def ybtn(w, label='YouGlish'):
    return ('<button type="button" class="mini" data-src="%s" data-ext="%s" data-title="%s">%s</button>'
            % (html.escape(yg_embed(w), True), html.escape(yg_page(w), True), html.escape(w, True), label))

def words_section():
    out = []
    for d in range(5):
        day = DAYS[d]
        rows = []
        for w in day['words']:
            g = GLOSS.get(w['w'], '')
            tag = 'new' if w['t'] in ('جديدة','new') else ''
            rows.append(
                '<li class="wrow"><span class="wmain"><b class="latin">%s</b>'
                '<span class="wsent latin">%s</span>%s</span>%s</li>'
                % (html.escape(w['w']), html.escape(w['s']),
                   ('<span class="wgloss">%s</span>' % html.escape(g)) if g else '',
                   ybtn(w['w'], 'Say it')))
        out.append(
            '<details class="card daybox"%s><summary><span class="dnum">%s</span>'
            '<span class="dname">%s<small class="latin">%s</small></span>'
            '<span class="dcount">%s words</span></summary><ul class="wlist">%s</ul></details>'
            % (' open' if d == 0 else '', ar(d + 1), DAY_TITLES[d + 1], day['topic'],
               ar(len(day['words'])), ''.join(rows)))
    return ''.join(out)

CSS = open(os.path.join(ROOT, 'unit_css.txt'), encoding='utf-8').read()
_OLD_CSS = r'''
:root{
  --cream:#FBF4E4; --paper:#FFFDF8; --line:#EBDFC2; --line-soft:#F2E9D4;
  --gold:#B58B34; --gold-deep:#8C6820; --gold-wash:#F5E9CC;
  --ink:#2E2618; --ink-2:#5C5140; --muted:#867654;
  --ok:#3E7A4E; --ok-wash:#E8F1E6; --no:#9C3A2E; --no-wash:#F8E7E3;
  --r:16px; --shadow:0 1px 2px rgba(70,52,12,.05), 0 6px 20px -14px rgba(70,52,12,.35);
}
*{box-sizing:border-box}
html{-webkit-text-size-adjust:100%}
body{margin:0;background:var(--cream);color:var(--ink);
  font-family:"El Messiri","Segoe UI",Tahoma,system-ui,sans-serif;
  font-size:15.5px;line-height:1.75;padding-bottom:calc(30px + env(safe-area-inset-bottom))}
.latin{font-family:"Inter","El Messiri",system-ui,sans-serif;letter-spacing:0}
a{color:inherit;text-decoration:none}
.wrap{max-width:520px;margin:0 auto;padding:0 16px}
header{position:sticky;top:0;z-index:20;background:rgba(251,244,228,.95);
  backdrop-filter:saturate(1.4) blur(10px);border-bottom:1px solid var(--line);padding:12px 0 0}
.top{display:flex;align-items:center;justify-content:space-between;gap:10px}
.back{font-size:12.5px;color:var(--muted)}
.brand{font-size:19px;font-weight:700;margin:0}
.brand small{display:block;font-size:12px;font-weight:500;color:var(--muted)}
nav{display:flex;gap:5px;overflow-x:auto;padding:10px 0 10px;scrollbar-width:none}
nav::-webkit-scrollbar{display:none}
nav button{flex:0 0 auto;font:inherit;font-size:12.5px;font-weight:500;padding:7px 11px;
  border-radius:999px;border:1px solid var(--line);background:var(--paper);color:var(--ink-2);cursor:pointer}
nav button.on{background:var(--gold);border-color:var(--gold);color:#fff;font-weight:600}
.screen{display:none;padding-top:16px}
.screen.on{display:block}
.card{background:var(--paper);border:1px solid var(--line);border-radius:var(--r);
  padding:16px;margin:0 0 12px;box-shadow:var(--shadow)}
.card h3{margin:0 0 10px;font-size:16.5px;font-weight:700}
.card h4{margin:14px 0 6px;font-size:14px;font-weight:600;color:var(--gold-deep)}
.card p{margin:0 0 10px;color:var(--ink-2);font-size:14.5px}
.card p:last-child{margin-bottom:0}
.hero{background:linear-gradient(180deg,#FFFDF8,#FCF6E8)}
.unit-tag{display:inline-block;font-size:11.5px;font-weight:600;color:var(--gold-deep);
  background:var(--gold-wash);border-radius:999px;padding:3px 10px;margin-bottom:8px}
h2.big{margin:0 0 4px;font-size:21px;font-weight:700;line-height:1.4}
h2.big .latin{display:block;font-size:16px;font-weight:600;color:var(--gold-deep);margin-top:2px}
ul{margin:0;padding:0;list-style:none}
table{width:100%;border-collapse:collapse;font-size:14px;margin:6px 0 4px}
th,td{text-align:right;padding:8px 6px;border-bottom:1px solid var(--line-soft)}
th{font-size:12px;color:var(--muted);font-weight:600}
td.latin,th.latin{text-align:left;direction:ltr}
.rule{background:var(--gold-wash);border-radius:12px;padding:12px 14px;margin:10px 0;font-size:14px}
.rule b{color:var(--gold-deep)}
.note{font-size:13px;color:var(--muted)}
.ex li{display:flex;gap:8px;align-items:baseline;padding:7px 0;border-bottom:1px solid var(--line-soft);font-size:14.5px}
.ex li:last-child{border-bottom:0}
.ex .n{color:var(--muted);font-size:12px;min-width:16px}
.ex .sen{direction:ltr;text-align:left;flex:1}
input.fill{font:inherit;font-family:"Inter",system-ui,sans-serif;font-size:14px;
  border:1px solid var(--line);border-radius:9px;background:#fff;padding:5px 9px;min-width:74px;
  text-align:center;color:var(--ink)}
input.fill:focus{outline:2px solid var(--gold-wash);border-color:var(--gold)}
input.fill.ok{border-color:var(--ok);background:var(--ok-wash)}
input.fill.no{border-color:var(--no);background:var(--no-wash)}
.btn{font:inherit;font-size:13px;font-weight:600;border-radius:10px;padding:8px 16px;cursor:pointer;
  border:1px solid var(--gold);background:#fff;color:var(--gold-deep)}
.btn.solid{background:var(--gold);color:#fff}
.btnrow{display:flex;gap:8px;align-items:center;margin-top:12px;flex-wrap:wrap}
.fb{font-size:13px;color:var(--muted)}
.fb.good{color:var(--ok);font-weight:600}
.fb.bad{color:var(--no);font-weight:600}
details.daybox{padding:0;overflow:hidden}
details.daybox>summary{list-style:none;cursor:pointer;display:flex;align-items:center;gap:10px;padding:14px 16px}
details.daybox>summary::-webkit-details-marker{display:none}
.dnum{width:26px;height:26px;border-radius:8px;background:var(--gold-wash);color:var(--gold-deep);
  font-size:12.5px;font-weight:700;display:grid;place-items:center;flex:0 0 auto}
.dname{flex:1;font-weight:600;font-size:14.5px}
.dname small{display:block;font-size:11.5px;color:var(--muted);font-weight:500}
.dcount{font-size:11.5px;color:var(--muted)}
.wlist{padding:0 16px 12px}
.wrow{display:flex;gap:10px;align-items:center;padding:9px 0;border-bottom:1px solid var(--line-soft)}
.wrow:last-child{border-bottom:0}
.wmain{flex:1;min-width:0}
.wmain b{display:block;font-size:14.5px;font-weight:600}
.wsent{display:block;font-size:13px;color:var(--ink-2);direction:ltr;text-align:left}
.wgloss{display:block;font-size:12.5px;color:var(--muted)}
.mini{font:inherit;font-size:11.5px;font-weight:600;color:var(--gold-deep);background:#fff;
  border:1px solid var(--line);border-radius:999px;padding:5px 10px;cursor:pointer;flex:0 0 auto}
.mini.solid{background:var(--gold);border-color:var(--gold);color:#fff}
.text-en{direction:ltr;text-align:left;font-family:"Inter",system-ui,sans-serif;font-size:14.5px;
  line-height:1.85;color:var(--ink);background:#fff;border:1px solid var(--line-soft);
  border-radius:12px;padding:14px;margin:8px 0}
.text-en p{margin:0 0 10px;color:var(--ink);font-size:14.5px}
.text-en p:last-child{margin:0}
.dlg{display:grid;gap:6px;margin:8px 0}
.dlg .line{display:flex;gap:8px;direction:ltr;text-align:left;font-family:"Inter",system-ui,sans-serif;font-size:14px}
.dlg .who{flex:0 0 auto;font-weight:600;color:var(--gold-deep);min-width:22px}
.mcq{display:grid;gap:7px;margin:6px 0 0}
.mcq label{display:flex;gap:8px;align-items:center;font-size:14px;border:1px solid var(--line);
  border-radius:10px;padding:8px 10px;cursor:pointer;background:#fff}
.mcq label.ok{border-color:var(--ok);background:var(--ok-wash)}
.mcq label.no{border-color:var(--no);background:var(--no-wash)}
.skills .card h3{display:flex;align-items:center;gap:8px}
.badge{font-size:11px;font-weight:600;color:#fff;background:var(--gold);border-radius:999px;padding:2px 8px}
.checklist li{font-size:14px;color:var(--ink-2);padding:5px 0 5px 0;border-bottom:1px solid var(--line-soft)}
.checklist li:last-child{border-bottom:0}
.snd{display:flex;align-items:center;gap:10px;padding:10px 0;border-bottom:1px solid var(--line-soft)}
.snd:last-child{border-bottom:0}
.snd .ip{font-family:"Inter",system-ui,sans-serif;font-size:15px;font-weight:600;color:var(--gold-deep);min-width:44px}
.snd .ex{flex:1;font-size:13.5px;color:var(--ink-2);direction:ltr;text-align:left}
.pair{display:flex;gap:8px;flex-wrap:wrap;margin-top:8px}
.pair span{font-family:"Inter",system-ui,sans-serif;font-size:13px;background:#fff;border:1px solid var(--line);
  border-radius:8px;padding:4px 10px}
/* viewer */
#view{position:fixed;inset:0;z-index:60;background:var(--cream);display:none}
#view.on{display:flex;flex-direction:column}
.v-bar{display:flex;align-items:center;gap:10px;padding:10px 12px;border-bottom:1px solid var(--line);background:var(--paper)}
.v-close{font:inherit;font-size:15px;border:1px solid var(--line);background:#fff;border-radius:10px;
  width:34px;height:34px;cursor:pointer;color:var(--ink-2)}
.v-title{flex:1;font-size:13.5px;font-weight:600;text-align:center;direction:ltr}
.v-ext{font-size:12px;color:var(--muted);border:1px solid var(--line);border-radius:999px;padding:5px 10px;background:#fff}
.v-body{flex:1;position:relative;background:#fff}
.v-body iframe{position:absolute;inset:0;width:100%;height:100%;border:0}
.vframe{position:relative;padding-top:56.25%;border-radius:12px;overflow:hidden;background:#000;margin:8px 0 0}
.vframe iframe{position:absolute;inset:0;width:100%;height:100%;border:0}
.vfacade{position:relative;padding-top:56.25%;border-radius:12px;overflow:hidden;background:#1b1b1b;margin:8px 0 0;cursor:pointer}
.vfacade img{position:absolute;inset:0;width:100%;height:100%;object-fit:cover}
.vfacade .vplay{position:absolute;left:50%;top:50%;transform:translate(-50%,-50%);width:64px;height:64px;border-radius:50%;background:rgba(181,139,52,.95);color:#fff;font-size:24px;display:flex;align-items:center;justify-content:center;padding-left:4px;box-shadow:0 4px 16px rgba(0,0,0,.35)}
.v-fallback{display:none;padding:40px 24px;text-align:center}
.v-fallback .big{font-size:26px;color:var(--gold);margin-bottom:10px}
.v-fb-text{font-size:14px;color:var(--ink-2);margin:0 0 16px}
'''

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
document.querySelectorAll('[data-go]').forEach(b=>b.addEventListener('click',()=>show(b.dataset.go)));

/* viewer */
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

/* self-checking exercises */

/* ---------- unit exam ---------- */
const EXAM=[
 {p:'Grammar',q:'I ___ from Cairo.',o:['am','is','are'],a:0},
 {p:'Grammar',q:'She ___ my classmate.',o:['am','is','are'],a:1},
 {p:'Grammar',q:'They ___ at college now.',o:['am','is','are'],a:2},
 {p:'Grammar',q:'He ___ a teacher. (negative)',o:["isn't",'is','not is'],a:0},
 {p:'Grammar',q:'___ you a student?',o:['Is','Are','Am'],a:1},
 {p:'Words',q:'hometown means',o:['the town you were born in','where you live','the country you belong to'],a:0},
 {p:'Words',q:'patient means',o:['stubborn','can wait and stay calm','lazy'],a:1},
 {p:'Words',q:'Complete: Take ___ , Nour.',o:['care','sorry','later'],a:0},
 {p:'Lesson',q:'In the text: who is Salma?',o:['The teacher','A classmate of Nour','Nour sister'],a:1},
 {p:'Lesson',q:'In the conversation: is your teacher strict?',o:["No, he isn't. He is patient.",'Yes, he is.','He is very strict.'],a:0},
 {p:'Phonics',q:'Which word has the /eɪ/ sound?',o:['name','dress','photo'],a:0},
 {p:'Phonics',q:'Which word has the /əʊ/ sound?',o:['friend','photo','grey'],a:1}
];
const PART_TAB={Grammar:'grammar',Words:'words',Lesson:'lesson',Phonics:'phonics'};
(function(){
  const box=document.getElementById('exam-box');
  if(!box)return;
  box.innerHTML=EXAM.map((x,i)=>'<div class="card exam-q" data-i="'+i+'"><h3><span class="badge">'+(i+1)+'</span> '+x.p+'</h3>'+
    '<p class="latin" style="direction:ltr;text-align:left;font-size:15px;color:var(--ink)">'+x.q+'</p>'+
    '<div class="mcq">'+x.o.map((o,j)=>'<label data-v="'+j+'"><input type="radio" name="e'+i+'" value="'+j+'">'+
    '<span class="'+(/[A-Za-z]/.test(o)?'latin':'')+'">'+o+'</span></label>').join('')+'</div></div>').join('');
  const bestKey='w1_exam_best';
  const showBest=()=>{const b=localStorage.getItem(bestKey);if(b)document.getElementById('exam-best').textContent='Your best score so far: '+b+' of '+EXAM.length;};
  showBest();
  document.getElementById('exam-go').addEventListener('click',()=>{
    let ok=0;const wrong=[];
    EXAM.forEach((x,i)=>{
      const q=box.querySelector('.exam-q[data-i="'+i+'"]');
      const pick=q.querySelector('input:checked');
      q.querySelectorAll('label').forEach(l=>l.classList.remove('ok','no'));
      q.querySelector('label[data-v="'+x.a+'"]').classList.add('ok');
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

document.querySelectorAll('[data-check]').forEach(btn=>{
  btn.addEventListener('click',()=>{
    const box=document.getElementById(btn.dataset.check);
    let ok=0,total=0;
    box.querySelectorAll('input.fill').forEach(inp=>{
      total++;
      const ans=(inp.dataset.a||'').split('|').map(s=>s.trim().toLowerCase());
      const val=inp.value.trim().toLowerCase();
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
      else q.querySelector('label[data-v="'+right+'"]').classList.add('ok');
    });
    const out=document.getElementById(btn.dataset.check+'-fb');
    if(out){out.textContent=ok+' of '+total+' correct';out.className='fb '+(ok===total?'good':'bad');}
  });
});
'''

def build_week1():
    grammar = r'''
<section class="screen on" id="s-grammar">
  <div class="card hero">
    <span class="unit-tag">Unit 1 · week 1</span>
    <h2 class="big">The verb be<span class="latin">am / is / are</span></h2>
    <p>Every English sentence needs <b class="latin">am / is / are</b>: the person or thing first, then a description. There is no other verb in the sentence.</p>
  </div>

  <div class="card">
    <h3>Grammar video</h3>
    <p class="note">__GLEVEL__</p>
    <div class="vfacade" data-vid="__GID__" data-title="__GTITLE__" role="button" tabindex="0" aria-label="Play video"><img src="https://i.ytimg.com/vi/__GID__/hqdefault.jpg" alt="__GTITLE__" loading="lazy"><span class="vplay">▶</span></div>
    <p class="note" style="margin-top:8px">__GTITLE__</p>
  </div>

  <div class="card">
    <h3>Forms</h3>
    <table>
      <tr><th>Pronoun</th><th class="latin">be</th><th>Example</th></tr>
      <tr><td class="latin">I</td><td class="latin">am</td><td class="latin">I am a student.</td></tr>
      <tr><td class="latin">you / we / they</td><td class="latin">are</td><td class="latin">They are here.</td></tr>
      <tr><td class="latin">he / she / it</td><td class="latin">is</td><td class="latin">She is kind.</td></tr>
    </table>
    <div class="rule"><b>Short form:</b> <span class="latin">I'm · you're · he's · she's · it's · we're · they're</span><br>
    <b>Negative:</b> <span class="latin">I'm not · he isn't · they aren't</span><br>
    <b>Question:</b> <span class="latin">Are you a student? · Is she Egyptian?</span></div>
    <p class="note">You cannot drop <b class="latin">am</b>: <span class="latin">I am a student.</span> Not <span class="latin">I student.</span></p>
  </div>

  <div class="card" id="ex1">
    <h3>Exercise 1 · 15 sentences, put the right verb</h3>
    <ul class="ex">
      <li><span class="n">1</span><span class="sen">I <input class="fill" data-a="am"> from Cairo.</span></li>
      <li><span class="n">2</span><span class="sen">She <input class="fill" data-a="is"> my classmate.</span></li>
      <li><span class="n">3</span><span class="sen">They <input class="fill" data-a="are"> at college now.</span></li>
      <li><span class="n">4</span><span class="sen">My name <input class="fill" data-a="is"> Menna.</span></li>
      <li><span class="n">5</span><span class="sen">We <input class="fill" data-a="are"> in the same class.</span></li>
      <li><span class="n">6</span><span class="sen">You <input class="fill" data-a="are"> very kind.</span></li>
      <li><span class="n">7</span><span class="sen">It <input class="fill" data-a="is"> a big college.</span></li>
      <li><span class="n">8</span><span class="sen">My parents <input class="fill" data-a="are"> from Giza.</span></li>
      <li><span class="n">9</span><span class="sen">My brother <input class="fill" data-a="is"> nineteen years old.</span></li>
      <li><span class="n">10</span><span class="sen">His friends <input class="fill" data-a="are"> friendly.</span></li>
      <li><span class="n">11</span><span class="sen">The teacher <input class="fill" data-a="is"> patient.</span></li>
      <li><span class="n">12</span><span class="sen">My sister and I <input class="fill" data-a="are"> students.</span></li>
      <li><span class="n">13</span><span class="sen">This <input class="fill" data-a="is"> my first week.</span></li>
      <li><span class="n">14</span><span class="sen">Those students <input class="fill" data-a="are"> from Alexandria.</span></li>
      <li><span class="n">15</span><span class="sen">My hometown <input class="fill" data-a="is"> near Cairo.</span></li>
    </ul>
    <div class="btnrow"><button type="button" class="btn solid" data-check="ex1">Check</button><span class="fb" id="ex1-fb"></span></div>
  </div>

  <div class="card" id="ex2">
    <h3>Exercise 2 · negatives and questions (10)</h3>
    <ul class="ex">
      <li><span class="n">1</span><span class="sen">I <input class="fill" data-a="am not|i'm not"> shy. (negative)</span></li>
      <li><span class="n">2</span><span class="sen">He <input class="fill" data-a="is not|isn't"> a teacher. (negative)</span></li>
      <li><span class="n">3</span><span class="sen">They <input class="fill" data-a="are not|aren't"> at home. (negative)</span></li>
      <li><span class="n">4</span><span class="sen">My classmate <input class="fill" data-a="is not|isn't"> rude. (negative)</span></li>
      <li><span class="n">5</span><span class="sen">We <input class="fill" data-a="are not|aren't"> late. (negative)</span></li>
      <li><span class="n">6</span><span class="sen"><input class="fill" data-a="are"> you a student? (question)</span></li>
      <li><span class="n">7</span><span class="sen"><input class="fill" data-a="is"> she from Cairo? (question)</span></li>
      <li><span class="n">8</span><span class="sen"><input class="fill" data-a="is"> your teacher strict? (question)</span></li>
      <li><span class="n">9</span><span class="sen"><input class="fill" data-a="are"> they at college? (question)</span></li>
      <li><span class="n">10</span><span class="sen"><input class="fill" data-a="is"> it a big college? (question)</span></li>
    </ul>
    <div class="btnrow"><button type="button" class="btn solid" data-check="ex2">Check</button><span class="fb" id="ex2-fb"></span></div>
    <p class="note">Write <span class="latin">am not</span> or <span class="latin">I am not</span>; both are accepted.</p>
  </div>

  <div class="card" id="ex6">
    <h3>Exercise 3 · choose the correct sentence (8)</h3>
    <p class="note">Each group has one correct sentence.</p>
    <p><b>1</b></p>
    <div class="mcq" data-a="b"><label data-v="a"><input type="radio" name="c1" value="a">I student.</label><label data-v="b"><input type="radio" name="c1" value="b">I am a student.</label><label data-v="c"><input type="radio" name="c1" value="c">I am student.</label></div>
    <p style="margin-top:12px"><b>2</b></p>
    <div class="mcq" data-a="a"><label data-v="a"><input type="radio" name="c2" value="a">She is from Cairo.</label><label data-v="b"><input type="radio" name="c2" value="b">She from Cairo.</label><label data-v="c"><input type="radio" name="c2" value="c">She are from Cairo.</label></div>
    <p style="margin-top:12px"><b>3</b></p>
    <div class="mcq" data-a="c"><label data-v="a"><input type="radio" name="c3" value="a">They is here.</label><label data-v="b"><input type="radio" name="c3" value="b">They here.</label><label data-v="c"><input type="radio" name="c3" value="c">They are here.</label></div>
    <p style="margin-top:12px"><b>4</b></p>
    <div class="mcq" data-a="b"><label data-v="a"><input type="radio" name="c4" value="a">He not a teacher.</label><label data-v="b"><input type="radio" name="c4" value="b">He isn't a teacher.</label><label data-v="c"><input type="radio" name="c4" value="c">He don't a teacher.</label></div>
    <p style="margin-top:12px"><b>5</b></p>
    <div class="mcq" data-a="a"><label data-v="a"><input type="radio" name="c5" value="a">Are you a student?</label><label data-v="b"><input type="radio" name="c5" value="b">You are a student?</label><label data-v="c"><input type="radio" name="c5" value="c">Do you a student?</label></div>
    <p style="margin-top:12px"><b>6</b></p>
    <div class="mcq" data-a="c"><label data-v="a"><input type="radio" name="c6" value="a">My parents is from Giza.</label><label data-v="b"><input type="radio" name="c6" value="b">My parents from Giza.</label><label data-v="c"><input type="radio" name="c6" value="c">My parents are from Giza.</label></div>
    <p style="margin-top:12px"><b>7</b></p>
    <div class="mcq" data-a="b"><label data-v="a"><input type="radio" name="c7" value="a">I am nineteen years.</label><label data-v="b"><input type="radio" name="c7" value="b">I am nineteen years old.</label><label data-v="c"><input type="radio" name="c7" value="c">I have nineteen years.</label></div>
    <p style="margin-top:12px"><b>8</b></p>
    <div class="mcq" data-a="a"><label data-v="a"><input type="radio" name="c8" value="a">Is she your classmate?</label><label data-v="b"><input type="radio" name="c8" value="b">She is your classmate?</label><label data-v="c"><input type="radio" name="c8" value="c">Does she your classmate?</label></div>
    <div class="btnrow"><button type="button" class="btn solid" data-check="ex6">Check</button><span class="fb" id="ex6-fb"></span></div>
  </div>
</section>'''

    lesson = r'''
<section class="screen" id="s-lesson">
  <div class="card">
    <h3>Text · My first week at college</h3>
    <p class="note">Read the text once without a dictionary, then answer the questions under it.</p>
    <div class="text-en">
      <p>My name is Nour. I am nineteen years old. I am a student at a college in Giza. My hometown is a small town near Cairo, but my family and I live in Giza now.</p>
      <p>This is my first week. The college is big, and the classrooms are new. My classmate is Salma. She is friendly and she is very funny. Our teacher is Mr Adel. He is patient, and he is never rude. He says, "Please be on time."</p>
      <p>In the morning I am usually nervous, but I am not shy with people now. My first name is Nour, but my friends call me Noura. It is my nickname. In the photo on the wall you can see my class: twenty students, one big smile on every face.</p>
      <p>I am happy here. The work is hard, but the people are kind.</p>
    </div>
  </div>

  <div class="card" id="ex3">
    <h3>Questions on the text</h3>
    <p class="note">Choose the right answer.</p>
    <p><b>1 · How old is Nour?</b></p>
    <div class="mcq" data-a="b">
      <label data-v="a"><input type="radio" name="q1" value="a">Sixteen</label>
      <label data-v="b"><input type="radio" name="q1" value="b">Nineteen</label>
      <label data-v="c"><input type="radio" name="q1" value="c">Twenty</label>
    </div>
    <p style="margin-top:14px"><b>2 · Who is Salma?</b></p>
    <div class="mcq" data-a="a">
      <label data-v="a"><input type="radio" name="q2" value="a">Her classmate</label>
      <label data-v="b"><input type="radio" name="q2" value="b">The teacher</label>
      <label data-v="c"><input type="radio" name="q2" value="c">Her sister</label>
    </div>
    <p style="margin-top:14px"><b>3 · What is the teacher like?</b></p>
    <div class="mcq" data-a="c">
      <label data-v="a"><input type="radio" name="q3" value="a">Rude</label>
      <label data-v="b"><input type="radio" name="q3" value="b">Lazy</label>
      <label data-v="c"><input type="radio" name="q3" value="c">Patient</label>
    </div>
    <p style="margin-top:14px"><b>4 · What is her nickname?</b></p>
    <div class="mcq" data-a="b">
      <label data-v="a"><input type="radio" name="q4" value="a">Salma</label>
      <label data-v="b"><input type="radio" name="q4" value="b">Noura</label>
      <label data-v="c"><input type="radio" name="q4" value="c">Nour Hassan</label>
    </div>
    <div class="btnrow"><button type="button" class="btn solid" data-check="ex3">Check</button><span class="fb" id="ex3-fb"></span></div>
  </div>

  <div class="card">
    <h3>Conversation · Meeting someone for the first time</h3>
    <div class="dlg">
      <div class="line"><span class="who">Nour:</span><span>Hi, I'm Nour. What's your name?</span></div>
      <div class="line"><span class="who">Omar:</span><span>Hello Nour. My name is Omar. Nice to meet you.</span></div>
      <div class="line"><span class="who">Nour:</span><span>Nice to meet you too. Are you a student here?</span></div>
      <div class="line"><span class="who">Omar:</span><span>Yes, I am. This is my first week.</span></div>
      <div class="line"><span class="who">Nour:</span><span>Me too. Is the college big?</span></div>
      <div class="line"><span class="who">Omar:</span><span>It is very big. My class is on the second floor.</span></div>
      <div class="line"><span class="who">Nour:</span><span>Is your teacher strict?</span></div>
      <div class="line"><span class="who">Omar:</span><span>No, he isn't. He is patient. But he isn't happy when we are late.</span></div>
      <div class="line"><span class="who">Nour:</span><span>That's fair. Well, see you later, Omar.</span></div>
      <div class="line"><span class="who">Omar:</span><span>Take care, Nour. See you soon!</span></div>
    </div>
    <p class="note">These are all words from this week: <span class="latin">student · classmate · college · friendly · polite · patient · shy · nickname · take care · see you soon</span>.</p>
  </div>

  <div class="card" id="ex4">
    <h3>Complete the conversation</h3>
    <ul class="ex">
      <li><span class="n">1</span><span class="sen">Omar: Yes, I <input class="fill" data-a="am">. This is my first week.</span></li>
      <li><span class="n">2</span><span class="sen">Nour: <input class="fill" data-a="is"> the college big?</span></li>
      <li><span class="n">3</span><span class="sen">Omar: No, he <input class="fill" data-a="isn't|is not">. He is patient.</span></li>
    </ul>
    <div class="btnrow"><button type="button" class="btn solid" data-check="ex4">Check</button><span class="fb" id="ex4-fb"></span></div>
  </div>
</section>'''

    skills = r'''
<section class="screen skills" id="s-skills">
  <div class="card">
    <h3><span class="badge">Listening</span> Listen to the lesson for this week</h3>
    <p>The ELLLO lesson this week is about <span class="latin">the verb be</span>. Listen twice: once without looking at the words, once while you read.</p>
    <div class="btnrow">
      <button type="button" class="mini solid" data-src="https://www.elllo.org/english/grammar/L1-01-AimeeTodd-Intros-BeVerb.htm" data-ext="https://www.elllo.org/english/grammar/L1-01-AimeeTodd-Intros-BeVerb.htm" data-title="ELLLO · Lesson 1">Open the lesson</button>
    </div>
    <p class="note">Then say out loud, from what you heard: <span class="latin">I am … · She is … · They are …</span></p>
  </div>

  <div class="card">
    <h3><span class="badge">Speaking</span> One minute about yourself</h3>
    <p>Record one full minute on your phone and cover these six things in order:</p>
    <ul class="checklist">
      <li>Your name: <span class="latin">My name is …</span></li>
      <li>Your age: <span class="latin">I am … years old.</span></li>
      <li>Where you are from: <span class="latin">I am from … / My hometown is …</span></li>
      <li>Your study: <span class="latin">I am a student at …</span></li>
      <li>Your character: <span class="latin">I am friendly, but I am a little shy.</span></li>
      <li>A friend of yours: <span class="latin">My friend is …</span></li>
    </ul>
    <p class="note">Record again and listen to yourself: if you forgot <span class="latin">am / is / are</span> in a sentence, say it again.</p>
  </div>

  <div class="card">
    <h3><span class="badge">Reading</span> The text out loud</h3>
    <p>Go back to "My first week at college" and read it out loud twice. The second time in a minute and a half.</p>
    <p class="note">Mark every word you stopped at, then look it up in YouGlish from the Words tab.</p>
    <div class="btnrow"><button type="button" class="btn" data-go="lesson">Open the text</button></div>
  </div>

  <div class="card">
    <h3><span class="badge">Writing</span> Five sentences about you</h3>
    <p>Write five sentences in your notebook, each one with <span class="latin">am / is / are</span>:</p>
    <ul class="checklist">
      <li><span class="latin">I am …</span></li>
      <li><span class="latin">My … is …</span></li>
      <li><span class="latin">I am not …</span></li>
      <li><span class="latin">My friend is …</span></li>
      <li>Question: <span class="latin">Are you …?</span></li>
    </ul>
    <p class="note">Before you close the notebook: every sentence starts with a capital letter and ends with a full stop.</p>
  </div>
</section>'''

    phonics = r'''
<section class="screen" id="s-phonics">
  <div class="card hero">
    <h3>Phonics this week · 3 sounds</h3>
    <p>Every week: 3 sounds from the unit words. Listen to the word in YouGlish and repeat it 3 times out loud.</p>
  </div>

  <div class="card">
    <h3>1 · the sound <span class="latin">/eɪ/</span></h3>
    <p>Like "ay" said long. Your lips open a little.</p>
    <div class="snd"><span class="ip">/eɪ/</span><span class="ex">name · later · grey · birthday</span></div>
    <div class="btnrow">
      <button type="button" class="mini" data-src="https://youglish.com/pronounce/name/english/all/emb=1&e_id=yg1&e_comp=9&e_h=-1&e_notif_h=1&e_cur_w=340" data-ext="https://youglish.com/pronounce/name/english/us?" data-title="name">name</button>
      <button type="button" class="mini" data-src="https://youglish.com/pronounce/later/english/all/emb=1&e_id=yg1&e_comp=9&e_h=-1&e_notif_h=1&e_cur_w=340" data-ext="https://youglish.com/pronounce/later/english/us?" data-title="later">later</button>
      <button type="button" class="mini" data-src="https://youglish.com/pronounce/grey/english/all/emb=1&e_id=yg1&e_comp=9&e_h=-1&e_notif_h=1&e_cur_w=340" data-ext="https://youglish.com/pronounce/grey/english/us?" data-title="grey">grey</button>
      <button type="button" class="mini" data-src="https://youglish.com/pronounce/birthday/english/all/emb=1&e_id=yg1&e_comp=9&e_h=-1&e_notif_h=1&e_cur_w=340" data-ext="https://youglish.com/pronounce/birthday/english/us?" data-title="birthday">birthday</button>
    </div>
  </div>

  <div class="card">
    <h3>2 · the sound <span class="latin">/e/</span></h3>
    <p>Like a short, quick "e", without stretching it.</p>
    <div class="snd"><span class="ip">/e/</span><span class="ex">dress · friend · welcome · address</span></div>
    <div class="btnrow">
      <button type="button" class="mini" data-src="https://youglish.com/pronounce/dress/english/all/emb=1&e_id=yg1&e_comp=9&e_h=-1&e_notif_h=1&e_cur_w=340" data-ext="https://youglish.com/pronounce/dress/english/us?" data-title="dress">dress</button>
      <button type="button" class="mini" data-src="https://youglish.com/pronounce/friend/english/all/emb=1&e_id=yg1&e_comp=9&e_h=-1&e_notif_h=1&e_cur_w=340" data-ext="https://youglish.com/pronounce/friend/english/us?" data-title="friend">friend</button>
      <button type="button" class="mini" data-src="https://youglish.com/pronounce/welcome/english/all/emb=1&e_id=yg1&e_comp=9&e_h=-1&e_notif_h=1&e_cur_w=340" data-ext="https://youglish.com/pronounce/welcome/english/us?" data-title="welcome">welcome</button>
      <button type="button" class="mini" data-src="https://youglish.com/pronounce/address/english/all/emb=1&e_id=yg1&e_comp=9&e_h=-1&e_notif_h=1&e_cur_w=340" data-ext="https://youglish.com/pronounce/address/english/us?" data-title="address">address</button>
    </div>
    <div class="rule"><b>The difference:</b> <span class="latin">name /eɪ/</span> is long, and <span class="latin">men /e/</span> is short. Train your ear on both, one after the other.</div>
    <div class="pair"><span>pen</span><span>pain</span><span>wet</span><span>wait</span><span>men</span><span>main</span></div>
  </div>

  <div class="card">
    <h3>3 · the sound <span class="latin">/əʊ/</span></h3>
    <p>Like "oh", but do not close your lips at the end.</p>
    <div class="snd"><span class="ip">/əʊ/</span><span class="ex">photo · old · hometown</span></div>
    <div class="btnrow">
      <button type="button" class="mini" data-src="https://youglish.com/pronounce/photo/english/all/emb=1&e_id=yg1&e_comp=9&e_h=-1&e_notif_h=1&e_cur_w=340" data-ext="https://youglish.com/pronounce/photo/english/us?" data-title="photo">photo</button>
      <button type="button" class="mini" data-src="https://youglish.com/pronounce/old/english/all/emb=1&e_id=yg1&e_comp=9&e_h=-1&e_notif_h=1&e_cur_w=340" data-ext="https://youglish.com/pronounce/old/english/us?" data-title="old">old</button>
      <button type="button" class="mini" data-src="https://youglish.com/pronounce/hometown/english/all/emb=1&e_id=yg1&e_comp=9&e_h=-1&e_notif_h=1&e_cur_w=340" data-ext="https://youglish.com/pronounce/hometown/english/us?" data-title="hometown">hometown</button>
    </div>
  </div>

  <div class="card" id="ex5">
    <h3>Train your ear</h3>
    <p><b>1 · Which word has <span class="latin">/eɪ/</span>?</b></p>
    <div class="mcq" data-a="b">
      <label data-v="a"><input type="radio" name="p1" value="a">dress</label>
      <label data-v="b"><input type="radio" name="p1" value="b">name</label>
      <label data-v="c"><input type="radio" name="p1" value="c">photo</label>
    </div>
    <p style="margin-top:14px"><b>2 · Which word has <span class="latin">/əʊ/</span>?</b></p>
    <div class="mcq" data-a="c">
      <label data-v="a"><input type="radio" name="p2" value="a">friend</label>
      <label data-v="b"><input type="radio" name="p2" value="b">grey</label>
      <label data-v="c"><input type="radio" name="p2" value="c">old</label>
    </div>
    <p style="margin-top:14px"><b>3 · Which word has <span class="latin">/e/</span>?</b></p>
    <div class="mcq" data-a="a">
      <label data-v="a"><input type="radio" name="p3" value="a">welcome</label>
      <label data-v="b"><input type="radio" name="p3" value="b">later</label>
      <label data-v="c"><input type="radio" name="p3" value="c">hometown</label>
    </div>
    <div class="btnrow"><button type="button" class="btn solid" data-check="ex5">Check</button><span class="fb" id="ex5-fb"></span></div>
  </div>
</section>'''

    g = [x for x in VPLAN['grammar'] if x['w'] == 1][0]
    grammar = (grammar.replace('__GLEVEL__', 'Level: ' + g['level'] + ' · ' + g['why'])
                      .replace('__GID__', g['id']).replace('__GTITLE__', g['title'].replace('"', '&quot;')))
    page = '''<!doctype html>
<html lang="ar" dir="rtl">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<meta name="theme-color" content="#FBF4E4">
<title>Unit 1 · English</title>
<link rel="icon" href="data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 64 64'%3E%3Crect width='64' height='64' rx='14' fill='%23FBF4E4'/%3E%3Ctext x='32' y='44' font-family='Tahoma,Arial' font-size='34' font-weight='bold' fill='%23B58B34' text-anchor='middle'%3E%D8%A5%3C/text%3E%3C/svg%3E">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=El+Messiri:wght@400;500;600;700&family=Inter:wght@400;500;600&display=swap" rel="stylesheet">
<style>{{CSS}}</style>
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
      <h1 class="brand">Unit 1<small class="latin">The verb be</small></h1>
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
{{GRAMMAR}}
<section class="screen" id="s-words">
  <div class="card hero">
    <h3>Words this week · 100 words</h3>
    <p>20 words a day for five days. Every word has a ready sentence; press Say it to hear the word in real videos.</p>
  </div>
  {{WORDS}}
</section>
{{LESSON}}
{{SKILLS}}
{{PHONICS}}

<section class="screen" id="s-exam">
  <div class="card hero">
    <h3>Unit test 1</h3>
    <p>12 questions on grammar, words, the text and phonics. Answer, then press Check to see your score.</p>
    <p class="note" id="exam-best"></p>
  </div>
  <div id="exam-box"></div>
  <div class="card">
    <div class="btnrow"><button type="button" class="btn solid" id="exam-go">Check the test</button><span class="fb" id="exam-fb"></span></div>
    <div id="exam-review"></div>
  </div>
</section>
</main>
<script>{{JS}}</script>
<script>if("serviceWorker" in navigator)navigator.serviceWorker.register("../../sw.js").catch(function(){});</script></body>
</html>'''
    for k, v in (('{{CSS}}', CSS), ('{{GRAMMAR}}', grammar), ('{{WORDS}}', words_section()),
                 ('{{LESSON}}', lesson), ('{{SKILLS}}', skills), ('{{PHONICS}}', phonics), ('{{JS}}', JS)):
        page = page.replace(k, v)

    out = os.path.join(ROOT, 'weeks', 'w1')
    os.makedirs(out, exist_ok=True)
    open(os.path.join(out, 'index.html'), 'w', encoding='utf-8').write(page)
    print('wrote', os.path.join(out, 'index.html'), len(page))

if __name__ == '__main__':
    build_week1()
