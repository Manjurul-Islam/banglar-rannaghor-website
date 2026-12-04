(() => {
'use strict';
const $ = (s, x = document) => x.querySelector(s), $$ = (s, x = document) => [...x.querySelectorAll(s)];
const root = document.documentElement, page = document.body.dataset.page;
const reduce = matchMedia('(prefers-reduced-motion: reduce)').matches;
const E = x => String(x ?? '').replace(/[&<>"']/g, c => ({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));
const icon = n => `<svg class="icon" aria-hidden="true"><use href="#i-${n}"/></svg>`;
/* ---------- language ---------- */
const isBn = () => root.dataset.lang === 'bn';
const T = (en, bn) => isBn() ? bn : en;
const L = (en, bn) => `<span class="l-en">${en}</span><span class="l-bn" lang="bn">${bn}</span>`;
const bnum = n => String(n).replace(/\d/g, d => '০১২৩৪৫৬৭৮৯'[d]);
const LN = n => L(n, bnum(n));
const timeBn = s => bnum(String(s || '').replace(/\bhrs?\b|\bhours?\b/gi, 'ঘণ্টা').replace(/\bmins?\b|\bminutes?\b/gi, 'মিনিট'));
const LABELS = window.BR_LABELS || {};
const CAT_ICON = {Rice:'rice',Fish:'fish',Chicken:'chicken',Meat:'steak','Dal & Vegetables':'dal',Eggs:'egg',Snacks:'snack',Bread:'bread',Sweets:'sweet'};
const recipes = window.BR_RECIPES || [];
const byId = new Map(recipes.map(r => [r.id, r])), bySlug = new Map(recipes.map(r => [r.slug, r]));
const url = r => `/post/${r.slug}/`;
const catL = c => LABELS[c] ? L(E(LABELS[c][0]), LABELS[c][1]) : L('Recipe', 'রেসিপি');
const catT = c => LABELS[c] ? T(LABELS[c][0], LABELS[c][1]) : T('Recipe', 'রেসিপি');
const titleL = r => L(E(r.title), E(r.bt));
const timeL = t => t ? L(E(t), timeBn(t)) : '';
const store = {get(k, d){try{return JSON.parse(localStorage.getItem(k)) ?? d;}catch{return d;}}, set(k, v){try{localStorage.setItem(k, JSON.stringify(v));return true;}catch{return false;}}};
const KEY = 'br:landing:saved:v1';
const localSaved = () => {const a = store.get(KEY, []);return new Set(Array.isArray(a) ? a.filter(id => byId.has(id)) : []);};
let saved = localSaved(), identity = null, pending = true, revision = 0, toastTimer, membership = null;
const norm = s => String(s || '').normalize('NFC').toLowerCase().replace(/[^\p{L}\p{M}\p{N}]+/gu, ' ').trim();
function say(en, bn){const t = $('#toast');clearTimeout(toastTimer);t.textContent = T(en, bn ?? en);t.classList.add('show');toastTimer = setTimeout(() => t.classList.remove('show'), 2600);}

function applyLang(lang, announce){
 const bn = lang === 'bn';
 if(bn) root.dataset.lang = 'bn'; else delete root.dataset.lang;
 root.lang = bn ? 'bn' : 'en';
 try{localStorage.setItem('br:lang', bn ? 'bn' : 'en');}catch{}
 requestAnimationFrame(() => window.dispatchEvent(new CustomEvent('br:lang', {detail:lang})));
 $$('*').forEach(el => {for(const a of [...el.attributes]){if(!a.name.startsWith('data-bn-')) continue;const name = a.name.slice(8);
  if(!el.hasAttribute('data-en-' + name)) el.setAttribute('data-en-' + name, el.getAttribute(name) ?? '');
  el.setAttribute(name, bn ? a.value : el.getAttribute('data-en-' + name));}});
 $$('option[data-bn]').forEach(o => {if(!o.dataset.en) o.dataset.en = o.textContent;o.textContent = bn ? o.dataset.bn : o.dataset.en;});
 const t = $('meta[name="br-title-bn"]');if(t){if(!root.dataset.titleEn) root.dataset.titleEn = document.title;document.title = bn ? t.content : root.dataset.titleEn;}
 $$('[data-lang-set]').forEach(b => b.setAttribute('aria-pressed', String(b.dataset.langSet === (bn ? 'bn' : 'en'))));
 sync();placeNav();
 if(announce) say('Switched to English.', 'বাংলায় দেখানো হচ্ছে।');
}
$$('[data-lang-set]').forEach(b => b.addEventListener('click', () => {if(b.getAttribute('aria-pressed') !== 'true') applyLang(b.dataset.langSet, true);}));

function card(r){
 const img = r.img ? `<img src="${E(r.img)}" alt="" width="760" height="700" loading="lazy" decoding="async">` : `<svg class="dish" aria-hidden="true"><use href="#i-${CAT_ICON[r.cat] || 'bowl'}"/></svg>`;
 return `<article class="card"><a class="card-img${r.img ? '' : ' no-photo'}" href="${url(r)}" tabindex="-1" aria-hidden="true">${img}</a>`
  + `<button type="button" class="card-save" data-save="${E(r.id)}" aria-label="${E(T('Save ' + r.title, r.bt + ' সেভ করুন'))}" aria-pressed="${saved.has(r.id)}">${icon('save')}</button>`
  + `<p class="card-meta">${catL(r.cat)}${r.time ? `<span class="dot" aria-hidden="true">·</span>${timeL(r.time)}` : ''}</p><h3><a href="${url(r)}">${titleL(r)}</a></h3><span class="card-sub">${L(E(r.bt), E(r.title))}</span></article>`;
}
function popIn(box){if(reduce) return;[...box.children].forEach((c, i) => {c.style.animationDelay = Math.min(i, 12) * 55 + 'ms';c.classList.add('pop');});}

/* ---------- header: sticky state, sliding nav indicator ---------- */
const header = $('.site-header');
const stick = () => header?.classList.toggle('is-stuck', scrollY > 8);
addEventListener('scroll', stick, {passive:true});stick();
const nav = $('.main-nav'), navCur = nav && $('a[aria-current=page]', nav);
function setPill(el, a){if(!el) return;if(!a){el.style.setProperty('--w', '0px');return;}el.style.setProperty('--x', a.offsetLeft + 'px');el.style.setProperty('--w', a.offsetWidth + 'px');}
function placeNav(){if(nav) setPill($('.nav-thumb', nav), navCur);}
if(nav){
 placeNav();requestAnimationFrame(() => requestAnimationFrame(() => nav.classList.add('is-ready')));
 $$('a', nav).forEach(a => {const on = () => {if(a === navCur){nav.classList.remove('is-hovering');return;}setPill($('.nav-hover', nav), a);nav.classList.add('is-hovering');};a.addEventListener('mouseenter', on);a.addEventListener('focus', on);});
 nav.addEventListener('mouseleave', () => nav.classList.remove('is-hovering'));nav.addEventListener('focusout', e => {if(!nav.contains(e.relatedTarget)) nav.classList.remove('is-hovering');});
 addEventListener('resize', placeNav);document.fonts?.ready.then(placeNav);
}
const dialogs = {menu:$('#menu-dialog'), saved:$('#saved-dialog'), search:$('#search-dialog')};
const openSearch = () => {dialogs.search.showModal();setTimeout(() => $('#global-q')?.focus(), 40);};
$('[data-menu]')?.addEventListener('click', () => dialogs.menu.showModal());
$$('[data-search-open]').forEach(b => b.addEventListener('click', openSearch));
$('[data-saved]')?.addEventListener('click', () => {savedList();dialogs.saved.showModal();});
Object.values(dialogs).forEach(d => {if(!d) return;
 $$('[data-close]', d).forEach(b => b.addEventListener('click', () => d.close()));
 d.addEventListener('click', e => {if(e.target !== d) return;const r = d.getBoundingClientRect();if(e.clientX < r.left || e.clientX > r.right || e.clientY < r.top || e.clientY > r.bottom) d.close();});
});
$$('#menu-dialog a[href^="/"]').forEach(a => a.addEventListener('click', () => dialogs.menu.close()));
addEventListener('keydown', e => {if(e.key === '/' && !e.target.closest('input,textarea,select') && !document.querySelector('dialog[open]')){e.preventDefault();openSearch();}});

/* ---------- saved recipes ---------- */
function sync(){
 const n = saved.size, c = $('#saved-count');
 if(c){c.hidden = !n;c.textContent = isBn() ? bnum(n) : n;}
 $('[data-saved]')?.setAttribute('aria-label', T(`Saved recipes${n ? ` (${n})` : ''}`, `সেভ করা রেসিপি${n ? ` (${bnum(n)})` : ''}`));
 $$('[data-saved-total]').forEach(x => x.innerHTML = LN(n));
 $$('[data-save]').forEach(b => {const on = saved.has(b.dataset.save), r = byId.get(b.dataset.save);if(!r) return;
  b.setAttribute('aria-pressed', on);
  b.setAttribute('aria-label', on ? T(`Remove ${r.title} from saved`, `${r.bt} সেভ থেকে সরান`) : T(`Save ${r.title}`, `${r.bt} সেভ করুন`));
  const lab = $('[data-save-label]', b);if(lab) lab.innerHTML = on ? L('Saved', 'সেভ হয়েছে') : L('Save', 'সেভ');});
 $$('[data-save-scope]').forEach(x => x.innerHTML = identity ? L('Saved to your account.', 'আপনার অ্যাকাউন্টে সেভ করা।') : L('Saved on this device.', 'এই ডিভাইসে সেভ করা।'));
}
function savedList(){
 const list = [...saved].map(id => byId.get(id)).filter(Boolean), box = $('#saved-list');if(!box) return;
 box.innerHTML = list.length
  ? list.map(r => `<div class="saved-row">${r.img ? `<img src="${E(r.img)}" alt="" width="64" height="64" loading="lazy">` : '<span class="thumb"></span>'}<a href="${url(r)}">${titleL(r)}</a><button type="button" data-save="${E(r.id)}" data-remove>${icon('close')}</button></div>`).join('') + `<p style="margin-top:16px"><a class="link-arrow" href="/saved/">${L('Open your recipe box', 'রেসিপির বাক্স খুলুন')}${icon('arrow')}</a></p>`
  : `<div class="saved-empty"><strong>${L('Nothing saved yet.', 'এখনো কিছু সেভ করা হয়নি।')}</strong><span>${L('Tap the bookmark on any recipe to keep it here.', 'যেকোনো রেসিপির বুকমার্কে চাপ দিন, এখানে থেকে যাবে।')}</span><a class="btn btn-outline btn-sm" href="/recipes/">${L('Browse recipes', 'রেসিপি দেখুন')}</a></div>`;
 sync();
}
function savedPage(){
 const box = $('#saved-grid');if(!box) return;const list = [...saved].map(id => byId.get(id)).filter(Boolean);
 box.innerHTML = list.length ? list.map(card).join('') : `<div class="empty-state"><h2>${L('Your Recipe Box Is <em>Empty</em>', 'রেসিপির বাক্স <em>খালি</em>')}</h2><p>${L('Bookmark a dish from any recipe card and it will wait for you here.', 'যেকোনো রেসিপি কার্ড থেকে বুকমার্ক করুন, এখানে আপনার অপেক্ষায় থাকবে।')}</p><a class="btn btn-primary" href="/recipes/">${L('Browse recipes', 'রেসিপি দেখুন')}${icon('arrow')}</a></div>`;
}
function accountSaved(){
 const box = $('[data-account-saved]');if(!box) return;const list = [...saved].reverse().map(id => byId.get(id)).filter(Boolean).slice(0, 6);
 box.innerHTML = list.length ? list.map(card).join('') : `<div class="acct-empty"><span>${L('No saved recipes yet. Bookmark a dish and it shows up here.', 'এখনো কোনো রেসিপি সেভ করা হয়নি। বুকমার্ক করলে এখানে দেখাবে।')}</span><a class="btn btn-outline btn-sm" href="/recipes/">${L('Browse recipes', 'রেসিপি দেখুন')}</a></div>`;
}
function paint(){savedPage();accountSaved();if(dialogs.saved?.open) savedList();sync();}
addEventListener('br:session', async ev => {
 const rev = ++revision;identity = ev.detail?.user || null;pending = true;
 root.dataset.auth = identity ? 'in' : 'out';
 $$('.auth-out').forEach(x => x.hidden = !!identity);$$('.auth-in').forEach(x => x.hidden = !identity);
 $$('[data-user-initial]').forEach(x => x.textContent = (identity?.name || '·').trim().charAt(0) || '·');
 const g = $('[data-account-greeting]');
 if(g) g.innerHTML = identity ? L(`Good to see you, ${E(identity.name)}. Here’s everything you’re cooking.`, `স্বাগতম, ${E(identity.name)}। আপনার সব রান্না এক জায়গায়।`) : (ev.detail?.error ? E(ev.detail.error) : L('You’re not logged in.', 'আপনি লগ ইন করেননি।'));
 if(!identity){saved = localSaved();pending = false;paint();membershipUI(null);return;}
 try{const res = await fetch('/api/saved', {cache:'no-store'});if(!res.ok) throw 0;const d = await res.json();if(rev !== revision) return;saved = new Set(d.ids);}
 catch{if(rev !== revision) return;saved = new Set();say('Saved recipes could not load. Refresh to try again.', 'সেভ করা রেসিপি লোড হয়নি। আবার চেষ্টা করুন।');}
 pending = false;paint();membershipUI(identity);
});
document.addEventListener('click', async e => {
 const b = e.target.closest('[data-save]');if(!b) return;const r = byId.get(b.dataset.save);if(!r) return;
 if(pending && identity) return say('One moment, opening your recipe box…', 'একটু অপেক্ষা করুন…');
 const add = !saved.has(r.id);
 if(identity){b.disabled = true;try{const res = await fetch('/api/saved', {method:'POST', headers:{'Content-Type':'application/json'}, body:JSON.stringify({id:r.id, saved:add})});if(!res.ok) throw 0;saved = new Set((await res.json()).ids);}catch{say('Couldn’t update your recipe box. Try again.', 'রেসিপির বাক্স আপডেট হয়নি। আবার চেষ্টা করুন।');return;}finally{b.disabled = false;}}
 else{const next = new Set(saved);add ? next.add(r.id) : next.delete(r.id);if(!store.set(KEY, [...next])) return say('Couldn’t save on this device.', 'এই ডিভাইসে সেভ করা গেল না।');saved = next;}
 const fromDialog = dialogs.saved?.open && b.matches('[data-remove]');paint();
 if(fromDialog) ($('[data-remove]', dialogs.saved) || $('[data-close]', dialogs.saved)).focus();
 say(add ? `Saved “${r.title}”.` : `Removed “${r.title}”.`, add ? `“${r.bt}” সেভ হয়েছে।` : `“${r.bt}” সরানো হয়েছে।`);
});

/* ---------- home: plates ---------- */
if(page === 'home'){
 const box = $('#recipe-grid'), plates = $$('[data-cat]'), withImg = recipes.filter(r => r.img);
 const pick = cat => cat === 'All' ? withImg.filter(r => r.featured).slice(0, 8) : [...withImg.filter(r => r.cat === cat && r.featured), ...withImg.filter(r => r.cat === cat && !r.featured)].slice(0, 8);
 const show = (cat, motion) => {
  const list = pick(cat), total = cat === 'All' ? recipes.length : recipes.filter(r => r.cat === cat).length;box.innerHTML = list.map(card).join('');
  plates.forEach(b => b.setAttribute('aria-pressed', String(b.dataset.cat === cat)));
  $('#result-heading').innerHTML = cat === 'All' ? L('Our Picks', 'বাছাই করা') : catL(cat);
  const link = $('#archive-link');link.href = '/recipes/' + (cat === 'All' ? '' : '?category=' + encodeURIComponent(cat));
  $('[data-archive-label]', link).innerHTML = cat === 'All' ? L(`All ${total} recipes`, `সব ${bnum(total)}টি রেসিপি`) : L(`All ${total} ${E(LABELS[cat][0].toLowerCase())}`, `সব ${bnum(total)}টি ${LABELS[cat][1]}`);
  $('#result-status').textContent = T(`Showing ${list.length} of ${total}.`, `${bnum(total)}টির মধ্যে ${bnum(list.length)}টি দেখানো হচ্ছে।`);if(motion) popIn(box);sync();
 };
 plates.forEach((b, i) => {
  b.addEventListener('click', () => show(b.dataset.cat, true));
  b.addEventListener('keydown', e => {const d = {ArrowRight:1, ArrowDown:1, ArrowLeft:-1, ArrowUp:-1}[e.key];if(!d) return;e.preventDefault();const n = plates[(i + d + plates.length) % plates.length];n.focus();n.scrollIntoView({block:'nearest', inline:'nearest', behavior:reduce ? 'auto' : 'smooth'});});
 });
 show('All');

 /* ---------- the handi: crack, shatter, reveal ---------- */
 const stage = $('.handi-stage'), pickBox = $('[data-pick]'), btn = $('.crack-btn'), img = $('[data-reveal-img]');
 let last = null, busy = false, broken = false;
 /* meal by the visitor's local clock */
 const MEAL = {b:['breakfast', 'সকালের নাশতা'], l:['lunch', 'দুপুরের খাবার'], s:['tea time', 'বিকেলের নাশতা'], d:['dinner', 'রাতের খাবার'], w:['something sweet', 'মিষ্টিমুখ']};
 const now = new Date(), h = now.getHours();
 const nowMeal = h >= 5 && h < 11 ? 'b' : h < 15 && h >= 11 ? 'l' : h >= 15 && h < 19 ? 's' : h >= 19 && h < 23 ? 'd' : 'w';
 let meal = nowMeal;
 const tabs = $$('[data-meal]');
 const clock = loc => {const m = String(now.getMinutes()).padStart(2, '0');if(loc === 'en-US'){try{return now.toLocaleTimeString('en-US', {hour:'numeric', minute:'2-digit'});}catch{return '';}}
  const part = h >= 4 && h < 12 ? 'সকাল' : h < 15 && h >= 12 ? 'দুপুর' : h >= 15 && h < 18 ? 'বিকেল' : h >= 18 && h < 20 ? 'সন্ধ্যা' : 'রাত';return `${part} ${bnum(h % 12 || 12)}:${bnum(m)}`;};
 const setMeal = (k, user) => {
  meal = k;tabs.forEach(t => {t.setAttribute('aria-pressed', String(t.dataset.meal === k));t.classList.toggle('is-now', t.dataset.meal === nowMeal);});
  const note = $('[data-meal-note]');if(!note) return;
  note.innerHTML = k === nowMeal ? L(`It’s ${clock('en-US')} where you are, so the pot is full of ${MEAL[k][0]}.`, `আপনার এখানে এখন ${clock('bn')}, তাই হাঁড়িতে ${MEAL[k][1]}।`)
   : L(`Pot switched to ${MEAL[k][0]}.`, `হাঁড়িতে এখন ${MEAL[k][1]}।`);
  if(user && broken) say(`Next crack: ${MEAL[k][0]}.`, `পরের বার: ${MEAL[k][1]}।`);
 };
 tabs.forEach(t => t.addEventListener('click', () => setMeal(t.dataset.meal, true)));setMeal(nowMeal);
 const render = r => {
  pickBox.innerHTML = `<article class="pick-card pop"><p class="card-meta">${catL(r.cat)}${r.time ? `<span class="dot" aria-hidden="true">·</span>${timeL(r.time)}` : ''}</p><h3><a href="${url(r)}">${titleL(r)}</a></h3><span class="card-sub">${L(E(r.bt), E(r.title))}</span>`
   + `<div class="actions"><a class="btn btn-primary" href="${url(r)}">${icon('flame')}${L('Cook this tonight', 'আজ রাতে এটাই')}</a><button type="button" class="tool-btn tool-outline" data-save="${E(r.id)}" aria-pressed="${saved.has(r.id)}">${icon('save')}</button></div></article>`;
  sync();
 };
 /* the sound of a clay pot breaking, synthesised with Web Audio: no file to load */
 let actx = null, noiseBuf = null;
 const audio = () => {
  try{
   if(!actx){const C = window.AudioContext || window.webkitAudioContext;if(!C) return null;actx = new C();
    noiseBuf = actx.createBuffer(1, actx.sampleRate, actx.sampleRate);const d = noiseBuf.getChannelData(0);for(let i = 0;i < d.length;i++) d[i] = Math.random() * 2 - 1;}
   if(actx.state === 'suspended') actx.resume();return actx;
  }catch{return null;}
 };
 const out = (ac, t, gain) => {const g = ac.createGain();g.gain.setValueAtTime(gain, t);g.connect(ac.destination);return g;};
 const burst = (ac, t, {dur, freq, q, gain, type = 'bandpass'}) => {   // filtered noise: crunch, grit, ticks
  const src = ac.createBufferSource(), f = ac.createBiquadFilter(), g = ac.createGain();
  src.buffer = noiseBuf;src.playbackRate.value = 0.8 + Math.random() * 0.4;f.type = type;f.frequency.value = freq;f.Q.value = q;
  g.gain.setValueAtTime(0.0001, t);g.gain.exponentialRampToValueAtTime(gain, t + 0.004);g.gain.exponentialRampToValueAtTime(0.0001, t + dur);
  src.connect(f);f.connect(g);g.connect(out(ac, t, 1));src.start(t, Math.random() * 0.5);src.stop(t + dur + 0.05);
 };
 const tone = (ac, t, {f0, f1, dur, gain, type = 'sine'}) => {           // pitched body: thud and clinks
  const o = ac.createOscillator(), g = ac.createGain();o.type = type;
  o.frequency.setValueAtTime(f0, t);o.frequency.exponentialRampToValueAtTime(f1, t + dur);
  g.gain.setValueAtTime(0.0001, t);g.gain.exponentialRampToValueAtTime(gain, t + 0.003);g.gain.exponentialRampToValueAtTime(0.0001, t + dur);
  o.connect(g);g.connect(out(ac, t, 1));o.start(t);o.stop(t + dur + 0.05);
 };
 const crackSound = (delay, ac = audio()) => {
  if(!ac) return;if(!noiseBuf || noiseBuf.sampleRate !== ac.sampleRate){noiseBuf = ac.createBuffer(1, ac.sampleRate, ac.sampleRate);const d = noiseBuf.getChannelData(0);for(let i = 0;i < d.length;i++) d[i] = Math.random() * 2 - 1;}
  const t0 = ac.currentTime + 0.02 + delay, s = t0 + (reduce ? 0.05 : 0.47);
  [0.08, 0.27].forEach((dt, k) => {burst(ac, t0 + dt, {dur:0.06, freq:2400 + k * 600, q:5, gain:0.7});tone(ac, t0 + dt, {f0:1800 + k * 400, f1:1100, dur:0.05, gain:0.12, type:'triangle'});}); // hairline cracks
  tone(ac, s, {f0:150, f1:52, dur:0.32, gain:0.75});                                                    // clay body thud
  burst(ac, s, {dur:0.24, freq:900, q:0.9, gain:0.9});                                                  // the break
  burst(ac, s + 0.01, {dur:0.5, freq:3800, q:0.7, gain:0.28, type:'highpass'});                         // grit and dust
  for(let i = 0;i < 9;i++){const dt = 0.05 + i * 0.045 + Math.random() * 0.05, fq = 1500 + Math.random() * 2600;   // shards landing
   tone(ac, s + dt, {f0:fq, f1:fq * 0.82, dur:0.06 + Math.random() * 0.07, gain:0.1 * (1 - i / 11), type:'triangle'});
   burst(ac, s + dt, {dur:0.04, freq:fq * 1.3, q:5, gain:0.18 * (1 - i / 11)});}
 };
 const crack = () => {
  if(busy || !withImg.length) return;busy = true;btn.disabled = true;
  crackSound(broken && !reduce ? 0.52 : 0);
  const pool = withImg.filter(x => (x.m || '').includes(meal));const list = pool.length ? pool : withImg;
  let r;do{r = list[Math.floor(Math.random() * list.length)];}while(list.length > 1 && r === last);last = r;
  const pre = new Image();pre.src = r.img;
  const go = () => {
   stage.classList.remove('is-reset');stage.classList.add('is-cracking');
   setTimeout(() => {img.src = r.img;img.alt = r.title;stage.classList.add('is-broken');render(r);$$('[data-spin-label]').forEach(x => x.innerHTML = L('Crack another', 'আরেকটা ভাঙুন'));}, reduce ? 0 : 470);
   setTimeout(() => {busy = false;btn.disabled = false;}, reduce ? 0 : 1150);
  };
  if(broken){stage.classList.remove('is-broken', 'is-cracking');void stage.offsetWidth;stage.classList.add('is-reset');setTimeout(go, reduce ? 0 : 520);}else go();
  broken = true;
 };
 $$('[data-spin]').forEach(b => b.addEventListener('click', crack));
}

/* ---------- back to top: scroll the window itself (the old #top target was the sticky header, which never moves) ---------- */
$$('a[href="#top"]').forEach(a => a.addEventListener('click', e => {
 e.preventDefault();
 window.scrollTo({top:0, behavior:reduce ? 'auto' : 'smooth'});
 const skip = $('.skip-link') || $('.brand');if(skip) skip.focus({preventScroll:true});
 if(location.hash) history.replaceState(null, '', location.pathname + location.search);
}));

/* ---------- home hero: featured recipe rotates; the note card resizes to the recipe it shows ---------- */
const hs = $('[data-hero-slider]');
if(hs){
 addEventListener('load', () => $$('.hero-slide img', hs).forEach(i => {i.loading = 'eager';}), {once:true});
 const slides = $$('.hero-slide', hs), notes = $$('.note-slide', hs), stack = $('.note-stack', hs);let cur = 0, paused = false;
 const fit = () => {const a = notes[cur];if(stack && a) stack.style.height = a.offsetHeight + 'px';};
 const go = n => {
  const prev = cur;cur = (n + slides.length) % slides.length;if(prev === cur) return;
  slides.forEach((s, k) => {s.classList.toggle('is-leaving', k === prev);s.classList.toggle('is-active', k === cur);s.tabIndex = k === cur ? 0 : -1;s.toggleAttribute('aria-hidden', k !== cur);});
  notes.forEach((s, k) => {s.classList.toggle('is-active', k === cur);s.toggleAttribute('aria-hidden', k !== cur);const a = $('a', s);if(a) a.tabIndex = k === cur ? 0 : -1;});
  fit();setTimeout(() => slides[prev].classList.remove('is-leaving'), 1150);
 };
 fit();addEventListener('resize', fit);document.fonts?.ready.then(fit);
 const pause = on => {paused = on;};
 hs.addEventListener('pointerenter', () => pause(true));hs.addEventListener('pointerleave', () => pause(false));
 hs.addEventListener('focusin', () => pause(true));hs.addEventListener('focusout', e => {if(!hs.contains(e.relatedTarget)) pause(false);});
 if(!reduce) setInterval(() => {if(!paused && !document.hidden) go(cur + 1);}, 6000);
 window.addEventListener('br:lang', fit);
}

/* ---------- FAQ: one answer open at a time (native details[name], with a fallback) ---------- */
$$('details[name]').forEach(d => d.addEventListener('toggle', () => {if(d.open) $$(`details[name="${d.getAttribute('name')}"]`).forEach(o => {if(o !== d) o.open = false;});}));

/* ---------- youtube: local posters, the video loads only when asked ---------- */
const ytBox = $('[data-yt-player]');
if(ytBox){
 const play = id => {const title = $$('[data-yt-pick]').find(b => b.dataset.ytPick === id)?.dataset.title || 'Banglar Rannaghor video';
  ytBox.innerHTML = `<iframe src="https://www.youtube-nocookie.com/embed/${encodeURIComponent(id)}?autoplay=1&rel=0&modestbranding=1" title="${E(title)}" allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture" allowfullscreen loading="lazy"></iframe>`;};
 ytBox.addEventListener('click', e => {const b = e.target.closest('[data-yt-play]');if(b) play(b.dataset.ytPlay);});
 $$('[data-yt-pick]').forEach(b => b.addEventListener('click', () => {$$('[data-yt-pick]').forEach(x => x.setAttribute('aria-pressed', String(x === b)));play(b.dataset.ytPick);ytBox.scrollIntoView({block:'nearest', behavior:reduce ? 'auto' : 'smooth'});}));
}

/* ---------- recipes index ---------- */
if(page === 'recipes'){
 const params = new URLSearchParams(location.search), q = (params.get('q') || '').trim().slice(0, 100);
 const cat = recipes.some(r => r.cat === params.get('category')) ? params.get('category') : 'All';
 const PER = 16, input = $('#library-q');input.value = q;
 $$('[data-cat-link]').forEach(a => {const k = a.dataset.catLink;if(k === cat) a.setAttribute('aria-current', 'page');else a.removeAttribute('aria-current');const p = new URLSearchParams();if(q) p.set('q', q);if(k !== 'All') p.set('category', k);a.href = '/recipes/' + (p.toString() ? '?' + p : '');});
 $('[data-cat-link][aria-current]')?.scrollIntoView({block:'nearest', inline:'center'});
 const terms = norm(q).split(' ').filter(Boolean);
 const score = r => {if(!terms.length) return r.featured ? 2 : (r.img ? 1.5 : 1);const t = norm(r.title + ' ' + r.bt), all = t + ' ' + norm((LABELS[r.cat] || []).join(' ')) + ' ' + norm(r.terms);
  if(!terms.every(w => all.includes(w))) return 0;return terms.reduce((s, w) => s + (t.includes(w) ? 3 : 1), 0) + (t.startsWith(terms[0]) ? 2 : 0) + (r.img ? .5 : 0);};
 const hits = recipes.filter(r => cat === 'All' || r.cat === cat).map(r => [score(r), r]).filter(x => x[0] > 0).sort((a, b) => b[0] - a[0]).map(x => x[1]);
 const pages = Math.max(1, Math.ceil(hits.length / PER)), pg = Math.min(pages, Math.max(1, parseInt(params.get('page'), 10) || 1));
 const box = $('#library-grid'), head = $('#library-count'), n = hits.length;
 head.innerHTML = q ? L(`${n} ${n === 1 ? 'result' : 'results'} for “${E(q)}”`, `“${E(q)}”-এর জন্য ${bnum(n)}টি ফল`)
  : (cat === 'All' ? L(`${n} recipes`, `${bnum(n)}টি রেসিপি`) : L(`${n} ${E(LABELS[cat][0].toLowerCase())}`, `${bnum(n)}টি ${LABELS[cat][1]}`));
 $('#library-clear').hidden = !q && cat === 'All';
 $('#library-status').textContent = head.textContent;
 box.innerHTML = hits.length ? hits.slice((pg - 1) * PER, pg * PER).map(card).join('')
  : `<div class="empty-state"><h2>${L(`Nothing in the Pot for <em>“${E(q)}”</em>`, `<em>“${E(q)}”</em> দিয়ে হাঁড়িতে কিছু নেই`)}</h2><p>${L('Try one ingredient, a shorter name, or another spelling (bhorta or vorta, daal or dal).', 'একটা উপকরণ, ছোট নাম বা অন্য বানান দিয়ে চেষ্টা করুন (ভর্তা বা bhorta, ডাল বা daal)।')}</p><a class="btn btn-outline" href="/recipes/">${L('See all recipes', 'সব রেসিপি দেখুন')}</a></div>`;
 if(params.has('page') || q) popIn(box);
 const link = k => {const p = new URLSearchParams(params);k > 1 ? p.set('page', k) : p.delete('page');return '/recipes/' + (p.toString() ? '?' + p : '');};
 if(pages > 1){
  const nums = [...new Set([1, pg - 1, pg, pg + 1, pages])].filter(k => k >= 1 && k <= pages).sort((a, b) => a - b);
  let html = pg > 1 ? `<a href="${link(pg - 1)}" aria-label="${T('Previous page', 'আগের পাতা')}">${icon('back')}</a>` : '';
  nums.forEach((k, i) => {if(i && k - nums[i - 1] > 1) html += '<span class="gap" aria-hidden="true">…</span>';html += k === pg ? `<span aria-current="page">${LN(k)}</span>` : `<a href="${link(k)}" aria-label="${T('Page ' + k, 'পাতা ' + bnum(k))}">${LN(k)}</a>`;});
  if(pg < pages) html += `<a href="${link(pg + 1)}" aria-label="${T('Next page', 'পরের পাতা')}">${icon('arrow')}</a>`;
  $('#library-pages').innerHTML = html;
 }
 $('#library-form').addEventListener('submit', e => {e.preventDefault();const p = new URLSearchParams(), v = input.value.trim().slice(0, 100);if(v) p.set('q', v);if(cat !== 'All') p.set('category', cat);location.assign('/recipes/' + (p.toString() ? '?' + p : ''));});
}

/* ---------- recipe page ---------- */
if(page === 'recipe' && $('#cook-dialog')){
 const slug = document.body.dataset.slug, cook = $('#cook-dialog'), steps = $$('.step-list li p').map(e => e.textContent);
 const prev = $('[data-cook=prev]', cook), next = $('[data-cook=next]', cook), prog = $('#cook-progress'), meter = $('#cook-meter'), txt = $('#cook-step'), start = $('#start-cook');
 const keys = {step:`br:cook:${slug}:step`, check:`br:cook:${slug}:ingredients`};
 const checks = $$('[data-ingredient]'), stored = store.get(keys.check, []), on = new Set(Array.isArray(stored) ? stored : []);
 const count = () => {const k = checks.filter(x => x.checked).length;$('#prep-count').innerHTML = L(`${k} of ${checks.length} ready`, `${bnum(checks.length)}টির মধ্যে ${bnum(k)}টি তৈরি`);};
 checks.forEach((x, i) => {x.checked = on.has(i);x.addEventListener('change', () => {x.checked ? on.add(i) : on.delete(i);store.set(keys.check, [...on]);count();});});count();
 $('#reset-ingredients').addEventListener('click', () => {checks.forEach(x => x.checked = false);on.clear();store.set(keys.check, []);count();});
 let i = Math.min(Math.max(steps.length - 1, 0), Math.max(0, Math.floor(Number(store.get(keys.step, 0)) || 0))), wake = null;
 const startLabel = () => {$('[data-cook-label]', start).innerHTML = i ? L(`Resume at step ${i + 1}`, `ধাপ ${bnum(i + 1)} থেকে চালিয়ে যান`) : L('Start cooking', 'রান্না শুরু করুন');};startLabel();
 const step = () => {prog.innerHTML = L(`Step ${i + 1} of ${steps.length}`, `ধাপ ${bnum(i + 1)} / ${bnum(steps.length)}`);meter.max = steps.length;meter.value = i + 1;txt.textContent = steps[i];prev.disabled = i === 0;$('[data-next-label]', next).innerHTML = i === steps.length - 1 ? L('Finish', 'শেষ') : L('Next step', 'পরের ধাপ');};
 const open = async () => {if(!steps.length) return;step();cook.showModal();txt.focus();try{const l = await navigator.wakeLock?.request('screen');if(cook.open) wake = l;else l?.release();}catch{}};
 start.addEventListener('click', open);$('[data-cook-shortcut]')?.addEventListener('click', open);
 cook.addEventListener('close', () => {wake?.release().catch(() => {});wake = null;startLabel();});
 $('[data-cook=close]', cook).addEventListener('click', () => cook.close());
 prev.addEventListener('click', () => {if(i > 0){i--;step();store.set(keys.step, i);txt.focus();}});
 next.addEventListener('click', () => {if(i === steps.length - 1){i = 0;store.set(keys.step, 0);cook.close();say('Done! Enjoy your meal.', 'শেষ! খাবার উপভোগ করুন।');}else{i++;step();store.set(keys.step, i);txt.focus();}});
 cook.addEventListener('keydown', e => {if(e.key === 'ArrowRight') next.click();if(e.key === 'ArrowLeft') prev.click();});
 $('#print-recipe').addEventListener('click', () => print());
}

/* ---------- section trackers (guide TOC, account nav) ---------- */
function track(links, cls){
 if(!links.length || !('IntersectionObserver' in window)) return;
 const io = new IntersectionObserver(es => es.forEach(en => {if(en.isIntersecting) links.forEach(a => a.classList.toggle(cls, a.hash === '#' + en.target.id));}), {rootMargin:'-30% 0px -60% 0px'});
 links.forEach(a => {const t = document.getElementById(a.hash.slice(1));if(t) io.observe(t);});
}
track($$('.toc a'), 'is-active');track($$('.acct-nav a'), 'is-active');
$('.acct-nav a')?.classList.add('is-active');

/* ---------- account: cooking in progress ---------- */
function progressUI(){
 const list = $('[data-continue-list]');if(!list) return;const rows = [];
 for(let k = 0;k < localStorage.length;k++){const m = /^br:cook:(.+):step$/.exec(localStorage.key(k) || '');if(!m) continue;const s = Number(store.get(m[0], 0));const r = bySlug.get(m[1]);if(r && s > 0) rows.push([r, s]);}
 $$('[data-progress-total]').forEach(x => x.innerHTML = LN(rows.length));
 $('[data-continue-panel]').hidden = !rows.length;
 list.innerHTML = rows.slice(0, 5).map(([r, s]) => {const pct = r.steps ? Math.round((s + 1) / r.steps * 100) : 0;
  return `<li><a href="${url(r)}">${r.img ? `<img src="${E(r.img)}" alt="" width="56" height="56" loading="lazy">` : '<span class="thumb"></span>'}<span><strong>${titleL(r)}</strong><span class="cont-step">${r.steps ? L(`Step ${s + 1} of ${r.steps}`, `ধাপ ${bnum(s + 1)} / ${bnum(r.steps)}`) : L(`Step ${s + 1}`, `ধাপ ${bnum(s + 1)}`)}</span><span class="cont-bar"><i style="width:${pct}%"></i></span></span><span class="btn btn-sun btn-sm">${L('Resume', 'চালিয়ে যান')}</span></a></li>`;}).join('');
}
if(page === 'account') progressUI();

/* ---------- membership ---------- */
const PLAN = {bondhu:['Friend', 'বন্ধু'], poribar:['Family', 'পরিবার']};
const BN_ERR = window.BR_SERVER_BN || {};
async function api(path, data){
 const res = await fetch('/api/' + path, data === undefined ? {cache:'no-store'} : {method:'POST', headers:{'Content-Type':'application/json'}, body:JSON.stringify(data)});
 if(res.status === 404 || !(res.headers.get('content-type') || '').includes('application/json')) throw new Error(T('Accounts aren’t connected on this preview.', 'এই প্রিভিউতে অ্যাকাউন্ট যুক্ত নেই।'));
 const body = await res.json().catch(() => ({}));if(!res.ok){const m = body.error || 'Something went wrong. Please try again.';throw new Error(T(m, BN_ERR[m] || 'কিছু একটা সমস্যা হয়েছে। আবার চেষ্টা করুন।'));}return body;
}
function renderMembership(m){
 membership = m;
 const panel = $('[data-membership-panel]');
 if(panel) panel.innerHTML = m
  ? `<div class="plan-line"><div><strong>${L(...PLAN[m.plan])}</strong> <span class="badge">${L('Reserved', 'রিজার্ভড')}</span></div><button type="button" class="btn btn-outline btn-sm" data-plan-cancel>${L('Cancel reservation', 'রিজার্ভেশন বাতিল')}</button></div><p class="fine" style="margin-top:12px">${L('Online payment isn’t open yet. Nothing has been charged.', 'অনলাইন পেমেন্ট এখনো চালু হয়নি। কোনো টাকা কাটা হয়নি।')}</p><a class="link-arrow" href="/membership/">${L('Change plan', 'প্ল্যান বদলান')}${icon('arrow')}</a>`
  : `<div class="plan-line"><p>${L('You’re on the free plan. Every recipe is yours to cook.', 'আপনি ফ্রি প্ল্যানে আছেন। সব রেসিপিই রাঁধতে পারবেন।')}</p><a class="btn btn-sun btn-sm" href="/membership/">${icon('star')}${L('See membership plans', 'মেম্বারশিপ প্ল্যান দেখুন')}</a></div>`;
 $$('[data-plan-name]').forEach(x => x.innerHTML = m ? L(...PLAN[m.plan]) : L('Free', 'ফ্রি'));
 const status = $('[data-membership-status]');
 if(status){status.hidden = !m;if(m) status.innerHTML = `<span>${L(`<strong>${PLAN[m.plan][0]}</strong> is reserved on your account. No payment taken.`, `<strong>${PLAN[m.plan][1]}</strong> আপনার অ্যাকাউন্টে রিজার্ভ আছে। কোনো পেমেন্ট নেওয়া হয়নি।`)}</span><a class="link-arrow" href="/account/">${L('Manage', 'পরিচালনা')}${icon('arrow')}</a>`;}
 $$('[data-plan-card]').forEach(c => {const k = c.dataset.planCard, cur = !!m && k === m.plan;c.classList.toggle('is-current', cur);const b = $('[data-plan]', c);$('[data-plan-label]', b).innerHTML = cur ? L('Your reserved plan', 'আপনার রিজার্ভ করা প্ল্যান') : L(`Choose ${PLAN[k][0]}`, `${PLAN[k][1]} বেছে নিন`);b.disabled = cur;});
}
async function membershipUI(user){
 if(!$('[data-membership-panel],[data-plan-card]')) return;
 if(!user){renderMembership(null);return;}
 try{renderMembership((await api('membership')).membership);}catch(e){const p = $('[data-membership-panel]');if(p) p.innerHTML = `<p>${E(e.message)}</p>`;}
 const want = new URLSearchParams(location.search).get('plan');
 if(want && PLAN[want] && page === 'membership'){history.replaceState(null, '', '/membership/');reserve(want);}
}
async function reserve(plan){
 if(!identity){location.assign('/signup/?returnTo=' + encodeURIComponent('/membership/?plan=' + plan));return;}
 try{renderMembership((await api('membership', {plan})).membership);say(`${PLAN[plan][0]} reserved. Welcome to the family!`, `${PLAN[plan][1]} রিজার্ভ হয়েছে। পরিবারে স্বাগতম!`);$('[data-membership-status]')?.scrollIntoView({block:'center', behavior:reduce ? 'auto' : 'smooth'});}catch(e){say(e.message);}
}
$$('[data-plan]').forEach(b => b.addEventListener('click', () => reserve(b.dataset.plan)));
document.addEventListener('click', async e => {if(!e.target.closest('[data-plan-cancel]')) return;try{renderMembership((await api('membership', {plan:'none'})).membership);say('Reservation cancelled.', 'রিজার্ভেশন বাতিল হয়েছে।');}catch(err){say(err.message);}});

/* ---------- contact ---------- */
const cf = $('[data-contact-form]');
if(cf){
 const fields = $$('input,textarea', cf), fb = $('[data-feedback]', cf), btn = $('[type=submit]', cf), lab = $('[data-label]', btn), idle = lab.innerHTML;
 const check = el => {const v = el.value.trim();if(!v) return T('Please fill this in.', 'এটি পূরণ করুন।');if(el.type === 'email' && el.validity.typeMismatch) return T('Enter a valid email address.', 'সঠিক ইমেইল ঠিকানা দিন।');if(el.name === 'message' && v.length < 10) return T('Write at least 10 characters.', 'অন্তত ১০ অক্ষর লিখুন।');return '';};
 const mark = (el, m) => {el.setAttribute('aria-invalid', String(!!m));const s = $('#' + el.id + '-error');s.textContent = m;s.hidden = !m;};
 fields.forEach(el => el.addEventListener('input', () => {if(el.getAttribute('aria-invalid') === 'true') mark(el, check(el));}));
 cf.addEventListener('submit', async e => {
  e.preventDefault();fb.hidden = true;let first;fields.forEach(el => {const m = check(el);mark(el, m);if(m && !first) first = el;});if(first) return first.focus();
  btn.setAttribute('aria-busy', 'true');lab.innerHTML = L('Sending…', 'পাঠানো হচ্ছে…');
  try{await api('contact', Object.fromEntries(new FormData(cf)));cf.innerHTML = `<div class="empty-state" style="border-style:solid" tabindex="-1"><h2>${L('Message <em>Sent</em>', 'বার্তা <em>পাঠানো হয়েছে</em>')}</h2><p>${L('Thanks for writing. We read every message and reply by email when we can.', 'লেখার জন্য ধন্যবাদ। প্রতিটি বার্তা আমরা পড়ি, সম্ভব হলে ইমেইলে উত্তর দিই।')}</p><a class="btn btn-outline" href="/recipes/">${L('Back to cooking', 'রান্নায় ফিরুন')}</a></div>`;$('.empty-state', cf).focus();}
  catch(err){fb.textContent = err.message;fb.hidden = false;fb.focus();}
  finally{btn.removeAttribute('aria-busy');if(lab.isConnected) lab.innerHTML = idle;}
 });
}

/* ---------- reveal on scroll ---------- */
if('IntersectionObserver' in window && !reduce){
 const io = new IntersectionObserver(es => es.forEach(en => {if(en.isIntersecting){en.target.classList.add('in');io.unobserve(en.target);}}), {rootMargin:'0px 0px -8% 0px'});
 $$('.section-head,.plates,.handi-copy,.handi-stage,.split-figure,.split-copy,.notebook,.tickets,.regions,.promise,.plans,.faqs,.guide-sec,.days').forEach(el => {if(el.getBoundingClientRect().top > innerHeight){el.classList.add('reveal');io.observe(el);}});
}
applyLang(isBn() ? 'bn' : 'en');
paint();
window.BR_T = T;window.BR_L = L;
})();
