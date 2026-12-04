(() => {
'use strict';
const $=(s,x=document)=>x.querySelector(s), $$=(s,x=document)=>[...x.querySelectorAll(s)];
const page=document.body.dataset.page, E=x=>String(x??'').replace(/[&<>"']/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));
const reduce=matchMedia('(prefers-reduced-motion: reduce)').matches;
const icon=n=>`<svg class="icon" aria-hidden="true"><use href="#i-${n}"/></svg>`;
const featuredRecipes=(window.BR_RECIPES||[]).map(r=>({...r,slug:r.url.split('/').pop()}));
const featuredSlugs=new Set(featuredRecipes.map(r=>r.slug));
const recipes=[...featuredRecipes,...(window.BR_ARCHIVE_LOCAL||[]).filter(r=>!featuredSlugs.has(r.slug)).map(r=>({bn:'',cat:'',terms:'',time:'',...r}))];
const data=window.BR_CONTENT||{archive:[]};
const store={get(k,d){try{return JSON.parse(localStorage.getItem(k))??d;}catch{return d;}},set(k,v){try{localStorage.setItem(k,JSON.stringify(v));return true;}catch{return false;}}};
const key='br:landing:saved:v1', existing=store.get(key,[]);let saved=new Set(Array.isArray(existing)?existing:[]),tm,identity=null,pendingSession=true,revision=0;
const localSaved=()=>{const a=store.get(key,[]);return new Set(Array.isArray(a)?a:[]);};
const url=r=>`/post/${r.slug}/`, byId=id=>recipes.find(r=>r.id===id);
const norm=s=>String(s||'').normalize('NFC').toLowerCase().replace(/[^\p{L}\p{M}\p{N}]+/gu,' ').trim();
const match=(q,s)=>norm(q).split(' ').every(t=>norm(s).includes(t));
function say(s){const t=$('#toast');clearTimeout(tm);t.textContent=s;t.classList.add('show');tm=setTimeout(()=>{t.classList.remove('show');t.textContent='';},2200);}
function card(r){
 const photo=r.img ? `<img src="${E(r.img.startsWith('https://')?r.img:'/'+r.img)}" alt="" width="760" height="620" loading="lazy" decoding="async">` : '<svg class="dish" aria-hidden="true"><use href="#i-rice"/></svg>';
 return `<article class="card"><a class="card-img${r.img?'':' no-photo'}" href="${E(url(r))}" aria-label="Read ${E(r.title)}">${photo}</a><button type="button" class="icon-btn card-save" data-save="${E(r.id)}" aria-label="Save ${E(r.title)}" aria-pressed="${saved.has(r.id)}">${icon('save')}</button><div class="card-meta">${E(r.cat==='Fish'?'Fish & Seafood':r.cat||'Recipe')}${r.time?' · '+E(r.time):''}</div><h3><a href="${E(url(r))}">${E(r.title)}</a></h3>${r.bn?`<span class="card-bn" lang="bn">${E(r.bn)}</span>`:''}</article>`;}
function sync(){const n=recipes.filter(r=>saved.has(r.id)).length;$('#saved-count').hidden=!n;$('#saved-count').textContent=n;$('[data-saved]').setAttribute('aria-label',`Saved Recipes${n?` (${n})`:''}`);$$('[data-save]').forEach(b=>{const active=saved.has(b.dataset.save);b.setAttribute('aria-pressed',active);const r=byId(b.dataset.save);b.setAttribute('aria-label',`${active?'Remove saved recipe:':'Save'} ${r.title}`);if(!b.matches('.card-save,[data-remove]'))b.innerHTML=icon('save')+(active?' Saved':' Save');});}
function savedList(){const selected=recipes.filter(r=>saved.has(r.id));$('#saved-list').innerHTML=selected.length ? selected.map(r=>`<div class="saved-row"><a href="${E(url(r))}">${E(r.title)}</a><button class="btn outline" type="button" data-save="${E(r.id)}" data-remove aria-label="Remove ${E(r.title)}">Remove</button></div>`).join('')+'<p><a class="text-link" href="/saved/">View All Saved Recipes '+icon('arrow')+'</a></p>' : '<p class="empty">Use the bookmark on a recipe to keep it here.</p><a class="btn outline" href="/recipes/">Browse Recipes</a>';}
function savedPage(){const box=$('#saved-grid');if(box)box.innerHTML=recipes.filter(r=>saved.has(r.id)).map(card).join('')||'<div class="saved-empty"><h2>Your recipe box is empty</h2><p>Bookmark a dish on its recipe page to find it here.</p><a class="btn outline" href="/recipes/">Browse Recipes</a></div>';}
function paint(){savedPage();if(sd.open)savedList();sync();const msg=identity?'Saved to your account.':'Saved on this device.';$$('[data-save-scope],#saved-dialog>p').forEach(x=>x.textContent=msg);}
window.addEventListener('br:session',async ev=>{const rev=++revision;identity=ev.detail?.user||null;pendingSession=true;if(!identity){saved=localSaved();pendingSession=false;paint();return;}try{const res=await fetch('/api/saved',{cache:'no-store'});if(!res.ok)throw Error();const d=await res.json();if(rev!==revision)return;saved=new Set(d.ids);pendingSession=false;paint();}catch{if(rev!==revision)return;saved=new Set();paint();say('Saved recipes could not load. Refresh to try again.');}});
const sd=$('#saved-dialog'),md=$('#menu-dialog');
$('[data-saved]').addEventListener('click',()=>{savedList();sd.showModal();});$('[data-menu]').addEventListener('click',()=>md.showModal());
for(const d of [sd,md]){$('[data-close]',d).addEventListener('click',()=>d.close());d.addEventListener('click',e=>{const r=d.getBoundingClientRect();if(e.target===d&&(e.clientX<r.left||e.clientX>r.right||e.clientY<r.top||e.clientY>r.bottom))d.close();});}
document.addEventListener('click',async e=>{const b=e.target.closest('[data-save]');if(!b)return;const r=byId(b.dataset.save);if(!r)return;const next=new Set(saved);const add=!next.has(r.id);if(add)next.add(r.id);else next.delete(r.id);if(pendingSession)return say('Checking your recipe box. Please try again in a moment.');if(identity){b.disabled=true;try{const res=await fetch('/api/saved',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify({id:r.id,saved:add})});if(!res.ok)throw Error();saved=new Set((await res.json()).ids);}catch{return say('Couldn’t update your recipe box. Try again.');}finally{b.disabled=false;}}else{if(!store.set(key,[...next]))return say('Couldn’t save on this device.');saved=next;}if(sd.open){const i=$$('[data-remove]',sd).indexOf(b);savedList();($$('[data-remove]',sd)[i]||$('[data-close]',sd)).focus();}if(page==='saved'){savedPage();($('#saved-grid .card-save')||$('.page-head h1'))?.focus?.();}sync();say(`${r.title} ${add?'saved':'removed'}.`);});
function reveal(el){if(!el||matchMedia('(prefers-reduced-motion: reduce)').matches)return;el.animate([{opacity:.48,transform:'translateY(5px)'},{opacity:1,transform:'translateY(0)'}],{duration:235,easing:'cubic-bezier(.2,.72,.23,1)'});}
if(page==='home'){
 const featured=['akhni','dal','shrimp','butter'];const cats=$$('[data-cat]');const box=$('#recipe-grid');const show=(cat,motion=false)=>{const rs=cat==='All'?featured.map(byId).filter(Boolean):featuredRecipes.filter(r=>r.cat===cat);box.innerHTML=rs.map(card).join('');$('#result-heading').textContent=cat==='All'?'Recipe Picks':cat==='Fish'?'Fish & Seafood':cat;$('#result-status').textContent=`${rs.length} recipes shown.`;cats.forEach(b=>b.setAttribute('aria-pressed',b.dataset.cat===cat));$('#archive-link').href='/recipes/'+(cat==='All'?'':'?category='+encodeURIComponent(cat));if(motion&&!reduce)[...box.children].forEach((c,i)=>{c.style.animationDelay=i*70+'ms';c.classList.add('pop');});sync();};cats.forEach(b=>b.addEventListener('click',()=>show(b.dataset.cat,true)));show('All');
}
if(page==='recipes'){
 const params=new URLSearchParams(location.search),query=(params.get('q')||'').trim().slice(0,120),archive=params.get('view')==='archive';
 const q=$('#library-q'), cat=$('#library-cat'),tabs=[$('#tab-local'),$('#tab-archive')];q.value=query;cat.value=[...cat.options].some(o=>o.value===params.get('category'))&&!archive?params.get('category'):'All';cat.disabled=archive;
 const to=(v,pg=1)=>{const p=new URLSearchParams();if(query)p.set('q',query);if(v)p.set('view','archive');else if(cat.value!=='All')p.set('category',cat.value);if(pg>1)p.set('p',pg);const u=p.toString();return `/recipes/${u?'?'+u:''}`;};
 tabs[0].href=to(false);tabs[1].href=to(true);tabs[archive?1:0].setAttribute('aria-current','page');
 const hits=recipes.filter(r=>(cat.value==='All'||r.cat===cat.value)&&match(query,[r.title,r.bn,r.cat,r.terms,...(data.recipes?.[r.slug]?.ingredients||[])].join(' ')));
 const localSlugs=new Set(recipes.map(r=>r.slug));const archived=(data.archive||[]).filter(r=>match(query,r.title+' '+r.slug.replaceAll('-',' ')));
 function submit(){const p=new URLSearchParams(),s=q.value.trim().slice(0,120);if(s)p.set('q',s);if(archive)p.set('view','archive');else if(cat.value!=='All')p.set('category',cat.value);const text=p.toString();location.assign('/recipes/'+(text?'?'+text:''));}
 $('#library-form').addEventListener('submit',e=>{e.preventDefault();submit();});cat.addEventListener('change',submit);
 $('#library-clear').hidden=!query&&cat.value==='All';$('#library-clear').href=archive?'/recipes/?view=archive':'/recipes/';
 const box=$('#library-grid'),n=archive?archived.length:hits.length;const pp=archive?24:16,max=Math.max(1,Math.ceil(n/pp)),pg=Math.min(max,Math.max(1,parseInt(params.get('p'),10)||1));
 $('#library-count').textContent=archive?`${n} Archive ${n===1?'Entry':'Entries'}`:`${n} ${n===1?'Recipe':'Recipes'}`;
 $('#library-status').textContent=`${n} results.`;
 if(archive){box.className='archive-list';box.innerHTML=archived.slice((pg-1)*pp,pg*pp).map(r=>`<a href="${E(localSlugs.has(r.slug)?url(r):r.url)}"><span>${E(r.title)}</span>${icon(localSlugs.has(r.slug)?'arrow':'diag')}</a>`).join('');}
 else box.innerHTML=hits.slice((pg-1)*pp,pg*pp).map(card).join('');
 if(!n){box.innerHTML=`<div class="empty"><strong>No Matches${query?' for “'+E(query)+'”':''}</strong>${!archive&&archived.length?`<a class="text-link" href="${E(to(true))}">Search the Original Archive ${icon('arrow')}</a>`:'<p>Try a shorter dish name or one ingredient.</p>'}</div>`;}
 if(max>1){$('#library-pages').innerHTML=`${pg>1?`<a class="btn outline" href="${E(to(archive,pg-1))}">Previous</a>`:''}<span>Page ${pg} of ${max}</span>${pg<max?`<a class="btn outline" href="${E(to(archive,pg+1))}">Next</a>`:''}`;}
}
if(page==='recipe'&&$('#cook-dialog')){
 const slug=document.body.dataset.slug, cook=$('#cook-dialog'), steps=$$('.step-list li p').map(e=>e.textContent), prev=$('[data-cook=prev]',cook), next=$('[data-cook=next]',cook), prog=$('#cook-progress'), meter=$('#cook-meter'), txt=$('#cook-step'), start=$('#start-cook');
 const keys={step:`br:cook:${slug}:step`,check:`br:cook:${slug}:ingredients`};const checks=$$('[data-ingredient]');const countPrep=()=>{const c=$('#prep-count');if(c)c.textContent=`${checks.filter(x=>x.checked).length} / ${checks.length} checked`;};const stored=store.get(keys.check,[]);const toggled=new Set(Array.isArray(stored)?stored:[]);
 checks.forEach((x,i)=>{x.checked=toggled.has(i);x.addEventListener('change',()=>{if(x.checked)toggled.add(i);else toggled.delete(i);store.set(keys.check,[...toggled]);countPrep();});});
 countPrep();$('[data-cook-shortcut]')?.addEventListener('click',()=>start.click());
 $('#reset-ingredients').addEventListener('click',()=>{checks.forEach(x=>x.checked=false);toggled.clear();store.set(keys.check,[]);countPrep();});
 let i=Math.min(steps.length-1,Math.max(0,Math.floor(Number(store.get(keys.step,0))||0)));let wake=null;
 const startLabel=()=>start.textContent=i?'Resume Cooking':'Start Cooking';startLabel();
 function step(){prog.textContent=`Step ${i+1} of ${steps.length}`;meter.max=steps.length;meter.value=i+1;txt.textContent=steps[i];prev.disabled=i===0;next.textContent=i===steps.length-1?'Finish':'Next Step';}
 start.addEventListener('click',async()=>{step();cook.showModal();txt.focus();try{const lock=await navigator.wakeLock?.request('screen');if(cook.open)wake=lock;else lock?.release().catch(()=>{});}catch{}});
 cook.addEventListener('close',()=>{wake?.release().catch(()=>{});wake=null;startLabel();});
 $('[data-cook=close]',cook).addEventListener('click',()=>cook.close());
 prev.addEventListener('click',()=>{if(i>0){--i;step();store.set(keys.step,i);startLabel();txt.focus();}});
 next.addEventListener('click',()=>{if(i===steps.length-1){i=0;store.set(keys.step,0);startLabel();cook.close();}else{++i;step();store.set(keys.step,i);startLabel();txt.focus();}});
 $('#print-recipe').addEventListener('click',()=>window.print());
}
const pickBox=$('[data-pick]');
if(pickBox){
 const pool=recipes.filter(r=>r.img);let last=null;const pot=$('.handi-button');const label=$('.k-spin');
 $$('[data-spin]').forEach(b=>b.addEventListener('click',()=>{
  if(!pool.length)return;let r;do{r=pool[Math.floor(Math.random()*pool.length)];}while(pool.length>1&&r===last);last=r;
  pot.classList.remove('is-spinning');void pot.offsetWidth;pot.classList.add('is-spinning');
  setTimeout(()=>{pickBox.innerHTML=card(r);pickBox.firstElementChild.classList.add('pop');sync();if(label)label.lastChild.textContent=' Spin again';},reduce?0:560);
 }));
}
if('IntersectionObserver' in window&&!reduce){
 const io=new IntersectionObserver(es=>es.forEach(en=>{if(en.isIntersecting){en.target.classList.add('in');io.unobserve(en.target);}}),{rootMargin:'0px 0px -8% 0px'});
 $$('.k-plates .k-head,.plates,.k-handi-copy,.handi-button,.k-pick,.k-table-figure,.k-table-copy,.k-notebook .k-head,.k-cards,.k-members-copy,.tickets,.recipe-body>*,.reading>section').forEach(el=>{if(el.getBoundingClientRect().top>innerHeight){el.classList.add('reveal');io.observe(el);}});
}
savedPage();sync();
})();