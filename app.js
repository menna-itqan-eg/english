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

const TABS = [['today','Start here'],['plan','Plan'],['levels','Levels'],['video','Video'],['extras','Podcasts'],['site','Sites'],['book','Units & words']];
const UI_TEXT = {"Start here":"ابدئي من هنا",
"Plan":"الخطة",
"Levels":"المستويات",
"Video":"الفيديو",
"Podcasts":"البودكاست",
"Sites":"المواقع",
"Units & words":"الوحدات والكلمات",
"CEFR levels":"مستويات CEFR",
"Course blocks between CEFR levels":"مجموعات المنهج بين مستويات CEFR",
"Block status":"حالة المجموعات",
"Units · 16":"الوحدات · ١٦",
"Word book · 80 days":"قاموس الكلمات · ٨٠ يومًا",
"Practice sites":"مواقع للتدريب",
"Podcasts by level":"البودكاست حسب المستوى",
"Units at this level":"الوحدات في هذا المستوى",
"Unit quiz scores · best score so far":"درجات اختبارات الوحدات · أفضل نتيجة",
"Open unit":"افتحي الوحدة",
"Daily video":"فيديو اليوم",
"Open on YouTube":"افتحي على يوتيوب",
"Words":"الكلمات",
"Grammar":"القواعد",
"Done":"تم",
"Reset progress":"إعادة ضبط التقدم",
"tasks left":"مهام متبقية",
"Tasks for today":"مهام اليوم",
"First thing to do":"أول مهمة اليوم",
"Plan not started":"لم تبدأ الخطة بعد",
"Rest day · no tasks today":"يوم راحة · لا توجد مهام اليوم",
"all done for today":"انتهت مهام اليوم",
"Nothing left. The screen is empty.":"لا توجد مهام متبقية.",
"Week word review":"مراجعة كلمات الأسبوع",
"Daily Easy English video · shadowing":"فيديو Easy English يوميًا · ترديد",
"Speaking out loud":"التحدث بصوت عالٍ",
"Your recording":"تسجيلك",
"Script and check":"اكتبي وراجعي",
"Questions out loud":"أسئلة بصوت عالٍ",
"Words for today":"كلمات اليوم",
"Watch the day’s video, then repeat the hardest part aloud.":"شاهدي فيديو اليوم ثم كرري أصعب جزء بصوت عالٍ.",
"Open in tab":"افتحي في صفحة جديدة",
"Unit quiz":"اختبار الوحدة",
"Plan completion":"إنجاز الخطة","Open the unit":"افتحي الوحدة","Year plan · A1 to C1":"الخطة السنوية · A1 إلى C1","Word in a story":"كلمة في قصة","From the minute you stopped at.":"كمّلي من الدقيقة التي توقفتِ عندها.","Watch the week’s clip and repeat aloud. Review the hardest part for 5 min.":"شاهدي مقطع الأسبوع وكرريه بصوت عالٍ، ثم راجعي أصعب جزء ٥ دقائق.","5 words from the story, each one in YouGlish.":"اختاري ٥ كلمات من القصة وابحثي عن كل واحدة.","5 sentences in your notebook, read them out loud.":"اكتبي ٥ جمل في دفترك واقرئيها بصوت عالٍ.","5 questions, record your answers.":"اكتبي ٥ أسئلة وسجّلي إجاباتك.","and that is today":"وهذه مهام اليوم","All the words for today":"كل كلمات اليوم","New":"جديدة","Review":"مراجعة","Topic":"الموضوع","Today’s tasks":"مهام اليوم","Week review":"مراجعة الأسبوع","Rest · no tasks":"راحة · لا توجد مهام","English · 10 Jan to 1 May 2027 · Fridays off":"الإنجليزي · ١٠ يناير إلى ١ مايو ٢٠٢٧ · الجمعة إجازة","Sun":"الأحد","Mon":"الاثنين","Tue":"الثلاثاء","Wed":"الأربعاء","Thu":"الخميس","Fri":"الجمعة","Sat":"السبت"};
const uiToggle = document.getElementById('ui-lang-toggle');
let uiLang = localStorage.getItem('english-ui-language') === 'ar' ? 'ar' : 'en';
function applyUILanguage() {
  document.documentElement.lang = uiLang === 'ar' ? 'ar' : 'en';
  tabsEl.dir = uiLang === 'ar' ? 'rtl' : 'ltr';
  if (uiToggle) { uiToggle.textContent = uiLang === 'ar' ? 'English' : 'العربية'; uiToggle.setAttribute('aria-label', uiLang === 'ar' ? 'Switch interface language' : 'تغيير لغة الواجهة'); }
  const walker = document.createTreeWalker(document.body, NodeFilter.SHOW_TEXT);
  let node;
  while ((node = walker.nextNode())) {
    if (node.parentElement && node.parentElement.id === 'ui-lang-toggle') continue;
    if (!Object.prototype.hasOwnProperty.call(node, '__uiOriginal')) node.__uiOriginal = node.nodeValue;
    const original = node.__uiOriginal, trimmed = original.trim();
    let translated = uiLang === 'ar' ? UI_TEXT[trimmed] : null;
    if (uiLang === 'ar' && !translated) {
      const n = trimmed.match(/^Unit (\d+)$/);
      const words = trimmed.match(/^Words for today · (\d+)$/);
      const day = trimmed.match(/^Day (\d+) of (\d+)$/);
      const pct = trimmed.match(/^([0-9\u0660-\u0669]+)% of the year$/);
      const prePlan = trimmed.match(/^Plan not started · ([0-9\u0660-\u0669]+) days to go$/);
      const startsOn = trimmed.match(/^Starts ([0-9\u0660-\u0669]+) (Jan|Feb|Mar|Apr|May|Jun|Jul|Aug|Sep|Oct|Nov|Dec)$/);
      const dayOf = trimmed.match(/^Day ([0-9\u0660-\u0669]+) of ([0-9\u0660-\u0669]+)$/);
      const dateYear = trimmed.match(/^(Sun|Mon|Tue|Wed|Thu|Fri|Sat) · ([0-9\u0660-\u0669]+) (Jan|Feb|Mar|Apr|May|Jun|Jul|Aug|Sep|Oct|Nov|Dec) ([0-9\u0660-\u0669]{4})$/);
      const date = trimmed.match(/^(Sun|Mon|Tue|Wed|Thu|Fri|Sat) · (\d+) (Jan|Feb|Mar|Apr|May|Jun|Jul|Aug|Sep|Oct|Nov|Dec)$/);
      const today = trimmed.match(/^(Sun|Mon|Tue|Wed|Thu|Fri|Sat) (\d+) (Jan|Feb|Mar|Apr|May|Jun|Jul|Aug|Sep|Oct|Nov|Dec) · day (\d+) of (\d+)$/i);
      const month = {Jan:'يناير',Feb:'فبراير',Mar:'مارس',Apr:'أبريل',May:'مايو',Jun:'يونيو',Jul:'يوليو',Aug:'أغسطس',Sep:'سبتمبر',Oct:'أكتوبر',Nov:'نوفمبر',Dec:'ديسمبر'};
      const nums = x => String(x).replace(/[0-9]/g,c=>'٠١٢٣٤٥٦٧٨٩'[+c]);
      if (n) translated = 'الوحدة ' + nums(n[1]);
      else if (words) translated = 'كلمات اليوم · ' + nums(words[1]);
      else if (day) translated = 'اليوم ' + nums(day[1]) + ' من ' + nums(day[2]);
      else if (pct) translated = nums(pct[1]) + '٪ من السنة';
      else if (prePlan) translated = 'لم تبدأ الخطة بعد · باقي ' + nums(prePlan[1]) + ' يوم';
      else if (startsOn) translated = 'تبدأ ' + nums(startsOn[1]) + ' ' + month[startsOn[2]];
      else if (dayOf) translated = 'اليوم ' + dayOf[1] + ' من ' + dayOf[2];
      else if (dateYear) translated = UI_TEXT[dateYear[1]] + ' · ' + nums(dateYear[2]) + ' ' + month[dateYear[3]] + ' ' + nums(dateYear[4]);
      else if (date) translated = UI_TEXT[date[1]] + ' · ' + nums(date[2]) + ' ' + month[date[3]];
      else if (today) translated = UI_TEXT[today[1]] + ' ' + nums(today[2]) + ' ' + month[today[3]] + ' · اليوم ' + nums(today[4]) + ' من ' + nums(today[5]);
      else if (trimmed.startsWith('Questions · ')) translated = 'أسئلة · ' + trimmed.slice(12);
      else if (/^Open Units at (A1|A2|B1|B2)(?: · .*)?$/.test(trimmed)) translated = 'افتحي وحدات ' + trimmed.match(/^Open Units at (A1|A2|B1|B2)/)[1];
    }
    if (translated) {
      const i = original.indexOf(trimmed);
      node.nodeValue = original.slice(0,i) + translated + original.slice(i+trimmed.length);
      if (node.parentElement && !node.parentElement.hasAttribute('data-ui-original-dir')) node.parentElement.setAttribute('data-ui-original-dir',node.parentElement.getAttribute('dir') || '');
      if (node.parentElement) node.parentElement.dir = 'rtl';
    } else {
      node.nodeValue = original;
      if (node.parentElement && node.parentElement.hasAttribute('data-ui-original-dir')) {
        const oldDir = node.parentElement.getAttribute('data-ui-original-dir');
        if (oldDir) node.parentElement.setAttribute('dir',oldDir); else node.parentElement.removeAttribute('dir');
      }
    }
  }
}
if (uiToggle) uiToggle.addEventListener('click', () => { uiLang = uiLang === 'ar' ? 'en' : 'ar'; localStorage.setItem('english-ui-language', uiLang); applyUILanguage(); });

const tabsEl = document.getElementById('tabs');
tabsEl.innerHTML = TABS.map(([id,label]) => '<button type="button" data-s="'+id+'">'+label+'</button>').join('');
function show(id, anchor){
  document.querySelectorAll('.screen').forEach(el => el.classList.toggle('on', el.id === 's-' + id));
  tabsEl.querySelectorAll('button').forEach(b => b.classList.toggle('on', b.dataset.s === id));
  window.scrollTo({top:0,behavior:'instant'});
  if (anchor) requestAnimationFrame(() => {
    const target = document.getElementById(anchor);
    if (target) window.scrollTo({top:target.getBoundingClientRect().top + window.scrollY - document.querySelector('header').offsetHeight - 8,behavior:'instant'});
  });
}
tabsEl.querySelectorAll('button').forEach(b => b.addEventListener('click', () => show(b.dataset.s)));
applyUILanguage();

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
const READY = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16];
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
  applyUILanguage();
});
document.addEventListener('click', function (e) {
  const r = e.target.closest ? e.target.closest('#h2reset') : null;
  if (!r) return;
  if (!confirm('This deletes all saved progress on this device. Are you sure?')) return;
  try { Object.keys(localStorage).filter(k => k.indexOf('done:') === 0).forEach(k => localStorage.removeItem(k)); } catch (err) {}
  const host = document.getElementById('s-today');
  if (host) host.innerHTML = todayHTML();
  applyUILanguage();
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
  const more = '<nav class="h2more" aria-label="Site sections"><a href="?s=plan">Plan</a><a href="?s=levels">Levels</a><a href="?s=video">Video</a><a href="?s=extras">Podcasts</a><a href="?s=site">Sites</a><a href="?s=book">Units &amp; words</a></nav>';
  const foot = (dayN, total, words) => {
    const pct = TOTAL_TASKS ? Math.round(doneTotal() / TOTAL_TASKS * 100) : 0;
    return '<div class="h2foot"><span>' + ar(pct) + '% of the year</span>' +
      '<span class="h2bars">' + Array.from({length: 20}, (_, i) => '<i class="' + (i < Math.round(pct / 5) ? 'on' : '') + '"></i>').join('') + '</span>' +
      '<span>Day ' + ar(dayN) + ' of ' + ar(total) + '</span></div>' +
      '<div class="h2reset"><button type="button" id="h2reset">Reset progress</button></div>';
  };

  if (!info && midnight < START) {
    const left = Math.ceil((START - midnight) / 86400000);
    return '<div class="h2"><div class="h2date">' + DOW[midnight.getDay()] + ' · ' + ar(midnight.getDate()) + ' ' + MON[midnight.getMonth()] + ' ' + ar(midnight.getFullYear()) + '</div>' +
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
      '<div class="h2tn latin">' + nUnit.en + '</div>' +
      '<div class="h2lrow">' + linksHTML([{label:'Open the unit', href:'weeks/w' + nUnit.n + '/index.html', title:'Unit ' + ar(nUnit.n)}]) + '</div></div></div>' + more + foot(nextIdx, 96, 0) + '</div>';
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
    {id:'rev-shadow', t:'Daily Easy English video · shadowing', d:'30 min', n:'Watch the week’s clip and repeat aloud.', l:[{label:'Easy English', href:wk.easy, src:ytSrc(wk.easy), ext:ytWatch(wk.easy), title:'Easy English'}, {label:'ELLLO', href:wk.elllo, title:'ELLLO'}]},
    {id:'rev-speak', t:'Speaking out loud', d:'15 min', n:'Questions · ' + cap(wk.eslTopic), l:[{label:'Questions', href:wk.esl, title:'Questions · ' + cap(wk.eslTopic)}]},
    {id:'rev-rec', t:'Your recording', d:'10 min', n:'Listen to your week-1 recording, then the one from today, back to back.', l:[]}
  ] : [
    {id:'dalilk', t:'Dalilk English', d:'30 min', n:'From the minute you stopped at.', l:[{label:'Video', href:wk.dalilk, src:ytSrc(wk.dalilk), ext:ytWatch(wk.dalilk), title:'Dalilk English'}]},
    {id:'shadow', t:'Daily Easy English video · shadowing', d:'45 min', n:'Watch the week’s clip and repeat aloud. Review the hardest part for 5 min.', l:[{label:'Easy English', href:wk.easy, src:ytSrc(wk.easy), ext:ytWatch(wk.easy), title:'Easy English'}, {label:'ELLLO', href:wk.elllo, title:'ELLLO'}]},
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
      '<div class="h2lrow">' + linksHTML([{label:'Open the unit', href:'weeks/w' + u.n + '/index.html', title:'Unit ' + ar(u.n)}]) + '</div>' +
      '<div class="h2hero"><b>' + left.length + '</b><div><span>tasks left</span><em>' + (left.length ? 'and that is today' : 'all done for today') + '</em></div></div>' +
    '<div class="h2list">' + (leftRows || '<div class="h2empty">Nothing left. The screen is empty.</div>') + '</div>' +
    goneLine + wordsBlock + more + foot(info.idx, 96, info.review ? 0 : (info.wordDay * 20)) + '</div>';
}

const UNIT_CEFR = {
  1:['A1'],2:['A1'],3:['A1'],4:['A1'],5:['A2'],6:['A1','A2'],7:['A1'],8:['A1'],
  9:['A2','B1'],10:['A2','B1'],11:['A1'],12:['A2','B1'],13:['A1','A2'],14:['A2'],15:['B1'],16:['B1','B2']
};
const levelLabel = n => UNIT_CEFR[n].length > 1 ? UNIT_CEFR[n][0] + '–' + UNIT_CEFR[n][UNIT_CEFR[n].length-1] : UNIT_CEFR[n][0];
function planHTML() {
  const wkDone = Math.max(0, Math.min(16, Math.floor((now - START) / (7 * 86400000)) + 1));
  const rows = WEEKS.slice(0,16).map(w =>
    '<li><span class="num">' + ar(w.w) + '</span><span class="body"><b class="latin">' + w.unit.en + '</b>' +
    '<span class="note"><span class="pill latin">' + levelLabel(w.w) + '</span></span>' +
    '<span class="links">' + unit(w.w, 'Open unit') +
    site('ELLLO', w.elllo, 'ELLLO') + site(cap(w.eslTopic), w.esl, cap(w.eslTopic)) + '</span></span></li>').join('');
  return '<section class="card" id="phase1-block"><h4 class="group">Phase 1 · Units 1–16</h4>' +
    '<p class="sub">Each unit has its own CEFR range. Some units appear across more than one level.</p>' +
    '<ul class="rows">' + rows + '</ul>' + pLine('Units · ' + ar(wkDone) + ' of ' + ar(16), Math.round(wkDone / 16 * 100)) + '</section>' + examHTML();
}

const GV = [[1,"The verb be: am / is / are","Basic English Grammar: Using \"to be\" to describe your life","Level 1","The first rule, in simple English with examples from your own life.","-t1NyVAnOmc"],[2,"The present simple","Learn English Tenses: PRESENT SIMPLE","Level 1","The same rule, from the tense series that builds on itself.","Z19NAX_gWxI"],[3,"The present continuous","Learn English Tenses: PRESENT CONTINUOUS (PRESENT PROGRESSIVE)","Level 1","Right after the present simple, in the same series.","w04YVmJR4w4"],[4,"The past simple","Learn English Tenses: PAST SIMPLE","Level 2","The first past tense, in the same order as the series.","dmJrYbDjxQY"],[5,"The past continuous","Learn English Tenses: PAST CONTINUOUS","Level 2","Finishes the past and compares it with the past simple.","bTWa5M4UMO8"],[6,"Counting and quantity: some, any, much, many","“SOME” or “ANY”? It’s easy!","Level 2","The quantity rule in the same order as the unit, plus a FEW / LITTLE video for more.","7A9MFMk8Kzg"],[7,"Articles and demonstratives: a, the, this, that","English Grammar: When NOT to use an article – 9 rules","Level 2","Adam on articles: slow, clear speech with many examples.","azrYbrC-xXg"],[8,"Possession: my, mine, 's","“MY” or “MINE”? “YOUR” or “YOURS”? Possessive Pronouns & Adjectives","Level 2","The difference between the possessive adjective and pronoun, the same confusion as the unit.","ZyhKi0pRwEw"],[9,"Modals: can, must, have to, might","No more mistakes with MODALS! 3 Easy Rules","Level 3","General modal rules first, then a CAN / COULD video.","5Dq7lEw7CKM"],[10,"Giving advice: should, shouldn't, had better","How to use the modal SHOULD in English","Level 3","Starts with SHOULD because it is used most, then must / have to.","kD_DXOAaDQU"],[11,"Comparing: bigger, the biggest","Comparative & Superlative Adjectives in English: Complete Guide","Level 3","The full explanation of comparison and superlative in one video.","cpQbmdKkNFs"],[12,"The present perfect: I have done","Learn English Tenses: PRESENT PERFECT","Level 3","The hardest tense in this phase, after the simple tenses are solid.","vd0yESrQMs0"],[13,"The future: will and going to","Learn English Tenses: FUTURE – “will” or “going to”?","Level 4","Two future forms compared, one level above the last.","VX95vEL-OdU"],[14,"If and when: the first conditional","Mixed Verb Tenses in English: Conditionals and IF clauses","Level 3","Adam on conditionals: slow, clear, with everyday examples.","hk1AvFgOsSo"],[15,"The passive: it was built","Using PASSIVE in English to avoid responsibility","Level 3","Emma explains the passive with simple news examples.","nqSD7LB8HVY"],[16,"Review","Learn English Tenses: Review of ALL 12 TENSES in English","Review","A quick review of every tense you studied this year, and the best close to the plan.","aUJO_0phvbw"]];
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
  return '<section class="card"><h4 class="group">Dalilk English · daily video</h4>' +
    '<p class="sub">Watch the day’s video, then repeat the hardest part aloud.</p>' +
    '<div class="links">' + vid('Daily video', 'https://www.youtube.com/watch?v=nSrjNHK6slw', 'Dalilk English', true) +
    site('Channel', 'https://www.youtube.com/@dalilk4english', 'Dalilk English channel') + '</div></section>' +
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
    {name:'BBC 6 Minute English', range:['A2','B1'], id:'Xeo5bOP7PFc', title:'How to love winter (even if you hate it!) · 6 Minute English'},
    {name:'VOA Learning English', range:['A1','B1'], id:'hgYzNEivsk0', title:'Birds of prey, Einstein ring, Yellowstone, Superlatives'},
    {name:'ESL Pod', range:['A2','B2'], id:'ps-oHYO5S6o', title:'Daily English 124 · Asking for Clarification'},
    {name:'Culips', range:['B1','B2'], id:'wXn0SrrVEnQ', title:'Jeremy’s Trip to Korea · Simplified Speech 56'},
    {name:'All Ears English', range:['B1','C1'], id:'cUzrwdhQ0-E', title:'Worried, Nervous, or Anxious? What’s the Difference?'}
  ];
  const levels = ['A1','A2','B1','B2','C1'];
  const card = x => '<article class="podcast-episode"><div class="podcast-episode-meta"><b class="latin">' + x.name + '</b><span class="pill latin">' + x.range[0] + '–' + x.range[1] + '</span></div>' +
    '<button type="button" class="podcast-play" data-pod-id="' + x.id + '" data-pod-title="' + x.title.replace(/"/g,'&quot;') + '" aria-label="Play ' + x.title.replace(/"/g,'&quot;') + '"><img src="https://i.ytimg.com/vi/' + x.id + '/hqdefault.jpg" alt="" loading="lazy"><span class="podcast-play-icon">▶</span></button>' +
    '<div class="podcast-title latin">' + x.title + '</div><a class="note" href="https://www.youtube.com/watch?v=' + x.id + '" target="_blank" rel="noopener">Open on YouTube</a></article>';
  const sections = levels.map(level => {
    const matches = shows.filter(x => levels.indexOf(level) >= levels.indexOf(x.range[0]) && levels.indexOf(level) <= levels.indexOf(x.range[1]));
    return matches.length ? '<section class="card podcast-level"><h4 class="group">' + level + '</h4><div class="podcast-grid">' + matches.map(card).join('') + '</div></section>' : '';
  }).join('');
  return '<section class="card hero" id="podcast-section"><h3>Podcasts by level</h3><p class="sub">Choose an episode. It plays here; the same show can appear under each level in its range.</p></section>' + sections +
    '<section class="card" id="my-podcast" dir="rtl"><h4 class="group">برودكاستي</h4></section>';
}

const UNIT_CARDS = [
  [1, 'The verb be', 'Introductions and basic personal details', 'am / is / are · questions · negatives'],
  [2, 'The present simple', 'Daily routines and habits', 'verb forms · do / does · don’t / doesn’t'],
  [3, 'The present continuous', 'What is happening now', 'am / is / are + verb-ing · stative verbs'],
  [4, 'The past simple', 'Finished events and past dates', 'regular / irregular verbs · did / didn’t'],
  [5, 'The past continuous', 'Past scenes and interruptions', 'was / were + verb-ing · when / while'],
  [6, 'Counting and quantity', 'Shopping and amounts', 'some / any · much / many · few / little'],
  [7, 'Articles and demonstratives', 'Describing things near and far', 'a / an / the · this / that / these / those'],
  [8, 'Possession', 'Who owns everyday things', 'my / mine · possessive ’s'],
  [9, 'Modal verbs', 'Ability, permission, rules and possibility', 'can · must · have to · might'],
  [10, 'Giving advice', 'Suggesting what someone should do', 'should / shouldn’t · had better'],
  [11, 'Comparing', 'Comparing choices, people and places', 'comparatives · superlatives · irregular forms'],
  [12, 'The present perfect', 'Life experiences and situations that continue now', 'have / has + past participle · ever / never · for / since'],
  [13, 'The future', 'Plans, promises and decisions', 'will · be going to · future arrangements'],
  [14, 'If sentences', 'Plans that depend on conditions', 'first conditional · if / when / unless'],
  [15, 'The passive', 'Buildings, places and actions when the doer is less important', 'be + past participle · passive in different tenses'],
  [16, 'Relative clauses', 'Describing people and places in one sentence', 'who / which / that / where / whose']
];
function bookHTML() {
  const unitCards = UNIT_CARDS.map(([n, title, topic, grammar]) => {
    const href = unitHref(n);
    return '<a class="unit-card" href="' + href + '" data-src="' + href + '" data-ext="' + href + '" data-title="Unit ' + ar(n) + ' · ' + title + '">' +
      '<span class="unit-card-top"><span class="unit-card-number">Unit ' + ar(n) + '</span><span class="unit-card-stage latin">' + levelLabel(n) + '</span></span>' +
      '<span class="unit-card-title latin">' + title + '</span>' +
      '<span class="unit-card-detail"><b>Topic</b><span>' + topic + '</span></span>' +
      '<span class="unit-card-detail"><b>Grammar</b><span class="latin">' + grammar + '</span></span>' +
      '<span class="unit-card-open">Open unit <span aria-hidden="true">›</span></span></a>';
  }).join('');
  return '<section class="card"><h4 class="group">Units · 16</h4><p class="sub">Each unit shows its level range and grammar focus.</p><div class="unit-card-grid">' + unitCards + '</div></section>' +
    '<section class="card"><h4 class="group">Word book · 80 days</h4>' +
    '<p class="sub">20 words a day, 7 to 9 of them new. Today’s words show in the Today tab.</p>' +
    '<ul class="rows">' + DAYS.map(d => '<li><span class="num">' + ar(d.d) + '</span><span class="body"><b>' + d.topic + '</b>' +
      '<span class="note">' + ar(d.words.length) + ' words · week ' + ar(d.week) + '</span></span></li>').join('') + '</ul></section>';
}

const CEFR_LEVELS = [
  ['A1', 'Basic user', 'Can understand and use familiar everyday phrases, share simple personal details, and take part in a short exchange when the other person speaks clearly and helps.', '?s=plan&jump=phase1-block', 'Units at A1'],
  ['A2', 'Basic user', 'Can understand common phrases for familiar needs, exchange simple information, and describe their background and immediate surroundings.', '?s=plan&jump=phase1-block', 'Units at A2'],
  ['B1', 'Independent user', 'Can follow the main points on familiar topics, handle many travel situations, and describe experiences or plans in connected language.', '?s=plan&jump=phase1-block', 'Units at B1'],
  ['B2', 'Independent user', 'Can understand complex ideas on concrete and abstract topics, take part in fluent conversation, and explain a viewpoint with detail.', '#block2-status', 'Block 2 · 9 weeks', 'Under construction'],
  ['C1', 'Proficient user', 'Can understand demanding longer texts, communicate fluently for social, academic or work purposes, and write clearly about complex subjects.', '#block4-status', 'Block 4 · 9 weeks', 'Under construction'],
  ['C2', 'Proficient user', 'Can understand almost everything heard or read, combine information into a coherent account, and express subtle differences precisely.', '', '', 'No C2 block yet']
];
function levelsHTML() {
  const cefr = CEFR_LEVELS.map(([level, group, canDo, href, block, status]) =>
    '<article class="level-card"><div class="level-card-head"><span class="level-card-code latin">' + level + '</span><span class="level-card-group">' + group + '</span></div>' +
    '<p class="level-card-copy">' + canDo + '</p>' +
    (['A1','A2','B1','B2'].includes(level) ? '<div class="level-unit-links"><b>Units at this level</b><div>' + Object.keys(UNIT_CEFR).filter(n => UNIT_CEFR[n].includes(level)).map(n => '<a class="mini" href="weeks/w' + n + '/index.html">Unit ' + ar(n) + ' · ' + levelLabel(+n) + '</a>').join('') + '</div></div>' : '') +
    (href ? '<a class="btn level-card-link" href="' + href + '">Open ' + block + (status ? ' · ' + status : '') + ' <span aria-hidden="true">›</span></a>' : '<span class="level-card-status">' + (status || block) + '</span>') + '</article>').join('');
  const bridge = [
    ['B1+', 'Block 1 · Units 17–25', 'Under review', ''],
    ['B2+', 'Block 3 · 9 weeks', 'Under construction', '#block3-status']
  ].map(([level, block, status, href]) => '<article class="level-card level-card-bridge"><div class="level-card-head"><span class="level-card-code latin">' + level + '</span><span class="level-card-group">Course block · not a CEFR level</span></div>' +
    '<p class="level-card-copy">' + block + '</p>' +
    (href ? '<a class="btn level-card-link" href="' + href + '">Open ' + block + ' · ' + status + ' <span aria-hidden="true">›</span></a>' : '<span class="level-card-status">' + status + '</span>') + '</article>').join('');
  return '<section class="card hero"><h3>CEFR levels</h3><p class="sub">These “can do” descriptions summarize the CEFR level. They describe the framework, not a promise that this course already covers every level.</p><p class="note">Unit labels are a topic-based guide, not a universal standard; some topics span more than one level.</p></section>' +
    '<div class="level-card-grid">' + cefr + '</div>' +
    '<section class="card"><h4 class="group">Course blocks between CEFR levels</h4><p class="sub">B1+ and B2+ are course block labels here, not CEFR levels.</p><div class="level-card-grid bridge-grid">' + bridge + '</div></section>' +
    '<section class="card"><h4 class="group">Block status</h4><p class="sub">These are roadmap notes only, not published lessons.</p>' +
    '<div class="year-group-block" id="block2-status"><div class="year-group-head"><span>Block 2 <b class="latin">B2</b></span><span class="d">9 weeks</span><span class="level-card-status">Under construction</span></div><p class="note">Longer reading and writing, plus a 15-minute conversation with a speaking partner each week.</p></div>' +
    '<div class="year-group-block" id="block3-status"><div class="year-group-head"><span>Block 3 <b class="latin">B2+</b></span><span class="d">9 weeks</span><span class="level-card-status">Under construction</span></div><p class="note">Natural-speed listening, discussion, and pronunciation work on the hard phonics.</p></div>' +
    '<div class="year-group-block" id="block4-status"><div class="year-group-head"><span>Block 4 <b class="latin">C1</b></span><span class="d">9 weeks</span><span class="level-card-status">Under construction</span></div><p class="note">Two conversations a week, a short presentation, and a weekly recording.</p></div></section>' +
    '<section class="card level-source"><p class="note">CEFR summaries are paraphrased from the Council of Europe global scale.</p><a class="btn" href="https://www.coe.int/en/web/common-european-framework-reference-languages/table-1-cefr-3.3-common-reference-levels-global-scale" target="_blank" rel="noopener">Council of Europe · CEFR global scale</a></section>';
}
function examHTML() {
  const rows = WEEKS.slice(0,16).map(w => {
    let score = null;
    try {
      const saved = localStorage.getItem('w' + w.w + '_exam_best');
      if (saved !== null && /^\d+$/.test(saved)) score = parseInt(saved, 10);
    } catch (e) {}
    const result = score === null ? 'Not taken' : ar(score) + ' / ' + ar(12);
    return '<div class="exam"><span>Unit ' + ar(w.w) + ' · ' + w.unit.en + '</span><span class="d latin">' + result + '</span></div>';
  }).join('');
  return '<section class="card" id="unit-quiz-scores"><h4 class="group">Unit quiz scores · best score so far</h4>' + rows + '</section>';
}
document.getElementById('s-today').innerHTML = todayHTML();
  applyUILanguage();
document.getElementById('s-plan').innerHTML = planHTML();
document.getElementById('s-levels').innerHTML = levelsHTML();
document.getElementById('s-video').innerHTML = videoHTML() + '<section class="card">' + pLine('Videos · ' + ar(Math.min(16, seenCount('seen:yt:'))) + ' of ' + ar(16), Math.round(Math.min(16, seenCount('seen:yt:')) / 16 * 100)) + '</section>';

const YW = [{"n":1,"start":"2027-01-10","end":"2027-01-16","days":[{"name":"Sun","date":"2027-01-10","rest":false,"review":false},{"name":"Mon","date":"2027-01-11","rest":false,"review":false},{"name":"Tue","date":"2027-01-12","rest":false,"review":false},{"name":"Wed","date":"2027-01-13","rest":false,"review":false},{"name":"Thu","date":"2027-01-14","rest":false,"review":false},{"name":"Fri","date":"2027-01-15","rest":true,"review":false},{"name":"Sat","date":"2027-01-16","rest":false,"review":true}],"unit":"The verb be: am / is / are","phase":1,"group":""},{"n":2,"start":"2027-01-17","end":"2027-01-23","days":[{"name":"Sun","date":"2027-01-17","rest":false,"review":false},{"name":"Mon","date":"2027-01-18","rest":false,"review":false},{"name":"Tue","date":"2027-01-19","rest":false,"review":false},{"name":"Wed","date":"2027-01-20","rest":false,"review":false},{"name":"Thu","date":"2027-01-21","rest":false,"review":false},{"name":"Fri","date":"2027-01-22","rest":true,"review":false},{"name":"Sat","date":"2027-01-23","rest":false,"review":true}],"unit":"The present simple: I work, she works","phase":1,"group":""},{"n":3,"start":"2027-01-24","end":"2027-01-30","days":[{"name":"Sun","date":"2027-01-24","rest":false,"review":false},{"name":"Mon","date":"2027-01-25","rest":false,"review":false},{"name":"Tue","date":"2027-01-26","rest":false,"review":false},{"name":"Wed","date":"2027-01-27","rest":false,"review":false},{"name":"Thu","date":"2027-01-28","rest":false,"review":false},{"name":"Fri","date":"2027-01-29","rest":true,"review":false},{"name":"Sat","date":"2027-01-30","rest":false,"review":true}],"unit":"The present continuous: I am working","phase":1,"group":""},{"n":4,"start":"2027-01-31","end":"2027-02-06","days":[{"name":"Sun","date":"2027-01-31","rest":false,"review":false},{"name":"Mon","date":"2027-02-01","rest":false,"review":false},{"name":"Tue","date":"2027-02-02","rest":false,"review":false},{"name":"Wed","date":"2027-02-03","rest":false,"review":false},{"name":"Thu","date":"2027-02-04","rest":false,"review":false},{"name":"Fri","date":"2027-02-05","rest":true,"review":false},{"name":"Sat","date":"2027-02-06","rest":false,"review":true}],"unit":"The past simple: I worked, I went","phase":1,"group":""},{"n":5,"start":"2027-02-07","end":"2027-02-13","days":[{"name":"Sun","date":"2027-02-07","rest":false,"review":false},{"name":"Mon","date":"2027-02-08","rest":false,"review":false},{"name":"Tue","date":"2027-02-09","rest":false,"review":false},{"name":"Wed","date":"2027-02-10","rest":false,"review":false},{"name":"Thu","date":"2027-02-11","rest":false,"review":false},{"name":"Fri","date":"2027-02-12","rest":true,"review":false},{"name":"Sat","date":"2027-02-13","rest":false,"review":true}],"unit":"The past continuous: I was working","phase":1,"group":""},{"n":6,"start":"2027-02-14","end":"2027-02-20","days":[{"name":"Sun","date":"2027-02-14","rest":false,"review":false},{"name":"Mon","date":"2027-02-15","rest":false,"review":false},{"name":"Tue","date":"2027-02-16","rest":false,"review":false},{"name":"Wed","date":"2027-02-17","rest":false,"review":false},{"name":"Thu","date":"2027-02-18","rest":false,"review":false},{"name":"Fri","date":"2027-02-19","rest":true,"review":false},{"name":"Sat","date":"2027-02-20","rest":false,"review":true}],"unit":"Counting and quantity: some, any, much, many","phase":1,"group":""},{"n":7,"start":"2027-02-21","end":"2027-02-27","days":[{"name":"Sun","date":"2027-02-21","rest":false,"review":false},{"name":"Mon","date":"2027-02-22","rest":false,"review":false},{"name":"Tue","date":"2027-02-23","rest":false,"review":false},{"name":"Wed","date":"2027-02-24","rest":false,"review":false},{"name":"Thu","date":"2027-02-25","rest":false,"review":false},{"name":"Fri","date":"2027-02-26","rest":true,"review":false},{"name":"Sat","date":"2027-02-27","rest":false,"review":true}],"unit":"Articles and demonstratives: a, the, this, that","phase":1,"group":""},{"n":8,"start":"2027-02-28","end":"2027-03-06","days":[{"name":"Sun","date":"2027-02-28","rest":false,"review":false},{"name":"Mon","date":"2027-03-01","rest":false,"review":false},{"name":"Tue","date":"2027-03-02","rest":false,"review":false},{"name":"Wed","date":"2027-03-03","rest":false,"review":false},{"name":"Thu","date":"2027-03-04","rest":false,"review":false},{"name":"Fri","date":"2027-03-05","rest":true,"review":false},{"name":"Sat","date":"2027-03-06","rest":false,"review":true}],"unit":"Possession: my, mine, 's","phase":1,"group":""},{"n":9,"start":"2027-03-07","end":"2027-03-13","days":[{"name":"Sun","date":"2027-03-07","rest":false,"review":false},{"name":"Mon","date":"2027-03-08","rest":false,"review":false},{"name":"Tue","date":"2027-03-09","rest":false,"review":false},{"name":"Wed","date":"2027-03-10","rest":false,"review":false},{"name":"Thu","date":"2027-03-11","rest":false,"review":false},{"name":"Fri","date":"2027-03-12","rest":true,"review":false},{"name":"Sat","date":"2027-03-13","rest":false,"review":true}],"unit":"Modals: can, must, have to, might","phase":1,"group":""},{"n":10,"start":"2027-03-14","end":"2027-03-20","days":[{"name":"Sun","date":"2027-03-14","rest":false,"review":false},{"name":"Mon","date":"2027-03-15","rest":false,"review":false},{"name":"Tue","date":"2027-03-16","rest":false,"review":false},{"name":"Wed","date":"2027-03-17","rest":false,"review":false},{"name":"Thu","date":"2027-03-18","rest":false,"review":false},{"name":"Fri","date":"2027-03-19","rest":true,"review":false},{"name":"Sat","date":"2027-03-20","rest":false,"review":true}],"unit":"Giving advice: should, shouldn't, had better","phase":1,"group":""},{"n":11,"start":"2027-03-21","end":"2027-03-27","days":[{"name":"Sun","date":"2027-03-21","rest":false,"review":false},{"name":"Mon","date":"2027-03-22","rest":false,"review":false},{"name":"Tue","date":"2027-03-23","rest":false,"review":false},{"name":"Wed","date":"2027-03-24","rest":false,"review":false},{"name":"Thu","date":"2027-03-25","rest":false,"review":false},{"name":"Fri","date":"2027-03-26","rest":true,"review":false},{"name":"Sat","date":"2027-03-27","rest":false,"review":true}],"unit":"Comparing: bigger, the biggest","phase":1,"group":""},{"n":12,"start":"2027-03-28","end":"2027-04-03","days":[{"name":"Sun","date":"2027-03-28","rest":false,"review":false},{"name":"Mon","date":"2027-03-29","rest":false,"review":false},{"name":"Tue","date":"2027-03-30","rest":false,"review":false},{"name":"Wed","date":"2027-03-31","rest":false,"review":false},{"name":"Thu","date":"2027-04-01","rest":false,"review":false},{"name":"Fri","date":"2027-04-02","rest":true,"review":false},{"name":"Sat","date":"2027-04-03","rest":false,"review":true}],"unit":"The present perfect: I have done","phase":1,"group":""},{"n":13,"start":"2027-04-04","end":"2027-04-10","days":[{"name":"Sun","date":"2027-04-04","rest":false,"review":false},{"name":"Mon","date":"2027-04-05","rest":false,"review":false},{"name":"Tue","date":"2027-04-06","rest":false,"review":false},{"name":"Wed","date":"2027-04-07","rest":false,"review":false},{"name":"Thu","date":"2027-04-08","rest":false,"review":false},{"name":"Fri","date":"2027-04-09","rest":true,"review":false},{"name":"Sat","date":"2027-04-10","rest":false,"review":true}],"unit":"The future: will and going to","phase":1,"group":""},{"n":14,"start":"2027-04-11","end":"2027-04-17","days":[{"name":"Sun","date":"2027-04-11","rest":false,"review":false},{"name":"Mon","date":"2027-04-12","rest":false,"review":false},{"name":"Tue","date":"2027-04-13","rest":false,"review":false},{"name":"Wed","date":"2027-04-14","rest":false,"review":false},{"name":"Thu","date":"2027-04-15","rest":false,"review":false},{"name":"Fri","date":"2027-04-16","rest":true,"review":false},{"name":"Sat","date":"2027-04-17","rest":false,"review":true}],"unit":"If and when: the first conditional","phase":1,"group":""},{"n":15,"start":"2027-04-18","end":"2027-04-24","days":[{"name":"Sun","date":"2027-04-18","rest":false,"review":false},{"name":"Mon","date":"2027-04-19","rest":false,"review":false},{"name":"Tue","date":"2027-04-20","rest":false,"review":false},{"name":"Wed","date":"2027-04-21","rest":false,"review":false},{"name":"Thu","date":"2027-04-22","rest":false,"review":false},{"name":"Fri","date":"2027-04-23","rest":true,"review":false},{"name":"Sat","date":"2027-04-24","rest":false,"review":true}],"unit":"The passive: it was built","phase":1,"group":""},{"n":16,"start":"2027-04-25","end":"2027-05-01","days":[{"name":"Sun","date":"2027-04-25","rest":false,"review":false},{"name":"Mon","date":"2027-04-26","rest":false,"review":false},{"name":"Tue","date":"2027-04-27","rest":false,"review":false},{"name":"Wed","date":"2027-04-28","rest":false,"review":false},{"name":"Thu","date":"2027-04-29","rest":false,"review":false},{"name":"Fri","date":"2027-04-30","rest":true,"review":false},{"name":"Sat","date":"2027-05-01","rest":false,"review":true}],"unit":"Relative clauses: the man who lives next door","phase":1,"group":""},{"n":17,"start":"2027-05-02","end":"2027-05-08","days":[{"name":"Sun","date":"2027-05-02","rest":false,"review":false},{"name":"Mon","date":"2027-05-03","rest":false,"review":false},{"name":"Tue","date":"2027-05-04","rest":false,"review":false},{"name":"Wed","date":"2027-05-05","rest":false,"review":false},{"name":"Thu","date":"2027-05-06","rest":false,"review":false},{"name":"Fri","date":"2027-05-07","rest":true,"review":false},{"name":"Sat","date":"2027-05-08","rest":false,"review":true}],"unit":"","phase":2,"group":"Group 1"},{"n":18,"start":"2027-05-09","end":"2027-05-15","days":[{"name":"Sun","date":"2027-05-09","rest":false,"review":false},{"name":"Mon","date":"2027-05-10","rest":false,"review":false},{"name":"Tue","date":"2027-05-11","rest":false,"review":false},{"name":"Wed","date":"2027-05-12","rest":false,"review":false},{"name":"Thu","date":"2027-05-13","rest":false,"review":false},{"name":"Fri","date":"2027-05-14","rest":true,"review":false},{"name":"Sat","date":"2027-05-15","rest":false,"review":true}],"unit":"","phase":2,"group":"Group 1"},{"n":19,"start":"2027-05-16","end":"2027-05-22","days":[{"name":"Sun","date":"2027-05-16","rest":false,"review":false},{"name":"Mon","date":"2027-05-17","rest":false,"review":false},{"name":"Tue","date":"2027-05-18","rest":false,"review":false},{"name":"Wed","date":"2027-05-19","rest":false,"review":false},{"name":"Thu","date":"2027-05-20","rest":false,"review":false},{"name":"Fri","date":"2027-05-21","rest":true,"review":false},{"name":"Sat","date":"2027-05-22","rest":false,"review":true}],"unit":"","phase":2,"group":"Group 1"},{"n":20,"start":"2027-05-23","end":"2027-05-29","days":[{"name":"Sun","date":"2027-05-23","rest":false,"review":false},{"name":"Mon","date":"2027-05-24","rest":false,"review":false},{"name":"Tue","date":"2027-05-25","rest":false,"review":false},{"name":"Wed","date":"2027-05-26","rest":false,"review":false},{"name":"Thu","date":"2027-05-27","rest":false,"review":false},{"name":"Fri","date":"2027-05-28","rest":true,"review":false},{"name":"Sat","date":"2027-05-29","rest":false,"review":true}],"unit":"","phase":2,"group":"Group 1"},{"n":21,"start":"2027-05-30","end":"2027-06-05","days":[{"name":"Sun","date":"2027-05-30","rest":false,"review":false},{"name":"Mon","date":"2027-05-31","rest":false,"review":false},{"name":"Tue","date":"2027-06-01","rest":false,"review":false},{"name":"Wed","date":"2027-06-02","rest":false,"review":false},{"name":"Thu","date":"2027-06-03","rest":false,"review":false},{"name":"Fri","date":"2027-06-04","rest":true,"review":false},{"name":"Sat","date":"2027-06-05","rest":false,"review":true}],"unit":"","phase":2,"group":"Group 1"},{"n":22,"start":"2027-06-06","end":"2027-06-12","days":[{"name":"Sun","date":"2027-06-06","rest":false,"review":false},{"name":"Mon","date":"2027-06-07","rest":false,"review":false},{"name":"Tue","date":"2027-06-08","rest":false,"review":false},{"name":"Wed","date":"2027-06-09","rest":false,"review":false},{"name":"Thu","date":"2027-06-10","rest":false,"review":false},{"name":"Fri","date":"2027-06-11","rest":true,"review":false},{"name":"Sat","date":"2027-06-12","rest":false,"review":true}],"unit":"","phase":2,"group":"Group 1"},{"n":23,"start":"2027-06-13","end":"2027-06-19","days":[{"name":"Sun","date":"2027-06-13","rest":false,"review":false},{"name":"Mon","date":"2027-06-14","rest":false,"review":false},{"name":"Tue","date":"2027-06-15","rest":false,"review":false},{"name":"Wed","date":"2027-06-16","rest":false,"review":false},{"name":"Thu","date":"2027-06-17","rest":false,"review":false},{"name":"Fri","date":"2027-06-18","rest":true,"review":false},{"name":"Sat","date":"2027-06-19","rest":false,"review":true}],"unit":"","phase":2,"group":"Group 1"},{"n":24,"start":"2027-06-20","end":"2027-06-26","days":[{"name":"Sun","date":"2027-06-20","rest":false,"review":false},{"name":"Mon","date":"2027-06-21","rest":false,"review":false},{"name":"Tue","date":"2027-06-22","rest":false,"review":false},{"name":"Wed","date":"2027-06-23","rest":false,"review":false},{"name":"Thu","date":"2027-06-24","rest":false,"review":false},{"name":"Fri","date":"2027-06-25","rest":true,"review":false},{"name":"Sat","date":"2027-06-26","rest":false,"review":true}],"unit":"","phase":2,"group":"Group 1"},{"n":25,"start":"2027-06-27","end":"2027-07-03","days":[{"name":"Sun","date":"2027-06-27","rest":false,"review":false},{"name":"Mon","date":"2027-06-28","rest":false,"review":false},{"name":"Tue","date":"2027-06-29","rest":false,"review":false},{"name":"Wed","date":"2027-06-30","rest":false,"review":false},{"name":"Thu","date":"2027-07-01","rest":false,"review":false},{"name":"Fri","date":"2027-07-02","rest":true,"review":false},{"name":"Sat","date":"2027-07-03","rest":false,"review":true}],"unit":"","phase":2,"group":"Group 1"},{"n":26,"start":"2027-07-04","end":"2027-07-10","days":[{"name":"Sun","date":"2027-07-04","rest":false,"review":false},{"name":"Mon","date":"2027-07-05","rest":false,"review":false},{"name":"Tue","date":"2027-07-06","rest":false,"review":false},{"name":"Wed","date":"2027-07-07","rest":false,"review":false},{"name":"Thu","date":"2027-07-08","rest":false,"review":false},{"name":"Fri","date":"2027-07-09","rest":true,"review":false},{"name":"Sat","date":"2027-07-10","rest":false,"review":true}],"unit":"","phase":2,"group":"Group 2"},{"n":27,"start":"2027-07-11","end":"2027-07-17","days":[{"name":"Sun","date":"2027-07-11","rest":false,"review":false},{"name":"Mon","date":"2027-07-12","rest":false,"review":false},{"name":"Tue","date":"2027-07-13","rest":false,"review":false},{"name":"Wed","date":"2027-07-14","rest":false,"review":false},{"name":"Thu","date":"2027-07-15","rest":false,"review":false},{"name":"Fri","date":"2027-07-16","rest":true,"review":false},{"name":"Sat","date":"2027-07-17","rest":false,"review":true}],"unit":"","phase":2,"group":"Group 2"},{"n":28,"start":"2027-07-18","end":"2027-07-24","days":[{"name":"Sun","date":"2027-07-18","rest":false,"review":false},{"name":"Mon","date":"2027-07-19","rest":false,"review":false},{"name":"Tue","date":"2027-07-20","rest":false,"review":false},{"name":"Wed","date":"2027-07-21","rest":false,"review":false},{"name":"Thu","date":"2027-07-22","rest":false,"review":false},{"name":"Fri","date":"2027-07-23","rest":true,"review":false},{"name":"Sat","date":"2027-07-24","rest":false,"review":true}],"unit":"","phase":2,"group":"Group 2"},{"n":29,"start":"2027-07-25","end":"2027-07-31","days":[{"name":"Sun","date":"2027-07-25","rest":false,"review":false},{"name":"Mon","date":"2027-07-26","rest":false,"review":false},{"name":"Tue","date":"2027-07-27","rest":false,"review":false},{"name":"Wed","date":"2027-07-28","rest":false,"review":false},{"name":"Thu","date":"2027-07-29","rest":false,"review":false},{"name":"Fri","date":"2027-07-30","rest":true,"review":false},{"name":"Sat","date":"2027-07-31","rest":false,"review":true}],"unit":"","phase":2,"group":"Group 2"},{"n":30,"start":"2027-08-01","end":"2027-08-07","days":[{"name":"Sun","date":"2027-08-01","rest":false,"review":false},{"name":"Mon","date":"2027-08-02","rest":false,"review":false},{"name":"Tue","date":"2027-08-03","rest":false,"review":false},{"name":"Wed","date":"2027-08-04","rest":false,"review":false},{"name":"Thu","date":"2027-08-05","rest":false,"review":false},{"name":"Fri","date":"2027-08-06","rest":true,"review":false},{"name":"Sat","date":"2027-08-07","rest":false,"review":true}],"unit":"","phase":2,"group":"Group 2"},{"n":31,"start":"2027-08-08","end":"2027-08-14","days":[{"name":"Sun","date":"2027-08-08","rest":false,"review":false},{"name":"Mon","date":"2027-08-09","rest":false,"review":false},{"name":"Tue","date":"2027-08-10","rest":false,"review":false},{"name":"Wed","date":"2027-08-11","rest":false,"review":false},{"name":"Thu","date":"2027-08-12","rest":false,"review":false},{"name":"Fri","date":"2027-08-13","rest":true,"review":false},{"name":"Sat","date":"2027-08-14","rest":false,"review":true}],"unit":"","phase":2,"group":"Group 2"},{"n":32,"start":"2027-08-15","end":"2027-08-21","days":[{"name":"Sun","date":"2027-08-15","rest":false,"review":false},{"name":"Mon","date":"2027-08-16","rest":false,"review":false},{"name":"Tue","date":"2027-08-17","rest":false,"review":false},{"name":"Wed","date":"2027-08-18","rest":false,"review":false},{"name":"Thu","date":"2027-08-19","rest":false,"review":false},{"name":"Fri","date":"2027-08-20","rest":true,"review":false},{"name":"Sat","date":"2027-08-21","rest":false,"review":true}],"unit":"","phase":2,"group":"Group 2"},{"n":33,"start":"2027-08-22","end":"2027-08-28","days":[{"name":"Sun","date":"2027-08-22","rest":false,"review":false},{"name":"Mon","date":"2027-08-23","rest":false,"review":false},{"name":"Tue","date":"2027-08-24","rest":false,"review":false},{"name":"Wed","date":"2027-08-25","rest":false,"review":false},{"name":"Thu","date":"2027-08-26","rest":false,"review":false},{"name":"Fri","date":"2027-08-27","rest":true,"review":false},{"name":"Sat","date":"2027-08-28","rest":false,"review":true}],"unit":"","phase":2,"group":"Group 2"},{"n":34,"start":"2027-08-29","end":"2027-09-04","days":[{"name":"Sun","date":"2027-08-29","rest":false,"review":false},{"name":"Mon","date":"2027-08-30","rest":false,"review":false},{"name":"Tue","date":"2027-08-31","rest":false,"review":false},{"name":"Wed","date":"2027-09-01","rest":false,"review":false},{"name":"Thu","date":"2027-09-02","rest":false,"review":false},{"name":"Fri","date":"2027-09-03","rest":true,"review":false},{"name":"Sat","date":"2027-09-04","rest":false,"review":true}],"unit":"","phase":2,"group":"Group 2"},{"n":35,"start":"2027-09-05","end":"2027-09-11","days":[{"name":"Sun","date":"2027-09-05","rest":false,"review":false},{"name":"Mon","date":"2027-09-06","rest":false,"review":false},{"name":"Tue","date":"2027-09-07","rest":false,"review":false},{"name":"Wed","date":"2027-09-08","rest":false,"review":false},{"name":"Thu","date":"2027-09-09","rest":false,"review":false},{"name":"Fri","date":"2027-09-10","rest":true,"review":false},{"name":"Sat","date":"2027-09-11","rest":false,"review":true}],"unit":"","phase":2,"group":"Group 3"},{"n":36,"start":"2027-09-12","end":"2027-09-18","days":[{"name":"Sun","date":"2027-09-12","rest":false,"review":false},{"name":"Mon","date":"2027-09-13","rest":false,"review":false},{"name":"Tue","date":"2027-09-14","rest":false,"review":false},{"name":"Wed","date":"2027-09-15","rest":false,"review":false},{"name":"Thu","date":"2027-09-16","rest":false,"review":false},{"name":"Fri","date":"2027-09-17","rest":true,"review":false},{"name":"Sat","date":"2027-09-18","rest":false,"review":true}],"unit":"","phase":2,"group":"Group 3"},{"n":37,"start":"2027-09-19","end":"2027-09-25","days":[{"name":"Sun","date":"2027-09-19","rest":false,"review":false},{"name":"Mon","date":"2027-09-20","rest":false,"review":false},{"name":"Tue","date":"2027-09-21","rest":false,"review":false},{"name":"Wed","date":"2027-09-22","rest":false,"review":false},{"name":"Thu","date":"2027-09-23","rest":false,"review":false},{"name":"Fri","date":"2027-09-24","rest":true,"review":false},{"name":"Sat","date":"2027-09-25","rest":false,"review":true}],"unit":"","phase":2,"group":"Group 3"},{"n":38,"start":"2027-09-26","end":"2027-10-02","days":[{"name":"Sun","date":"2027-09-26","rest":false,"review":false},{"name":"Mon","date":"2027-09-27","rest":false,"review":false},{"name":"Tue","date":"2027-09-28","rest":false,"review":false},{"name":"Wed","date":"2027-09-29","rest":false,"review":false},{"name":"Thu","date":"2027-09-30","rest":false,"review":false},{"name":"Fri","date":"2027-10-01","rest":true,"review":false},{"name":"Sat","date":"2027-10-02","rest":false,"review":true}],"unit":"","phase":2,"group":"Group 3"},{"n":39,"start":"2027-10-03","end":"2027-10-09","days":[{"name":"Sun","date":"2027-10-03","rest":false,"review":false},{"name":"Mon","date":"2027-10-04","rest":false,"review":false},{"name":"Tue","date":"2027-10-05","rest":false,"review":false},{"name":"Wed","date":"2027-10-06","rest":false,"review":false},{"name":"Thu","date":"2027-10-07","rest":false,"review":false},{"name":"Fri","date":"2027-10-08","rest":true,"review":false},{"name":"Sat","date":"2027-10-09","rest":false,"review":true}],"unit":"","phase":2,"group":"Group 3"},{"n":40,"start":"2027-10-10","end":"2027-10-16","days":[{"name":"Sun","date":"2027-10-10","rest":false,"review":false},{"name":"Mon","date":"2027-10-11","rest":false,"review":false},{"name":"Tue","date":"2027-10-12","rest":false,"review":false},{"name":"Wed","date":"2027-10-13","rest":false,"review":false},{"name":"Thu","date":"2027-10-14","rest":false,"review":false},{"name":"Fri","date":"2027-10-15","rest":true,"review":false},{"name":"Sat","date":"2027-10-16","rest":false,"review":true}],"unit":"","phase":2,"group":"Group 3"},{"n":41,"start":"2027-10-17","end":"2027-10-23","days":[{"name":"Sun","date":"2027-10-17","rest":false,"review":false},{"name":"Mon","date":"2027-10-18","rest":false,"review":false},{"name":"Tue","date":"2027-10-19","rest":false,"review":false},{"name":"Wed","date":"2027-10-20","rest":false,"review":false},{"name":"Thu","date":"2027-10-21","rest":false,"review":false},{"name":"Fri","date":"2027-10-22","rest":true,"review":false},{"name":"Sat","date":"2027-10-23","rest":false,"review":true}],"unit":"","phase":2,"group":"Group 3"},{"n":42,"start":"2027-10-24","end":"2027-10-30","days":[{"name":"Sun","date":"2027-10-24","rest":false,"review":false},{"name":"Mon","date":"2027-10-25","rest":false,"review":false},{"name":"Tue","date":"2027-10-26","rest":false,"review":false},{"name":"Wed","date":"2027-10-27","rest":false,"review":false},{"name":"Thu","date":"2027-10-28","rest":false,"review":false},{"name":"Fri","date":"2027-10-29","rest":true,"review":false},{"name":"Sat","date":"2027-10-30","rest":false,"review":true}],"unit":"","phase":2,"group":"Group 3"},{"n":43,"start":"2027-10-31","end":"2027-11-06","days":[{"name":"Sun","date":"2027-10-31","rest":false,"review":false},{"name":"Mon","date":"2027-11-01","rest":false,"review":false},{"name":"Tue","date":"2027-11-02","rest":false,"review":false},{"name":"Wed","date":"2027-11-03","rest":false,"review":false},{"name":"Thu","date":"2027-11-04","rest":false,"review":false},{"name":"Fri","date":"2027-11-05","rest":true,"review":false},{"name":"Sat","date":"2027-11-06","rest":false,"review":true}],"unit":"","phase":2,"group":"Group 3"},{"n":44,"start":"2027-11-07","end":"2027-11-13","days":[{"name":"Sun","date":"2027-11-07","rest":false,"review":false},{"name":"Mon","date":"2027-11-08","rest":false,"review":false},{"name":"Tue","date":"2027-11-09","rest":false,"review":false},{"name":"Wed","date":"2027-11-10","rest":false,"review":false},{"name":"Thu","date":"2027-11-11","rest":false,"review":false},{"name":"Fri","date":"2027-11-12","rest":true,"review":false},{"name":"Sat","date":"2027-11-13","rest":false,"review":true}],"unit":"","phase":2,"group":"Group 4"},{"n":45,"start":"2027-11-14","end":"2027-11-20","days":[{"name":"Sun","date":"2027-11-14","rest":false,"review":false},{"name":"Mon","date":"2027-11-15","rest":false,"review":false},{"name":"Tue","date":"2027-11-16","rest":false,"review":false},{"name":"Wed","date":"2027-11-17","rest":false,"review":false},{"name":"Thu","date":"2027-11-18","rest":false,"review":false},{"name":"Fri","date":"2027-11-19","rest":true,"review":false},{"name":"Sat","date":"2027-11-20","rest":false,"review":true}],"unit":"","phase":2,"group":"Group 4"},{"n":46,"start":"2027-11-21","end":"2027-11-27","days":[{"name":"Sun","date":"2027-11-21","rest":false,"review":false},{"name":"Mon","date":"2027-11-22","rest":false,"review":false},{"name":"Tue","date":"2027-11-23","rest":false,"review":false},{"name":"Wed","date":"2027-11-24","rest":false,"review":false},{"name":"Thu","date":"2027-11-25","rest":false,"review":false},{"name":"Fri","date":"2027-11-26","rest":true,"review":false},{"name":"Sat","date":"2027-11-27","rest":false,"review":true}],"unit":"","phase":2,"group":"Group 4"},{"n":47,"start":"2027-11-28","end":"2027-12-04","days":[{"name":"Sun","date":"2027-11-28","rest":false,"review":false},{"name":"Mon","date":"2027-11-29","rest":false,"review":false},{"name":"Tue","date":"2027-11-30","rest":false,"review":false},{"name":"Wed","date":"2027-12-01","rest":false,"review":false},{"name":"Thu","date":"2027-12-02","rest":false,"review":false},{"name":"Fri","date":"2027-12-03","rest":true,"review":false},{"name":"Sat","date":"2027-12-04","rest":false,"review":true}],"unit":"","phase":2,"group":"Group 4"},{"n":48,"start":"2027-12-05","end":"2027-12-11","days":[{"name":"Sun","date":"2027-12-05","rest":false,"review":false},{"name":"Mon","date":"2027-12-06","rest":false,"review":false},{"name":"Tue","date":"2027-12-07","rest":false,"review":false},{"name":"Wed","date":"2027-12-08","rest":false,"review":false},{"name":"Thu","date":"2027-12-09","rest":false,"review":false},{"name":"Fri","date":"2027-12-10","rest":true,"review":false},{"name":"Sat","date":"2027-12-11","rest":false,"review":true}],"unit":"","phase":2,"group":"Group 4"},{"n":49,"start":"2027-12-12","end":"2027-12-18","days":[{"name":"Sun","date":"2027-12-12","rest":false,"review":false},{"name":"Mon","date":"2027-12-13","rest":false,"review":false},{"name":"Tue","date":"2027-12-14","rest":false,"review":false},{"name":"Wed","date":"2027-12-15","rest":false,"review":false},{"name":"Thu","date":"2027-12-16","rest":false,"review":false},{"name":"Fri","date":"2027-12-17","rest":true,"review":false},{"name":"Sat","date":"2027-12-18","rest":false,"review":true}],"unit":"","phase":2,"group":"Group 4"},{"n":50,"start":"2027-12-19","end":"2027-12-25","days":[{"name":"Sun","date":"2027-12-19","rest":false,"review":false},{"name":"Mon","date":"2027-12-20","rest":false,"review":false},{"name":"Tue","date":"2027-12-21","rest":false,"review":false},{"name":"Wed","date":"2027-12-22","rest":false,"review":false},{"name":"Thu","date":"2027-12-23","rest":false,"review":false},{"name":"Fri","date":"2027-12-24","rest":true,"review":false},{"name":"Sat","date":"2027-12-25","rest":false,"review":true}],"unit":"","phase":2,"group":"Group 4"},{"n":51,"start":"2027-12-26","end":"2028-01-01","days":[{"name":"Sun","date":"2027-12-26","rest":false,"review":false},{"name":"Mon","date":"2027-12-27","rest":false,"review":false},{"name":"Tue","date":"2027-12-28","rest":false,"review":false},{"name":"Wed","date":"2027-12-29","rest":false,"review":false},{"name":"Thu","date":"2027-12-30","rest":false,"review":false},{"name":"Fri","date":"2027-12-31","rest":true,"review":false},{"name":"Sat","date":"2028-01-01","rest":false,"review":true}],"unit":"","phase":2,"group":"Group 4"},{"n":52,"start":"2028-01-02","end":"2028-01-08","days":[{"name":"Sun","date":"2028-01-02","rest":false,"review":false},{"name":"Mon","date":"2028-01-03","rest":false,"review":false},{"name":"Tue","date":"2028-01-04","rest":false,"review":false},{"name":"Wed","date":"2028-01-05","rest":false,"review":false},{"name":"Thu","date":"2028-01-06","rest":false,"review":false},{"name":"Fri","date":"2028-01-07","rest":true,"review":false},{"name":"Sat","date":"2028-01-08","rest":false,"review":true}],"unit":"","phase":2,"group":"Group 4"}];
const DN = ['Sun','Mon','Tue','Wed','Thu','Fri','Sat'];
const MON2 = ['Jan','Feb','Mar','Apr','May','Jun','Jul','Aug','Sep','Oct','Nov','Dec'];
function dLabel(iso){const d=new Date(iso+'T12:00:00');return ar(d.getDate())+' '+MON2[d.getMonth()];}
function yearHTML(){
  const rows = YW.map(w => {
    const badge = w.phase === 1 ? 'Phase 1' : 'Phase 2';
    const sub = w.phase === 1 ? (w.unit || 'Review') : (w.group + ' · B1→C1');
    const T_WORD = ['Dalilk · 30m','Easy English video · daily · 45m','Word in a story · 30m','Script and check · 30m','Questions out loud · 15m'];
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
      '<ul class="days">' + days + '<li class="day exam"><span class="dn">Unit quiz</span><span class="dd">End of week</span><span class="dt">Short test on the unit</span></li></ul></details>';
  }).join('');
  return '<section class="card hero"><h3>Year · 52 weeks</h3>' +
    '<p>Six working days a week, Friday off. Open any week to see its days and each day\'s tasks; every week ends with a short test.</p>' +
    '<div class="yr"><div class="yr-row"><span class="yr-dot on"></span><b>Phase 1 · A1 to B1</b><span class="yr-meta">10 Jan → 1 May 2027 · 16 weeks · day by day</span><span class="yr-now">you are here</span></div>' +
    '<div class="yr-row"><span class="yr-dot"></span><b>Phase 2 · B1 to C1</b><span class="yr-meta">May 2027 → Jan 2028 · 36 weeks · week by week</span></div></div></section>' +
    '<section class="card"><h4 class="group">Phase 2 · four groups</h4>' +
    [['Group 1', 'B1+', '9 weeks', 'The rest of the grammar, speaking out loud every day, and one speaking task a week.', 'year-group-1', 'Under review'],
     ['Group 2', 'B2', '9 weeks', 'Longer reading and writing, plus a 15-minute conversation with a speaking partner each week.', 'year-group-2', 'Under construction'],
     ['Group 3', 'B2+', '9 weeks', 'Natural-speed listening, discussion, and pronunciation work on the hard phonics.', 'year-group-3', 'Under construction'],
     ['Group 4', 'C1', '9 weeks', 'Focus on speaking and listening: two conversations a week, a short presentation, and a weekly recording.', 'year-group-4', 'Under construction']]
      .map(([g, lv, wks, d, id, status]) => '<div class="year-group-block" id="' + id + '"><div class="year-group-head"><span>' + g + ' <b class="latin">' + lv + '</b></span><span class="d">' + wks + '</span><span class="level-card-status">' + status + '</span></div><p class="note">' + d + '</p></div>').join('') +
    '<p class="note">In the last group, once you have enough speaking, the best next step is a weekly conversation with an online teacher or a speaking partner from outside. That is the fastest way to really reach C1.</p></section>' +
    '<section class="card"><h4 class="group">Weeks</h4>' + rows + '</section>';
}

document.getElementById('s-extras').innerHTML = podcastHTML() + '<div id="year-section">' + yearHTML() + '<section class="card">' + pLine('Weeks · ' + ar(Math.max(1, Math.min(52, Math.floor((now - START) / (7 * 86400000)) + 1))) + ' of ' + ar(52), Math.round(Math.max(1, Math.min(52, Math.floor((now - START) / (7 * 86400000)) + 1)) / 52 * 100)) + '</section></div>';
document.querySelectorAll('[data-go]').forEach(b=>b.addEventListener('click',()=>show(b.dataset.go)));
document.getElementById('s-site').innerHTML = siteHTML() + '<section class="card">' + pLine('Whole year', yearPct()) + '</section>';
document.getElementById('s-book').innerHTML = bookHTML() + '<section class="card">' + pLine('Whole year', yearPct()) + '</section>';
applyUILanguage();
document.addEventListener('click', e => {
  const b = e.target.closest('.podcast-play'); if (!b) return;
  const f = document.createElement('iframe'); f.src = 'https://www.youtube-nocookie.com/embed/' + b.dataset.podId + '?rel=0&playsinline=1&autoplay=1';
  f.title = b.dataset.podTitle || 'Podcast episode'; f.allow = 'autoplay; encrypted-media; picture-in-picture; fullscreen'; f.allowFullscreen = true; f.referrerPolicy = 'origin';
  f.className = 'podcast-iframe'; b.replaceWith(f);
});

const requested = new URLSearchParams(location.search).get('s') || 'today';
const oldExtra = requested === 'year' || requested === 'pod';
const section = oldExtra ? 'extras' : requested;
show(['today','plan','levels','video','extras','site','book'].includes(section) ? section : 'today', new URLSearchParams(location.search).get('jump'));
if (requested === 'year' || requested === 'pod') {
  const target = document.getElementById(requested === 'year' ? 'year-section' : 'podcast-section');
  if (target) target.scrollIntoView({block:'start', behavior:'instant'});
}

const q = document.getElementById('ygq'), go = document.getElementById('yggo');
go.addEventListener('click', () => {
  const w = (q.value || '').trim();
  if (!w) { q.focus(); return; }
  openView({ src: ygEmbed(w), ext: ygPage(w), title: w });
});
q.addEventListener('keydown', e => { if (e.key === 'Enter') go.click(); });
