const UNIT_UI_TEXT={'‹ Home':'‹ الرئيسية','Grammar':'القواعد','Words':'الكلمات','Explanation':'الشرح','Exercise':'التدريبات','Lesson':'الدرس','Skills':'المهارات','Phonics':'الأصوات','Unit test':'اختبار الوحدة','Say it':'اسمعي النطق','Words this week · 100 words':'كلمات هذا الأسبوع · ١٠٠ كلمة','20 words a day for five days. Every word has a ready sentence; press Say it to hear the word in real videos.':'٢٠ كلمة يوميًا لمدة خمسة أيام. لكل كلمة جملة جاهزة.','20 words a day for five days. Every word comes with a ready sentence, and new words are marked.':'٢٠ كلمة يوميًا لمدة خمسة أيام. لكل كلمة جملة جاهزة والكلمات الجديدة محددة.','Check the test':'تحققي من الاختبار','Open in tab':'افتحي في صفحة جديدة'};
const uiToggle=document.getElementById('ui-lang-toggle');
let uiLang=localStorage.getItem('english-ui-language')==='ar'?'ar':'en';
function applyUnitUI(){
 document.documentElement.lang=uiLang==='ar'?'ar':'en';
 document.querySelector('header').dir=uiLang==='ar'?'rtl':'ltr';
 document.querySelector('main').dir='ltr';
 if(uiToggle){uiToggle.textContent=uiLang==='ar'?'English':'العربية';uiToggle.setAttribute('aria-label',uiLang==='ar'?'Switch interface language':'تغيير لغة الواجهة');}
 const walker=document.createTreeWalker(document.body,NodeFilter.SHOW_TEXT);let node;
 while((node=walker.nextNode())){
  if(node.parentElement&&node.parentElement.id==='ui-lang-toggle')continue;
  if(!Object.prototype.hasOwnProperty.call(node,'__uiOriginal'))node.__uiOriginal=node.nodeValue;
  const original=node.__uiOriginal,trimmed=original.trim(),translated=uiLang==='ar'?UNIT_UI_TEXT[trimmed]:null;
  if(translated){const i=original.indexOf(trimmed);node.nodeValue=original.slice(0,i)+translated+original.slice(i+trimmed.length);}else node.nodeValue=original;
 }
}
if(uiToggle)uiToggle.addEventListener('click',()=>{uiLang=uiLang==='ar'?'en':'ar';localStorage.setItem('english-ui-language',uiLang);applyUnitUI();});
applyUnitUI();
const tabs=document.querySelectorAll('nav button');
const screens=document.querySelectorAll('.screen');
function sectionFor(id){return ({grammar:'explanation',lesson:'exercise',skills:'exercise',phonics:'exercise'})[id]||id;}
function show(id){
  const target=sectionFor(id);
  screens.forEach(s=>s.classList.toggle('on',s.id==='s-'+target));
  tabs.forEach(b=>b.classList.toggle('on',b.dataset.s===target));
  window.scrollTo({top:0,behavior:'instant'});
}
tabs.forEach(b=>b.addEventListener('click',()=>show(b.dataset.s)));
document.querySelectorAll('.speak-word').forEach(function(b){
 if(!window.speechSynthesis || typeof SpeechSynthesisUtterance==='undefined'){b.hidden=true;return;}
 b.addEventListener('click',function(){const u=new SpeechSynthesisUtterance(b.dataset.word||'');u.lang='en-US';const voices=speechSynthesis.getVoices();const v=voices.find(x=>/^en-US$/i.test(x.lang))||voices.find(x=>/^en-GB$/i.test(x.lang));if(v){u.voice=v;u.lang=v.lang;}speechSynthesis.cancel();speechSynthesis.speak(u);});
});
const requested=new URLSearchParams(location.search).get('p')||'words';
const target=sectionFor(requested);
show(['words','explanation','exercise','exam'].includes(target)?target:'words');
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
/* ---------- unit exam ---------- */
(function(){
  const EXAM = window.EXAM || [];
  const PART_TAB={Grammar:'explanation',Words:'words',Lesson:'exercise',Phonics:'exercise'};
  const box=document.getElementById('exam-box');
  if(!box || !EXAM.length)return;
  box.innerHTML=EXAM.map((x,i)=>'<div class="card exam-q" data-i="'+i+'"><h3><span class="badge">'+(i+1)+'</span> '+x.p+'</h3>'+
    '<p class="latin" style="direction:ltr;text-align:left;font-size:15px;color:var(--ink)">'+x.q+'</p>'+
    '<div class="mcq">'+x.o.map((o,j)=>'<label data-v="'+j+'"><input type="radio" name="e'+i+'" value="'+j+'">'+
    '<span class="'+([...o].some(c=>c>='A'&&c<='z')?'latin':'')+'">'+o+'</span></label>').join('')+'</div></div>').join('');
  const bestKey='w'+window.UNIT_N+'_exam_best';
  const bestEl=document.getElementById('exam-best');
  const showBest=()=>{const b=localStorage.getItem(bestKey);if(b&&bestEl)bestEl.textContent='Your best score so far: '+b+' of '+EXAM.length;};
  showBest();
  const goBtn=document.getElementById('exam-go');
  if(!goBtn)return;
  goBtn.addEventListener('click',()=>{
    let ok=0;const wrong=[];
    EXAM.forEach((x,i)=>{
      const q=box.querySelector('.exam-q[data-i="'+i+'"]');
      const pick=q.querySelector('input:checked');
      q.querySelectorAll('label').forEach(l=>l.classList.remove('ok','no'));
      const right=q.querySelector('.mcq label[data-v="'+x.a+'"]');
      if(right)right.classList.add('ok');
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
