# coding: utf-8
"""Writes kitchen.css: the Haat & Handi design layer, loaded after every other stylesheet."""
import math
from pathlib import Path

P = Path(__file__).resolve().parents[1]


def flower(petals=12, depth=.07, n=144):
    pts = []
    for k in range(n):
        t = 2 * math.pi * k / n
        r = .5 - depth / 2 + depth / 2 * math.cos(petals * t)
        pts.append(f'{50 + 100 * r * math.cos(t):.2f}% {50 + 100 * r * math.sin(t):.2f}%')
    return 'polygon(' + ','.join(pts) + ')'


FLOWER = flower()

CSS = r'''
@font-face{font-family:Fraunces;src:url(/assets/fraunces-normal.woff2) format('woff2');font-weight:100 900;font-style:normal;font-display:swap}
@font-face{font-family:Fraunces;src:url(/assets/fraunces-italic.woff2) format('woff2');font-weight:100 900;font-style:italic;font-display:swap}
:root{
 --paper:#fff3df;--ivory:#fffaf1;--ink:#2a1a12;--muted:#68503f;--chili:#c9361f;--chili-deep:#9c2616;
 --leaf:#1d5537;--pollen:#f3b33d;--clay:#f1d4b4;--doi:#f8cbb7;--sky:#d2e6e3;--begun:#3a1631;
 --rule:#e7cfb0;--strong-rule:#2a1a12;--face:Fraunces,Georgia,serif;--radius:22px;
 --soft:"SOFT" 100,"WONK" 1;--pop:cubic-bezier(.34,1.56,.64,1);--sticker:__FLOWER__;
}
body{background:var(--paper);color:var(--ink)}
h1,h2,h3,.recipe-bar h3,.card h3,.brand,.dialog-head h2,.k-note strong,.ticket-name,.ticket-price,.index-card strong,.guide-list strong,.plan h2{font-family:var(--face);font-variation-settings:var(--soft);letter-spacing:-.015em}
h1,h2{font-weight:800;line-height:.98}
h1 em,h2 em{font-style:italic;font-weight:560;color:var(--chili)}
::selection{background:var(--pollen);color:var(--ink)}

/* ---------- shared pieces ---------- */
.gamcha{height:14px;background:
 linear-gradient(90deg,transparent 0 46%,rgba(29,85,55,.9) 46% 54%,transparent 54%) 0 0/34px 100%,
 linear-gradient(90deg,var(--chili) 0 30%,transparent 30% 70%,var(--chili) 70%) 0 0/34px 100%,
 linear-gradient(0deg,transparent 0 35%,rgba(201,54,31,.55) 35% 65%,transparent 65%) 0 0/100% 14px,var(--paper)}
.sticker{position:absolute;z-index:3;display:grid;place-items:center;width:clamp(88px,8.4vw,124px);aspect-ratio:1;clip-path:var(--sticker);
 background:var(--pollen);color:var(--ink);text-align:center;font:800 clamp(13px,1.15vw,17px)/1 var(--face);font-variation-settings:var(--soft);
 transform:rotate(-12deg);transition:transform .5s var(--pop)}
.sticker>span{display:block;padding:8px}
.sticker.s-doi{background:var(--doi)}
*:hover>.sticker,.sticker:hover{transform:rotate(8deg) scale(1.06)}
.scallop-top{position:relative}
.scallop-top::before{content:"";position:absolute;left:0;right:0;top:-15px;height:16px;pointer-events:none;
 background:radial-gradient(circle at 13px 16px,var(--sec) 12.5px,transparent 13.5px) 0 0/26px 16px repeat-x}
.arch{display:block;overflow:hidden;border-radius:999px 999px var(--radius) var(--radius);aspect-ratio:.84;background:var(--clay)}
.arch img{width:100%;height:100%;object-fit:cover;transition:transform .9s cubic-bezier(.2,.7,.2,1)}
a.arch:hover img,.arch-photo:hover img{transform:scale(1.04)}

/* buttons: one press language everywhere */
.btn{border-radius:999px;font-weight:700;border-width:2px;transition:transform .25s var(--pop),box-shadow .25s var(--pop),background .3s,color .3s,border-color .3s}
.btn.primary{background:var(--chili);color:var(--ivory);border-color:var(--ink)}
.btn.light{background:var(--ivory);color:var(--ink);border-color:var(--ink)}
.btn.outline{border-color:var(--ink);background:transparent}
.btn.primary:hover,.btn.light:hover,.btn.outline:hover{transform:translate(-2px,-3px);box-shadow:3px 4px 0 var(--ink)}
.btn.primary:hover{background:var(--chili-deep)}
.btn.light:hover{background:var(--pollen)}
.btn.outline:hover{background:var(--ivory)}
.btn:active{transform:translate(0,0)!important;box-shadow:none!important}
.text-link{color:var(--chili-deep)}
.text-link:hover{text-decoration:underline wavy var(--pollen) 2px;text-underline-offset:6px}

/* ---------- header ---------- */
.header{position:relative;background:var(--paper);border-bottom:2px solid var(--ink)}
.header::before{content:"";display:block;height:8px;background:inherit;
 background-image:linear-gradient(90deg,transparent 0 46%,rgba(29,85,55,.9) 46% 54%,transparent 54%),linear-gradient(90deg,var(--chili) 0 30%,transparent 30% 70%,var(--chili) 70%);background-size:34px 100%}
.brand{font-weight:800;font-size:21px;color:var(--chili);line-height:.9}
.brand .logo{transition:transform .6s var(--pop)}
.brand:hover .logo{transform:rotate(-18deg) scale(1.08)}
.desktop-nav a{position:relative;font-weight:650}
.desktop-nav a::after{content:"";position:absolute;left:0;right:0;bottom:8px;height:6px;background:url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 20 6'%3E%3Cpath d='M0 3q2.5-3 5 0t5 0 5 0 5 0' fill='none' stroke='%23f3b33d' stroke-width='2'/%3E%3C/svg%3E") 0 0/20px 6px repeat-x;transform:scaleX(0);transform-origin:left;transition:transform .35s var(--pop)}
.desktop-nav a:hover::after,.desktop-nav a[aria-current=page]::after{transform:scaleX(1)}
.desktop-nav a:hover{color:var(--ink)}
.account-nav a[data-signup-link]{background:var(--chili);color:var(--ivory);border:2px solid var(--ink);border-radius:999px;padding:0 16px;min-height:40px;transition:transform .25s var(--pop),box-shadow .25s var(--pop)}
.account-nav a[data-signup-link]:hover{color:var(--ivory);transform:translate(-2px,-2px);box-shadow:3px 3px 0 var(--ink)}
.account-nav .member-link{border-bottom:3px solid var(--pollen);color:var(--ink)}
.nav-actions .saved-trigger{border:2px solid var(--ink)}

/* ---------- hero ---------- */
.k-hero{display:grid;grid-template-columns:minmax(0,1.08fr) minmax(0,.92fr);gap:clamp(32px,5vw,80px);align-items:center;padding-block:clamp(36px,5vw,72px) clamp(56px,6vw,96px)}
.k-kicker{display:inline-flex;gap:8px;align-items:center;background:var(--ivory);border:2px solid var(--ink);border-radius:999px;padding:6px 14px;font-size:13px;font-weight:700;transform:rotate(-2deg)}
.k-kicker [lang=bn]{color:var(--chili)}
.k-hero h1{font-size:clamp(50px,6.7vw,106px);margin:22px 0 20px;color:var(--ink)}
.k-hero h1 .amp{font-style:normal;font-weight:600;color:var(--chili)}
.k-hero h1 em{text-decoration:underline wavy var(--pollen) .07em;text-underline-offset:.14em;text-decoration-skip-ink:none}
.k-lede{max-width:44ch;font-size:clamp(16px,1.3vw,19px);color:var(--muted);margin-bottom:26px}
.k-search{max-width:560px;border:2px solid var(--ink);background:var(--ivory);box-shadow:5px 6px 0 var(--ink);transition:box-shadow .25s,transform .25s}
.k-search:focus-within{outline:0;transform:translate(-1px,-1px);box-shadow:7px 8px 0 var(--chili)}
.k-try{display:flex;flex-wrap:wrap;align-items:center;gap:8px;margin-top:20px;font-size:14px}
.k-try span{font-weight:700;margin-right:2px}
.k-try a{display:inline-flex;align-items:center;min-height:36px;padding:0 13px;border-radius:999px;background:var(--ivory);border:1.5px dashed var(--ink);font-weight:600;transition:transform .25s var(--pop),background .25s}
.k-try a:nth-child(2n){transform:rotate(-2deg)}.k-try a:nth-child(3n){transform:rotate(2deg)}
.k-try a:hover{background:var(--pollen);transform:rotate(0) translateY(-3px);border-style:solid}
.k-hero-figure{position:relative;max-width:520px;justify-self:center;width:100%}
.arch-back{position:absolute;inset:18px -18px -18px 18px;background:var(--leaf);transform:rotate(4deg)}
.arch-photo{position:relative;border:2px solid var(--ink)}
.s-hero{top:6%;left:-34px}
.k-note{position:absolute;right:-22px;bottom:9%;z-index:2;max-width:250px;background:var(--ivory);border:2px solid var(--ink);border-radius:16px;padding:12px 16px;transform:rotate(3deg);box-shadow:4px 5px 0 var(--ink)}
.k-note small{display:block;font-size:11px;font-weight:700;letter-spacing:.1em;text-transform:uppercase;color:var(--chili-deep)}
.k-note a{display:block;margin:2px 0}.k-note strong{font-size:26px;font-weight:800}
.k-note [lang=bn]{color:var(--muted);font-size:15px}
.k-note-meta{display:block;font-size:13px;color:var(--muted)}

/* ---------- marquee ---------- */
.marquee{background:var(--pollen);border-block:2px solid var(--ink);overflow:hidden}
.marquee-track{display:flex;width:max-content;animation:k-marquee 42s linear infinite}
.marquee:hover .marquee-track{animation-play-state:paused}
.marquee ul{display:flex;margin:0;padding:0;list-style:none}
.marquee li{display:flex;align-items:center;gap:28px;padding:14px 14px 14px 0;font:italic 600 clamp(24px,2.6vw,38px)/1 var(--face);font-variation-settings:var(--soft);white-space:nowrap}
.marquee li[lang=bn]{font-family:Bengali,var(--body);font-style:normal;font-weight:500}
.marquee li::after{content:"";width:22px;height:22px;flex:none;clip-path:var(--sticker);background:var(--chili)}
@keyframes k-marquee{to{transform:translateX(-50%)}}

/* ---------- section heads ---------- */
.k-head{display:flex;justify-content:space-between;align-items:end;gap:20px;flex-wrap:wrap;margin-bottom:clamp(28px,3vw,44px)}
.k-head h2{font-size:clamp(42px,5.2vw,78px)}
.k-head p{max-width:34ch;color:var(--muted)}

/* ---------- plates ---------- */
.k-plates{padding-block:clamp(64px,7vw,104px);background:var(--paper)}
.plates{display:grid;grid-template-columns:repeat(6,minmax(0,1fr));gap:clamp(10px,1.6vw,24px);margin-bottom:clamp(40px,5vw,64px)}
.plate{display:grid;justify-items:center;gap:12px;padding:6px 0;font-weight:700;font-size:15px;color:var(--ink)}
.plate-disc{position:relative;display:grid;place-items:center;width:min(100%,128px);aspect-ratio:1;border-radius:50%;border:2px solid var(--ink);
 box-shadow:inset 0 0 0 9px rgba(255,250,241,.55),0 8px 0 -2px rgba(42,26,18,.16);transition:transform .45s var(--pop),box-shadow .3s}
.plate .dish{width:48%;height:auto;color:var(--ink);stroke-width:1.9}
.p-turmeric .plate-disc{background:var(--pollen)}.p-doi .plate-disc{background:var(--doi)}.p-sky .plate-disc{background:var(--sky)}
.p-leaf .plate-disc{background:#bcd7b7}.p-clay .plate-disc{background:var(--clay)}
.plate:hover .plate-disc{transform:translateY(-8px) rotate(-14deg)}
.plate[aria-pressed=true] .plate-disc{box-shadow:inset 0 0 0 9px rgba(255,250,241,.55),0 0 0 5px var(--paper),0 0 0 8px var(--chili)}
.plate[aria-pressed=true] .plate-name{text-decoration:underline wavy var(--chili) 2px;text-underline-offset:6px}
.plate:focus-visible{outline:0}.plate:focus-visible .plate-disc{outline:3px solid var(--ink);outline-offset:6px}
.recipe-bar h3{font-size:clamp(28px,3vw,44px);font-weight:750}

/* ---------- recipe cards ---------- */
.recipe-grid{gap:clamp(28px,3vw,40px) clamp(14px,2vw,28px)}
.card{border-bottom:0;padding-bottom:0}
.card .card-img{border-radius:var(--radius);border:2px solid var(--ink);aspect-ratio:1.08;transition:transform .45s var(--pop),box-shadow .3s}
.card:hover .card-img{transform:rotate(-1.6deg) translateY(-4px);box-shadow:5px 7px 0 var(--ink)}
.card:nth-child(2n):hover .card-img{transform:rotate(1.6deg) translateY(-4px)}
.card .card-img:hover img{transform:scale(1.05)}
.card-save{top:12px;right:12px;width:48px;height:48px;border:2px solid var(--ink);background:var(--ivory);box-shadow:none;clip-path:var(--sticker);border-radius:0;transition:transform .4s var(--pop),background .25s}
.card-save:hover{transform:rotate(20deg) scale(1.08);background:var(--pollen)}
.card-save[aria-pressed=true]{background:var(--chili);color:var(--ivory)}
.card-save[aria-pressed=true] .icon{fill:currentColor}
.card-meta{display:inline-flex;margin:14px 0 6px;padding:4px 10px;border-radius:999px;background:var(--clay);color:var(--ink);font-size:11px;letter-spacing:.06em}
.card h3{font-size:clamp(22px,2.1vw,30px);font-weight:700;line-height:1.05}
.card h3 a:hover{color:var(--chili)}
.card-bn{font-size:14px}
.card.pop{animation:k-pop .55s var(--pop) both}
@keyframes k-pop{from{opacity:0;transform:translateY(18px) rotate(-2deg)}}

/* ---------- spin the handi ---------- */
.k-handi{--sec:var(--pollen);background:var(--pollen);padding-block:clamp(64px,7vw,104px);border-top:0}
.k-handi-grid{display:grid;grid-template-columns:minmax(0,1fr) minmax(180px,.7fr) minmax(0,1fr);gap:clamp(20px,4vw,56px);align-items:center}
.k-handi h2{font-size:clamp(40px,4.6vw,70px)}
.k-handi h2 em{color:var(--chili-deep)}
.k-handi-copy p{margin:16px 0 24px;font-size:18px}
.handi-button{display:block;width:100%;max-width:300px;justify-self:center;color:var(--ink);border-radius:50%}
.handi-art{width:100%;height:auto;overflow:visible}
.handi-pot{transform-origin:110px 200px;transition:transform .4s var(--pop)}
.handi-button:hover .handi-pot{transform:rotate(-6deg)}
.handi-steam path{animation:k-steam 2.8s ease-in-out infinite;transform-box:fill-box;transform-origin:bottom}
.handi-steam path:nth-child(2){animation-delay:.4s}.handi-steam path:nth-child(3){animation-delay:.8s}
@keyframes k-steam{0%,100%{opacity:.35;transform:translateY(4px)}50%{opacity:1;transform:translateY(-6px)}}
.is-spinning .handi-pot{animation:k-wobble .9s var(--pop)}
@keyframes k-wobble{0%{transform:rotate(0)}20%{transform:rotate(-16deg)}40%{transform:rotate(13deg)}60%{transform:rotate(-9deg)}80%{transform:rotate(5deg)}100%{transform:rotate(0)}}
.k-pick{min-height:300px;display:grid;align-items:center}
.k-pick-empty{display:grid;place-items:center;min-height:300px;border:2px dashed var(--ink);border-radius:var(--radius);font:italic 600 22px/1.2 var(--face);padding:24px;text-align:center}
.k-pick .card{background:var(--ivory);border:2px solid var(--ink);border-radius:calc(var(--radius) + 6px);padding:12px 12px 16px;box-shadow:6px 7px 0 var(--ink)}
.k-pick .card-meta{background:var(--doi)}

/* ---------- table (heritage) ---------- */
.k-table{--sec:var(--leaf);background:var(--leaf);color:var(--ivory);padding-block:clamp(72px,8vw,120px);overflow:hidden}
.k-table-grid{display:grid;grid-template-columns:minmax(0,.85fr) minmax(0,1.15fr);gap:clamp(32px,6vw,96px);align-items:center}
.k-table-figure{position:relative;max-width:460px}
.k-table-figure .arch{border:2px solid var(--ivory)}
.s-table{right:-26px;bottom:12%;top:auto;transform:rotate(10deg)}
.k-table-copy .k-big-bn{font-family:Bengali,var(--body);font-weight:500;font-size:clamp(56px,8vw,128px);line-height:1;color:transparent;-webkit-text-stroke:1.5px rgba(243,179,61,.75);margin-bottom:-.15em;white-space:nowrap}
.k-table h2{font-size:clamp(42px,5vw,76px);color:var(--ivory)}
.k-table h2 em{color:var(--pollen)}
.k-table-copy>p{max-width:46ch;margin:18px 0 22px;font-size:18px;color:#f4e9d6}
.k-chip-row{display:flex;flex-wrap:wrap;gap:10px;margin:0 0 28px;padding:0;list-style:none}
.k-chip-row a{display:inline-flex;align-items:center;min-height:44px;padding:0 16px;border:2px solid var(--ivory);border-radius:999px;font-weight:650;transition:background .25s,color .25s,transform .3s var(--pop)}
.k-chip-row a:hover{background:var(--ivory);color:var(--leaf);transform:rotate(-3deg)}
.k-table .btn.light:hover{box-shadow:3px 4px 0 var(--pollen)}

/* ---------- notebook ---------- */
.k-notebook{padding-block:clamp(72px,8vw,120px)}
.k-cards{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:clamp(14px,2vw,28px);align-items:stretch}
.index-card{position:relative;display:flex;flex-direction:column;gap:10px;min-height:300px;padding:38px 22px 22px;border:2px solid var(--ink);border-radius:6px 6px 18px 18px;transform:rotate(-1.4deg);transition:transform .45s var(--pop),box-shadow .3s}
.index-card:nth-child(2){transform:rotate(1.2deg)}.index-card:nth-child(3){transform:rotate(-.6deg)}
.index-card:hover{transform:rotate(0) translateY(-8px);box-shadow:6px 8px 0 var(--ink)}
.c-turmeric{background:var(--pollen)}.c-doi{background:var(--doi)}.c-paper{background:var(--ivory);background-image:repeating-linear-gradient(transparent 0 31px,#e9d4ba 31px 32px)}
.card-tab{position:absolute;top:-16px;left:18px;padding:3px 14px;border:2px solid var(--ink);border-radius:10px 10px 0 0;background:inherit;font-size:12px;font-weight:800;letter-spacing:.08em;text-transform:uppercase}
.index-card .dish{width:52px;height:52px;color:var(--chili-deep)}
.index-card strong{font-size:clamp(26px,2.3vw,34px);font-weight:800;line-height:1}
.index-card small{font-size:15px;color:var(--ink);opacity:.85}
.card-go{margin-top:auto;display:grid;place-items:center;width:46px;height:46px;border-radius:50%;background:var(--ink);color:var(--ivory);transition:transform .4s var(--pop)}
.index-card:hover .card-go{transform:rotate(-45deg)}
.polaroid{display:block;background:#fff;padding:12px 12px 0;border:2px solid var(--ink);transform:rotate(2.4deg);transition:transform .45s var(--pop),box-shadow .3s}
.polaroid img{aspect-ratio:.9;object-fit:cover;object-position:center 30%}
.polaroid span{display:flex;align-items:center;justify-content:center;gap:8px;min-height:56px;font:italic 600 21px/1 var(--face)}
.polaroid:hover{transform:rotate(0) translateY(-8px);box-shadow:6px 8px 0 var(--ink)}

/* ---------- members ---------- */
.k-members{--sec:var(--begun);background:var(--begun);color:var(--ivory);padding-block:clamp(72px,8vw,112px)}
.k-members-grid{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1fr);gap:clamp(32px,5vw,80px);align-items:center}
.k-members h2{font-size:clamp(40px,4.8vw,72px);color:var(--ivory)}
.k-members h2 em{color:var(--doi)}
.k-members-copy p{max-width:44ch;margin:18px 0 26px;font-size:18px;color:#ecdde6}
.k-members-actions{display:flex;flex-wrap:wrap;align-items:center;gap:12px 24px}
.k-members .text-link{color:var(--doi)}
.tickets{display:grid;gap:22px}
.ticket{position:relative;display:grid;grid-template-columns:1fr auto;gap:4px 18px;padding:22px 30px;background:var(--ivory);color:var(--ink);border-radius:14px;
 -webkit-mask:radial-gradient(circle 13px at 0 50%,transparent 98%,#000) left/51% 100% no-repeat,radial-gradient(circle 13px at 100% 50%,transparent 98%,#000) right/51% 100% no-repeat;
 mask:radial-gradient(circle 13px at 0 50%,transparent 98%,#000) left/51% 100% no-repeat,radial-gradient(circle 13px at 100% 50%,transparent 98%,#000) right/51% 100% no-repeat;
 transition:transform .45s var(--pop)}
.ticket:hover{transform:rotate(-1.5deg) translateX(6px)}
.ticket-hot{background:var(--pollen)}
.ticket-name{font-size:clamp(30px,3vw,44px);font-weight:800}
.ticket-price{align-self:center;font-size:clamp(24px,2.2vw,32px);font-weight:700;text-align:right}
.ticket-price small{font:600 14px var(--body)}
.ticket-perk{grid-column:1/-1;border-top:2px dashed var(--ink);padding-top:10px;font-size:14px}
.s-ticket{top:-34px;right:22px;width:86px}
.ticket-hot{-webkit-mask:none;mask:none;border:2px solid var(--ink);overflow:visible}

/* ---------- footer ---------- */
.footer{--sec:var(--chili-deep);background:var(--chili-deep)}
.footer-wordmark{font-family:Bengali,var(--body);font-weight:500;font-size:clamp(54px,11vw,170px);line-height:1.15;color:var(--pollen);white-space:nowrap;overflow:hidden;margin-bottom:clamp(28px,4vw,56px)}
.footer h2{font-size:clamp(40px,5vw,72px)}
.footer h2 em{color:var(--pollen)}
.footer .btn.light:hover{box-shadow:3px 4px 0 var(--ink)}

/* ---------- inner pages ---------- */
.page-head h1,.recipe-lead h1{font-family:var(--face);font-variation-settings:var(--soft);font-weight:800;letter-spacing:-.02em}
.page-head h1::after{content:"";display:block;width:132px;height:12px;margin-top:14px;background:url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 22 12'%3E%3Cpath d='M0 6q2.75-6 5.5 0t5.5 0 5.5 0 5.5 0' fill='none' stroke='%23f3b33d' stroke-width='3.2'/%3E%3C/svg%3E") 0 0/22px 12px repeat-x}
.recipe-photo{position:relative}
.recipe-photo img{border-radius:999px 999px var(--radius) var(--radius)!important;border:2px solid var(--ink);aspect-ratio:.9!important;object-fit:cover}
.s-recipe{top:4%;left:-24px}
.facts{gap:12px!important}
.facts>div{background:var(--ivory);border:2px solid var(--ink);border-radius:14px;padding:10px 14px;transform:rotate(-1deg)}
.facts>div:nth-child(2){transform:rotate(1deg);background:var(--doi)}
.facts dt{font-size:11px;letter-spacing:.08em;text-transform:uppercase;font-weight:700;color:var(--chili-deep)}
.facts dd{font:700 22px/1.1 var(--face);font-variation-settings:var(--soft);margin:2px 0 0}
.ingredient-panel{background:var(--ivory)!important;border:2px solid var(--ink)!important;border-radius:6px 6px 22px 22px!important;
 background-image:linear-gradient(var(--chili),var(--chili)),repeating-linear-gradient(transparent 0 43px,#ecd8bf 43px 44px)!important;background-size:100% 6px,auto!important;background-repeat:no-repeat,repeat!important;box-shadow:6px 7px 0 var(--ink)}
.ingredient-panel h2,.method h2{font-size:clamp(34px,3.4vw,50px)}
.ingredient-row{border-radius:10px}
.ingredient-row input{width:22px;height:22px;accent-color:var(--chili)}
.ingredient-row:has(:checked) span{text-decoration:line-through wavy var(--chili) 1.5px;color:var(--muted)}
.step-list>li{padding-block:18px!important;border-bottom:2px dashed var(--rule)!important}
.step-list>li:has(> .step-number){grid-template-columns:52px minmax(0,1fr)!important;gap:16px!important;align-items:start!important}
.step-number{display:grid;place-items:center;width:46px;height:46px;border-radius:50%;background:var(--pollen);border:2px solid var(--ink);font:800 18px/1 var(--face)!important;color:var(--ink)!important;clip-path:var(--sticker)}
.step-list>li:hover .step-number{animation:k-wobble .7s var(--pop)}
.guide-cards a,.guide-list a{transition:transform .35s var(--pop),background .25s}
.guide-cards a:hover{transform:translateX(6px)}
.archive-list a:hover{background:var(--ivory)}
.library-tabs [aria-current=page]{background:var(--pollen)!important;border-color:var(--ink)!important}
.toolbar .search,#library-form .search{border:2px solid var(--ink);box-shadow:4px 5px 0 var(--ink);background:var(--ivory)}
.toolbar select{border:2px solid var(--ink);border-radius:999px;min-height:48px;padding-inline:16px;background:var(--ivory)}
.contents{border-block:2px dashed var(--rule)}
.reading h2{font-size:clamp(28px,3vw,42px)}
.cook-dialog{border:2px solid var(--ink)!important;border-radius:28px!important;box-shadow:8px 9px 0 var(--ink)}
.cook-step{font-family:var(--face)!important;font-variation-settings:var(--soft);font-weight:500!important}
dialog{border:2px solid var(--ink);box-shadow:6px 7px 0 var(--ink)}
.toast{background:var(--ink);border:2px solid var(--pollen);border-radius:999px}
#site-loader{background:var(--pollen)!important;color:var(--ink)!important}
#site-loader .loader-art span{font-family:var(--face);font-variation-settings:var(--soft)}

/* ---------- account / auth ---------- */
.au-split{align-items:center}
.au-entry{position:relative;background:var(--ivory);border:2px solid var(--ink);border-radius:28px;padding:clamp(26px,4vw,48px)!important;box-shadow:8px 9px 0 var(--ink);overflow:hidden}
.au-entry::before{content:"";position:absolute;left:0;right:0;top:0;height:12px;background-image:linear-gradient(90deg,transparent 0 46%,rgba(29,85,55,.9) 46% 54%,transparent 54%),linear-gradient(90deg,var(--chili) 0 30%,transparent 30% 70%,var(--chili) 70%);background-size:34px 100%;border-bottom:2px solid var(--ink)}
.au-entry h1{font-family:var(--face);font-variation-settings:var(--soft);font-weight:800;color:var(--ink)!important;letter-spacing:-.02em}
.au-kicker{color:var(--chili-deep)!important}
.au-input{border:2px solid var(--ink)!important;border-radius:14px!important;background:#fff!important;overflow:hidden;transition:box-shadow .2s}
.au-input input{border:0!important;border-radius:0!important;background:transparent!important;box-shadow:none!important;min-height:50px;outline:0!important}
.au-input:focus-within{box-shadow:4px 4px 0 var(--pollen)}
.au-input:has([aria-invalid=true]){border-color:var(--chili)!important;box-shadow:4px 4px 0 var(--doi)}
.au-input [data-show]{border:0!important;border-left:2px dashed var(--rule)!important;border-radius:0!important;background:transparent!important}
.au-submit{width:100%;justify-content:center;min-height:54px}
.au-photo{display:block;overflow:hidden;border-radius:999px 999px var(--radius) var(--radius)!important;border:2px solid var(--ink);aspect-ratio:.9}
.au-photo img{height:100%;object-fit:cover}
.au-aside{position:relative}
.au-aside figure{position:relative}
.au-panel{background:var(--ivory);border:2px solid var(--ink)!important;border-radius:22px;padding:24px!important;box-shadow:5px 6px 0 var(--ink)}
.au-receipt{background:var(--pollen);border:2px solid var(--ink);border-radius:20px;padding:22px}
.plans .plan{position:relative}
.plan h2{font-weight:800}

/* ---------- reveal ---------- */
.reveal{opacity:0;translate:0 28px;transition:opacity .7s ease,translate .8s var(--pop)}
.reveal.in{opacity:1;translate:0 0}

/* ---------- responsive ---------- */
@media(max-width:1100px){.k-handi-grid{grid-template-columns:minmax(0,1fr) minmax(0,1fr)}.k-handi-copy{grid-column:1/-1}.k-cards{grid-template-columns:repeat(2,minmax(0,1fr))}}
@media(max-width:860px){
 .k-hero,.k-table-grid,.k-members-grid{grid-template-columns:minmax(0,1fr)}
 .k-hero-figure{max-width:420px;margin-top:20px}
 .k-table-figure{max-width:380px}
 .plates{display:flex;overflow-x:auto;scroll-snap-type:x mandatory;scroll-padding-inline:var(--edge);gap:16px;padding:12px 4px 18px;margin-inline:calc(var(--edge) * -1);padding-inline:var(--edge);scrollbar-width:none}
 .plates::-webkit-scrollbar{display:none}
 .plate{flex:0 0 108px;scroll-snap-align:start}
 .plate-disc{width:100px}
}
@media(max-width:600px){
 .k-hero h1{font-size:clamp(42px,12.5vw,64px)}
 .k-note{right:-6px;bottom:-26px;max-width:220px}
 .arch-back{inset:12px -8px -12px 10px}
 .k-hero{overflow-x:clip}
 .s-hero{left:-10px;top:-12px}
 .k-search{box-shadow:4px 5px 0 var(--ink)}
 .k-handi-grid{grid-template-columns:minmax(0,1fr)}
 .handi-button{max-width:200px}
 .k-cards{grid-template-columns:minmax(0,1fr)}
 .index-card{min-height:0}
 .polaroid{max-width:300px;justify-self:center;width:100%}
 .s-table{right:-8px}
 .ticket{padding:18px 24px;grid-template-columns:minmax(0,1fr)}
 .ticket-price{text-align:left}
 .s-ticket{top:-26px;right:14px;width:72px}
 .s-recipe{left:-8px;top:-10px}
 .au-entry{box-shadow:5px 6px 0 var(--ink)}
}
@media(prefers-reduced-motion:reduce){
 .marquee-track{animation:none;flex-wrap:wrap;width:auto}.marquee ul[aria-hidden]{display:none}.marquee ul{flex-wrap:wrap;justify-content:center}
 .handi-steam path,.is-spinning .handi-pot,.card.pop{animation:none}
 .reveal{opacity:1;translate:none}
 .sticker,.plate-disc,.index-card,.polaroid,.ticket,.card .card-img,.btn{transition:none}
}
@media print{.marquee,.k-handi,.sticker,.gamcha,.header::before{display:none!important}.ingredient-panel{box-shadow:none;background:#fff!important}}
'''

(P / 'kitchen.css').write_text(CSS.replace('__FLOWER__', FLOWER).strip() + '\n', encoding='utf-8')
print('kitchen.css', (P / 'kitchen.css').stat().st_size, 'bytes')