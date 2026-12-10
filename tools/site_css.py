import re
# coding: utf-8
"""Writes /site.css: the single stylesheet for the whole site."""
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


CSS = r'''
/* ============ fonts ============ */
@font-face{font-family:Fraunces;src:url(/assets/fraunces-normal.woff2) format('woff2');font-weight:100 900;font-style:normal;font-display:swap}
@font-face{font-family:Fraunces;src:url(/assets/fraunces-italic.woff2) format('woff2');font-weight:100 900;font-style:italic;font-display:swap}
@font-face{font-family:DM;src:url(/assets/dm-sans.woff2) format('woff2');font-weight:400 700;font-display:swap}
@font-face{font-family:"Baloo Bn";src:url(/assets/baloo-bn.woff2) format('woff2');font-weight:400 800;font-display:swap;unicode-range:U+0951-0952,U+0964-0965,U+0980-09FE,U+1CD0,U+1CD2,U+1CD5-1CD6,U+1CD8,U+1CE1,U+1CEA,U+1CED,U+1CF2,U+1CF5-1CF7,U+200C-200D,U+20B9,U+25CC,U+A8F1}
@font-face{font-family:"Noto Bn";src:url(/assets/noto-bengali.woff2) format('woff2');font-weight:100 900;font-display:swap;unicode-range:U+0951-0952,U+0964-0965,U+0980-09FE,U+1CD0,U+1CD2,U+1CD5-1CD6,U+1CD8,U+1CE1,U+1CEA,U+1CED,U+1CF2,U+1CF5-1CF7,U+200C-200D,U+20B9,U+25CC,U+A8F1}

/* ============ tokens ============ */
:root{
 --paper:#fff3df;--paper-2:#fbe7c8;--ivory:#fffaf1;--white:#fff;--ink:#2a1a12;--muted:#6b5242;--line:#ead5b8;
 --chili:#c9361f;--orange:#d9601a;--orange-soft:#fbded3;--chili-deep:#9c2616;--sun:#f3b33d;--sun-2:#ffc552;--doi:#f8cbb7;--sky:#d2e6e3;--leaf:#1d5537;--leaf-deep:#163f2a;--leaf-2:#bcd7b7;--clay:#f1d4b4;--begun:#3a1631;
 --on-dark:#efe6d2;--on-dark-2:#cfdccf;
 --display:Fraunces,"Baloo Bn",Georgia,serif;--body:DM,"Noto Bn",system-ui,-apple-system,sans-serif;--soft:"SOFT" 100,"WONK" 1;
 --wrap:1280px;--gutter:48px;--sec:120px;--sec-tight:64px;--hero-pt:72px;--hero-pb:104px;--ph-pt:44px;--ph-pb:72px;--rh-pb:80px;--head-gap:48px;--grid-y:44px;--grid-x:28px;--split-gap:96px;
 --s1:4px;--s2:8px;--s3:12px;--s4:16px;--s5:24px;--s6:32px;--s7:48px;--s8:64px;
 --r-sm:12px;--r:20px;--r-lg:20px;--bw:2px;--lift:4px 5px 0 var(--ink);--lift-lg:7px 8px 0 var(--ink);
 --pop:cubic-bezier(.34,1.56,.64,1);--ease:cubic-bezier(.2,.7,.2,1);--sticker:__FLOWER__;
 --h-display:round(clamp(46px,6.4vw,100px),1px);--h1:round(clamp(40px,5vw,72px),1px);--h2:round(clamp(32px,3.8vw,54px),1px);--h3:round(clamp(21px,1.8vw,26px),1px);
 --header-h:76px;
}
/* ============ base ============ */
*,*::before,*::after{box-sizing:border-box}
html{scroll-behavior:smooth;scroll-padding-top:calc(var(--header-h) + 16px);-webkit-text-size-adjust:100%}
body{margin:0;background:var(--paper);color:var(--ink);font:400 17px/1.6 var(--body);-webkit-font-smoothing:antialiased;overflow-x:clip}
img{display:block;max-width:100%;height:auto}
a{color:inherit;text-decoration:none}
button,input,select,textarea{font:inherit;color:inherit}
button{cursor:pointer;background:none;border:0;padding:0}
h1,h2,h3,p,ul,ol,dl,dd,figure{margin:0}
ul,ol{padding:0;list-style:none}
h1,h2,h3{font-family:var(--display);font-variation-settings:var(--soft);font-weight:800;line-height:1.04;letter-spacing:-.018em;text-wrap:balance}
h1{font-size:var(--h1)}h2{font-size:var(--h2)}h3{font-size:var(--h3);line-height:1.15;font-weight:700}
h1 em,h2 em,h3 em{font-style:italic;font-weight:560;color:var(--chili)}
p{text-wrap:pretty}
::selection{background:var(--sun);color:var(--ink)}
:focus-visible{outline:3px solid var(--chili);outline-offset:3px;border-radius:8px}
:is(.page-hero,.band-leaf,.band-begun,.site-footer,.auth-page) :focus-visible{outline-color:var(--sun)}
[hidden]{display:none!important}
.sr-only{position:absolute;width:1px;height:1px;overflow:hidden;clip-path:inset(50%);white-space:nowrap}
.skip{position:fixed;z-index:60;left:12px;top:-60px;background:var(--ink);color:var(--ivory);padding:10px 16px;border-radius:999px;transition:top .2s}
.skip:focus{top:12px}
.sprite{position:absolute;width:0;height:0;overflow:hidden}
.wrap{width:min(100% - 2 * var(--gutter),var(--wrap));margin-inline:auto}
.icon{width:20px;height:20px;flex:none;fill:none;stroke:currentColor;stroke-width:1.8;stroke-linecap:round;stroke-linejoin:round}
.dish{width:44px;height:44px;flex:none;fill:none;stroke:currentColor;stroke-width:1.7;stroke-linecap:round;stroke-linejoin:round}
.eyebrow{display:block;font:700 12px/1.3 var(--body);letter-spacing:.12em;text-transform:uppercase;color:var(--chili-deep)}
.eyebrow-light{color:var(--sun)}
.lede{font-size:round(clamp(17px,1.35vw,20px),1px);line-height:1.55;color:var(--muted);max-width:54ch}
.fine{font-size:14px;color:var(--muted)}.center{text-align:center}
.prose p+p{margin-top:var(--s4)}
.prose a:not(.btn),.lede a{color:inherit;text-decoration:underline;text-decoration-thickness:1.5px;text-underline-offset:3px}

/* ============ language ============ */
html:not([data-lang=bn]) .l-bn,html[data-lang=bn] .l-en{display:none!important}
html[data-lang=bn] body{line-height:1.72}
html[data-lang=bn] :is(h1,h2,h3,.brand-text,.ticket-name,.plan-price,.stat-num,.note-card strong,.index-card strong,.marquee li,.sheet-nav a,.foot-cta h2){letter-spacing:0;line-height:1.28}
html[data-lang=bn] :is(h1,h2) .l-bn{font-size:round(.86em,1px)}
html[data-lang=bn] .foot-col h2 .l-bn{font-size:14px}
html[data-lang=bn] :is(h1,h2,h3) em,html[data-lang=bn] .marquee li{font-style:normal}
html[data-lang=bn] h1 em{font-weight:700}
html[data-lang=bn] .eyebrow,html[data-lang=bn] .card-meta,html[data-lang=bn] .foot-col h2,html[data-lang=bn] .card-tab,html[data-lang=bn] .fact dt{letter-spacing:0;text-transform:none;font-size:13px}
.lang-switch{position:relative;display:inline-grid;grid-template-columns:1fr 1fr;padding:3px;border:1.5px solid var(--ink);border-radius:999px;background:var(--ivory);flex:none}
.lang-switch button{position:relative;z-index:1;min-width:42px;height:34px;padding:0 10px;border-radius:999px;font:700 13px/1 var(--body);transition:color .25s}
.lang-switch button[lang=bn]{font-size:14px}
.lang-switch button[aria-pressed=true]{color:var(--ivory)}
.lang-switch button:not([aria-pressed=true]):hover{color:var(--chili)}
.lang-thumb{position:absolute;top:3px;bottom:3px;left:3px;width:calc(50% - 3px);border-radius:999px;background:var(--ink);transition:transform .45s var(--pop)}
html[data-lang=bn] .lang-thumb{transform:translateX(100%)}
.lang-note{display:flex;align-items:center;gap:var(--s2);margin:0 0 var(--s3);padding:10px 14px;border-radius:var(--r-sm);background:var(--sky);font-size:14px;line-height:1.45}
.lang-note .icon{width:18px;height:18px}

/* ============ buttons, links, chips ============ */
.btn{display:inline-flex;align-items:center;justify-content:center;gap:8px;min-height:48px;padding:0 22px;border:var(--bw) solid var(--ink);border-radius:999px;font:700 15px/1 var(--body);white-space:nowrap;
 transition:transform .25s var(--pop),box-shadow .25s var(--pop),background .25s,color .25s,border-color .25s}
.btn .icon{width:18px;height:18px}
.btn:hover{transform:translate(-2px,-3px);box-shadow:var(--lift)}
.btn:active{transform:none;box-shadow:none}
.btn-primary{background:var(--chili);color:var(--ivory)}.btn-primary:hover{background:var(--chili-deep)}
.btn-outline{background:transparent}.btn-outline:hover{background:var(--ivory)}
.btn-light{background:var(--ivory);color:var(--ink)}.btn-light:hover{background:var(--sun)}
.btn-sun{background:var(--sun);color:var(--ink)}.btn-sun:hover{background:var(--sun-2)}
.btn-ghost-light{background:transparent;color:var(--ivory);border-color:var(--ivory)}.btn-ghost-light:hover{background:var(--ivory);color:var(--ink);border-color:var(--ink)}
.btn-sm{min-height:40px;padding:0 16px;font-size:14px}.btn-lg{min-height:56px;padding:0 28px;font-size:16px}
.btn-block{width:100%}
.btn[disabled],.btn[aria-busy=true]{opacity:.6;pointer-events:none}
.tool-btn{position:relative;display:inline-grid;place-items:center;width:44px;height:44px;border-radius:50%;transition:background .2s,transform .3s var(--pop),color .2s}
.tool-btn:hover{background:var(--paper-2)}
.tool-btn .icon{width:24px;height:24px}
.tool-btn:active{transform:scale(.92)}
.tool-outline{border:var(--bw) solid var(--ink);width:48px;height:48px}
.tool-light{border-color:var(--ivory);color:var(--ivory)}.tool-light:hover{background:var(--ivory);color:var(--ink)}
.link-arrow{display:inline-flex;align-items:center;gap:8px;min-height:44px;font-weight:700;color:var(--chili-deep);text-decoration:underline;text-decoration-color:transparent;text-decoration-thickness:2px;text-underline-offset:6px;transition:text-decoration-color .2s}
.link-arrow .icon{width:18px;height:18px;transition:transform .3s var(--pop)}
.link-arrow:hover{text-decoration-color:currentColor}.link-arrow:hover .icon:last-child{transform:translateX(4px)}
.link-light{color:var(--sun)}
.chip-row{display:flex;flex-wrap:wrap;align-items:center;gap:var(--s2)}
.chip-label{font-size:14px;font-weight:700;margin-right:var(--s1)}
.chip{display:inline-flex;align-items:center;gap:8px;min-height:40px;padding:0 16px;border:1.5px solid var(--ink);border-radius:999px;background:var(--ivory);font-size:14px;font-weight:600;white-space:nowrap;transition:background .2s,transform .3s var(--pop),color .2s}
.chip .icon{width:17px;height:17px;color:var(--chili)}
.chip:hover{background:var(--sun);transform:translateY(-2px)}
.chip[aria-current=page]{background:var(--ink);color:var(--ivory)}.chip[aria-current=page] .icon{color:var(--sun)}
.chip-dash{min-height:36px;border-style:dashed;background:transparent}
.chips-light .chip{background:transparent;border-color:var(--ivory);color:var(--ivory)}.chips-light .chip:hover{background:var(--ivory);color:var(--leaf)}
.actions{display:flex;flex-wrap:wrap;align-items:center;gap:var(--s3)}

/* ============ decorative system (every shape carries content) ============ */
.gamcha{height:12px;background:linear-gradient(90deg,transparent 0 46%,rgba(29,85,55,.92) 46% 54%,transparent 54%) 0 0/34px 100%,linear-gradient(90deg,var(--chili) 0 30%,transparent 30% 70%,var(--chili) 70%) 0 0/34px 100%,linear-gradient(0deg,transparent 0 35%,rgba(201,54,31,.5) 35% 65%,transparent 65%) 0 0/100% 12px,var(--paper)}
.gamcha-thin{height:6px}
.sticker{position:absolute;z-index:3;display:grid;place-items:center;width:round(clamp(92px,8.4vw,122px),1px);aspect-ratio:1;clip-path:var(--sticker);background:var(--sun);color:var(--ink);text-align:center;font:800 round(clamp(13px,1.05vw,15px),1px)/1.05 var(--display);font-variation-settings:var(--soft);transform:rotate(-12deg);transition:transform .5s var(--pop);pointer-events:none}
.sticker>span{display:grid;justify-items:center;gap:4px;padding:12px}
.sticker .icon{width:22px;height:22px;color:var(--chili-deep);stroke-width:2}
.st-doi{background:var(--doi)}
:is(.hero-figure,.split-figure,.recipe-photo,.plan,.ticket,.auth-art):hover>.sticker{transform:rotate(6deg) scale(1.06)}
.arch{display:block;overflow:hidden;border-radius:999px 999px var(--r) var(--r);aspect-ratio:.86;background:var(--clay)}
.arch img{width:100%;height:100%;object-fit:cover;transition:transform .9s var(--ease)}
.arch-photo{position:relative;border:var(--bw) solid var(--ink)}
.arch-light{border-color:var(--ivory)}
.arch-lift{box-shadow:var(--lift-lg)}
a.arch-photo:hover img{transform:scale(1.04)}
.scallop{position:relative}
.scallop::before{content:"";position:absolute;left:0;right:0;top:-15px;height:16px;pointer-events:none;background:radial-gradient(circle at 13px 16px,var(--band) 12.5px,transparent 13.5px) 0 0/26px 16px repeat-x}

/* ============ header ============ */
.site-header{position:sticky;top:0;z-index:40;background:var(--paper);box-shadow:0 1px 0 var(--line);transition:box-shadow .3s,background .3s}
.site-header.is-stuck{box-shadow:0 2px 0 var(--ink);background:rgba(255,243,223,.96);backdrop-filter:saturate(1.2) blur(8px)}
.header-bar{display:flex;align-items:center;gap:var(--s4);height:var(--header-h)}
.brand{display:inline-flex;align-items:center;gap:10px;color:var(--ink);flex:none}
.brand-mark{width:44px;height:44px;color:var(--ink);--brand-fg:var(--paper)}
.brand-text{display:grid;font:800 20px/.95 var(--display);font-variation-settings:var(--soft);letter-spacing:-.01em}
.brand-stack{display:grid}
.brand-stack span:last-child{color:var(--ink)}
.brand-light{color:var(--ivory)}.brand-light .brand-mark{color:var(--ink);--brand-fg:var(--paper)}.brand-light .brand-stack span:last-child{color:var(--ivory)}
.main-nav{position:relative;display:flex;align-items:center;gap:4px;margin-inline:auto}
.main-nav a{position:relative;z-index:1;display:inline-flex;align-items:center;gap:8px;min-height:44px;padding:0 13px;font-size:15px;font-weight:600;white-space:nowrap;transition:color .25s}
.main-nav a:hover{color:var(--ink)}
.main-nav a .icon{width:22px;height:22px;color:var(--ink);transition:color .25s}
:is(.main-nav,.sheet-nav) a .icon{stroke-width:1.9}
/* the display font sits ~1px low (Latin) and ~1px high (Bangla) in its line box: put the letters' body on the icon's centre line */
:is(.main-nav,.sheet-nav) a .l-bn{position:relative;top:1px}
.main-nav a .icon{translate:0 -.5px}
.main-nav a{padding-top:1.25px}
html[data-lang=bn] .main-nav a[href="/recipes/"] .l-bn{top:2px}
html[data-lang=bn] .main-nav a[href="/fridge/"] .l-bn{top:.375px}
html[data-lang=bn] .main-nav a[href="/bangladeshi-kitchen/"] .l-bn{top:.25px}
html[data-lang=bn] .main-nav a[href="/kitchen-guides/"] .l-bn{top:.375px}
html[data-lang=bn] .main-nav a[href="/membership/"] .l-bn{top:.625px}
.sheet-ic .icon{width:22px;height:22px}
.main-nav a[aria-current=page]{color:var(--chili);font-weight:700}
.main-nav a[aria-current=page] .icon{color:var(--chili)}
html:not(.js) .main-nav a[aria-current=page]{background:var(--orange-soft);border-radius:999px}

.nav-thumb,.nav-hover{position:absolute;left:0;top:50%;height:40px;margin-top:-20px;width:var(--w,0);border-radius:999px;transform:translateX(var(--x,0));pointer-events:none}
.nav-thumb{background:var(--orange-soft)}
.nav-hover{background:rgba(42,26,18,.06);opacity:0;transition:opacity .2s}
.main-nav.is-ready .nav-thumb,.main-nav.is-ready .nav-hover{transition:transform .45s var(--pop),width .45s var(--pop),opacity .2s}
.main-nav.is-hovering .nav-hover{opacity:1}
.header-tools{display:flex;align-items:center;gap:var(--s1);flex:none}
.header-tools .lang-switch{margin-right:var(--s2)}
.tool-divider{width:1.5px;height:24px;background:var(--line);margin-inline:var(--s2)}
.count{position:absolute;top:2px;right:0;min-width:19px;height:19px;padding:0 5px;border-radius:999px;background:var(--chili);color:var(--ivory);font:700 11px/19px var(--body);text-align:center}
.auth-out{display:flex;align-items:center;gap:var(--s2)}
.nav-login .icon{width:20px;height:20px;stroke-width:2}
.account-chip{display:inline-flex;align-items:center;gap:8px;min-height:44px;padding:0 14px 0 4px;border:1.5px solid var(--ink);border-radius:999px;font-weight:700;font-size:15px;transition:background .2s}
.account-chip:hover,.account-chip[aria-current=page]{background:var(--sun)}
.avatar{display:grid;place-items:center;width:34px;height:34px;border-radius:50%;background:var(--sun);border:1.5px solid var(--ink);font:800 15px/1 var(--display);text-transform:uppercase;color:var(--ink)}
.menu-trigger{display:none}
/* dialogs */
dialog{padding:0;border:var(--bw) solid var(--ink);color:var(--ink);background:var(--ivory)}
dialog::backdrop{background:rgba(42,26,18,0);backdrop-filter:blur(0);transition:background .35s var(--ease),backdrop-filter .35s var(--ease),display .35s allow-discrete,overlay .35s allow-discrete}
dialog[open]::backdrop{background:rgba(42,26,18,.55);backdrop-filter:blur(2px)}
@starting-style{dialog[open]::backdrop{background:rgba(42,26,18,0);backdrop-filter:blur(0)}}
body:has(dialog[open]){overflow:hidden}
.sheet{position:fixed;inset:0 0 0 auto;margin:0;width:min(420px,100%);max-width:100%;height:100%;max-height:none;border-width:0 0 0 var(--bw);padding:var(--s5);flex-direction:column;gap:var(--s5);overflow-y:auto;transform:translateX(100%);transition:transform .35s var(--ease),display .35s allow-discrete,overlay .35s allow-discrete}
.sheet[open]{transform:none;display:flex}
@starting-style{.sheet[open]{transform:translateX(100%)}}
.sheet-head{display:flex;align-items:center;justify-content:space-between;gap:var(--s3)}
.sheet-head h2{font-size:32px}
.sheet-note{color:var(--muted);font-size:15px;margin-top:-12px}
.sheet-nav{display:grid}
.sheet-nav a{display:grid;grid-template-columns:44px 1fr auto;align-items:center;gap:var(--s3);min-height:68px;border-bottom:1.5px dashed var(--line);font:700 24px/1.1 var(--display);font-variation-settings:var(--soft)}
.sheet-ic{display:grid;place-items:center;width:44px;height:44px;border-radius:50%;background:var(--paper-2);color:var(--chili)}
.sheet-nav a[aria-current=page] .sheet-ic{background:var(--ink);color:var(--sun)}
.sheet-nav a[aria-current=page]{color:var(--chili-deep)}
.sheet-nav a>.icon{transition:transform .3s var(--pop)}.sheet-nav a:hover>.icon{transform:translateX(4px)}
.sheet-lang{display:flex;align-items:center;justify-content:space-between;gap:var(--s3);padding:var(--s3) var(--s4);border-radius:var(--r);background:var(--paper-2);font-weight:700}
.sheet-lang>span{display:inline-flex;align-items:center;gap:8px}
.sheet-auth{display:grid;grid-template-columns:1fr 1fr;gap:var(--s3)}
.sheet-auth-one{grid-template-columns:minmax(0,1fr)}
.sheet-foot{margin-top:auto;display:flex;gap:var(--s5);font-weight:600}
.sheet-foot a{display:inline-flex;align-items:center;gap:8px;min-height:44px}
.search-dialog{margin:12vh auto auto;width:min(680px,calc(100% - 32px));border-radius:var(--r-lg);padding:var(--s6) var(--s5) var(--s5);box-shadow:var(--lift-lg);overflow:visible}
.search-close{position:absolute;top:-18px;right:-18px;background:var(--ivory);border:var(--bw) solid var(--ink)}
.search-close:hover{background:var(--sun)}
.search-hints{display:flex;flex-wrap:wrap;gap:8px 14px;align-items:center;margin-top:var(--s4);font-size:15px}
.search-hints>span{font-weight:700}
.search-hints a{color:var(--chili-deep);text-decoration:underline;text-underline-offset:3px}

/* ============ search field ============ */
.search-field{display:flex;align-items:center;gap:10px;min-height:56px;padding:4px 4px 4px 18px;border:var(--bw) solid var(--ink);border-radius:999px;background:var(--white);color:var(--ink);transition:box-shadow .2s,transform .2s}
.search-field>.icon{color:var(--chili)}
.search-field:focus-within{box-shadow:var(--lift);transform:translate(-1px,-1px)}
.search-field input{flex:1;min-width:0;width:0;border:0;background:transparent;outline:0;font-size:16px;padding:8px 0}
.search-field input::placeholder{color:#93796a}
.search-field input::-webkit-search-cancel-button{display:none}
.search-field .btn{min-height:46px;flex:none}
.search-field .btn:hover{transform:none;box-shadow:none}
.search-lg{min-height:64px;box-shadow:var(--lift)}
.search-lg:focus-within{box-shadow:var(--lift-lg)}
.search-lg .btn{min-height:52px}
.search-xl{min-height:64px}

/* ============ sections ============ */
.section{padding-block:var(--sec)}
.section-tight{padding-block:var(--sec)}
.scallop.section{padding-top:calc(var(--sec) - 8px)}
.section-head{display:flex;justify-content:space-between;align-items:end;gap:var(--s3) var(--s6);flex-wrap:wrap;margin-bottom:var(--head-gap)}
.section-head p{max-width:42ch;color:var(--muted)}
.section-head.stack{display:block}.section-head.stack p{margin-top:var(--s3)}
.band{--band:var(--paper);background:var(--band)}
.band-sun{--band:var(--sun)}.band-leaf{--band:var(--leaf);color:var(--ivory)}.band-begun{--band:var(--begun);color:var(--ivory)}.band-paper2{--band:var(--paper-2)}
.band-leaf h2,.band-begun h2{color:var(--ivory)}
.band-leaf h2 em{color:var(--sun)}.band-begun h2 em{color:var(--doi)}.band-sun h2 em{color:var(--chili-deep)}
.band-sun .section-head p,.band-sun .handi-copy p{color:var(--ink)}
.band-leaf p,.band-begun p{color:var(--on-dark)}
.split{display:grid;grid-template-columns:minmax(0,5fr) minmax(0,7fr);gap:var(--split-gap);align-items:center}
.split-even{grid-template-columns:minmax(0,1fr) minmax(0,1fr)}
.split-figure{position:relative;max-width:460px;width:100%;justify-self:center}
.split-copy>p:not(.eyebrow){font-size:18px;margin-top:var(--s4);max-width:50ch}
.split-copy .eyebrow{margin-bottom:var(--s3)}
.split-copy .chip-row,.split-copy .actions{margin-top:var(--s5)}
.split-copy>.btn{margin-top:var(--s5)}
.st-table{right:-22px;bottom:12%}

/* ============ sub-page hero: one colour for every page ============ */
.page-hero{position:relative;overflow:hidden;background:var(--leaf);color:var(--ivory);padding-block:var(--ph-pt) var(--ph-pb)}
.page-hero{border-bottom:0;padding-bottom:calc(var(--ph-pb) + 16px)}
.page-hero::after{content:"";position:absolute;inset:auto 0 0;height:16px;pointer-events:none;background:radial-gradient(circle at 13px 0,var(--leaf) 12.5px,var(--paper) 13.5px) 0 0/26px 16px repeat-x}
.page-hero-in{display:grid;grid-template-columns:minmax(0,1fr) auto;gap:var(--s6);align-items:end}
.page-hero h1{color:var(--ivory);max-width:16ch}
.page-hero h1 em{color:var(--sun)}
.page-hero .lede{margin-top:var(--s4);color:var(--on-dark)}
.page-hero .lede a{color:var(--sun)}
.page-hero .eyebrow{margin-bottom:var(--s3);color:var(--sun)}
.page-hero .crumb{margin-bottom:round(clamp(20px,3vw,32px),1px);color:var(--on-dark-2)}
.hero-badge{display:grid;place-items:center;align-content:center;gap:6px;width:round(clamp(116px,11vw,150px),1px);aspect-ratio:1;clip-path:var(--sticker);background:var(--sun);color:var(--ink);text-align:center;font:800 round(clamp(14px,1.15vw,16px),1px)/1.08 var(--display);font-variation-settings:var(--soft);transform:rotate(-10deg);transition:transform .6s var(--pop);margin-bottom:6px}
.hero-badge .icon{width:28px;height:28px;color:var(--chili-deep);stroke-width:2.2}
.hero-badge>span{padding-inline:14px}
.page-hero:hover .hero-badge{transform:rotate(4deg) scale(1.04)}
.hero-search{max-width:560px;margin-top:var(--s5)}
.crumb{display:flex;flex-wrap:wrap;align-items:center;gap:8px;font-size:14px;color:var(--muted)}
.crumb a{text-decoration:underline;text-decoration-color:transparent;text-underline-offset:3px;transition:text-decoration-color .2s}.crumb a:hover{text-decoration-color:currentColor}
.crumb-sep{opacity:.6}
.crumb [aria-current]{color:inherit;opacity:.85;max-width:34ch;overflow:hidden;text-overflow:ellipsis;white-space:nowrap}

/* ============ home hero ============ */
.hero{display:grid;grid-template-columns:minmax(0,1.08fr) minmax(0,.92fr);gap:round(clamp(32px,5vw,80px),1px);align-items:center;padding-block:var(--hero-pt) var(--hero-pb)}
.pill-kicker{display:inline-flex;align-items:center;gap:8px;min-height:36px;padding:0 14px 0 10px;border:1.5px solid var(--ink);border-radius:999px;background:var(--ivory);font-size:13px;font-weight:700}
.pill-kicker .icon{width:18px;height:18px;color:var(--chili)}
.hero h1{font-size:var(--h-display);line-height:.95;margin:var(--s5) 0}
html[data-lang=bn] .hero h1{line-height:1.08}
.hero h1 .amp{font-weight:600;color:var(--chili)}
.hero .lede{margin-bottom:var(--s6)}
.hero .search-field{max-width:580px}
.hero-try{margin-top:var(--s5)}
.hero-figure{position:relative;width:100%;max-width:480px;justify-self:center;margin-right:12px}
.st-hero{top:6%;left:-34px}
.note-card{position:absolute;z-index:2;right:-22px;bottom:9%;display:grid;gap:2px;max-width:250px;padding:12px 16px;border:var(--bw) solid var(--ink);border-radius:var(--r);background:var(--ivory);box-shadow:var(--lift);transform:rotate(3deg)}
.note-card strong{display:block;font:800 26px/1.05 var(--display);font-variation-settings:var(--soft)}
.note-meta{display:block;font-size:13px;color:var(--muted)}
.hero-arch{position:relative;isolation:isolate}
.hero-slide{position:absolute;inset:0;display:block;visibility:hidden;clip-path:circle(0% at 50% 62%)}
.hero-slide img{width:100%;height:100%;object-fit:cover}
.hero-slide.is-active{z-index:2;visibility:visible;clip-path:circle(80% at 50% 62%);transition:clip-path 1.1s cubic-bezier(.65,0,.25,1)}
.hero-slide.is-leaving{z-index:1;visibility:visible;clip-path:circle(80% at 50% 62%)}
.hero-slide.is-active img{animation:hero-zoom 7s cubic-bezier(.2,.6,.3,1) both}
.hero-slide.is-leaving img{transform:scale(1.03)}
@keyframes hero-zoom{from{transform:scale(1.14)}to{transform:scale(1)}}
.note-stack{position:relative;display:block;transition:height .5s var(--ease)}
.note-slide{position:absolute;left:0;right:0;top:0;display:grid;gap:2px;visibility:hidden;opacity:0;transform:translateY(12px);transition:opacity .35s,transform .45s var(--ease),visibility 0s .45s}
.note-slide.is-active{position:relative;visibility:visible;opacity:1;transform:none;transition:opacity .45s .35s,transform .6s .35s var(--pop)}
/* ============ marquee ============ */
.marquee{background:var(--sun);border-block:var(--bw) solid var(--ink);overflow:hidden}
.marquee-track{display:flex;width:max-content;animation:marquee 44s linear infinite}
.marquee:hover .marquee-track{animation-play-state:paused}
.marquee ul{display:flex}
.marquee li{display:flex;align-items:center;gap:26px;padding:14px 26px 14px 0;font:italic 600 round(clamp(24px,2.6vw,36px),1px)/1.1 var(--display);font-variation-settings:var(--soft);white-space:nowrap}
.marquee li .icon{width:28px;height:28px;color:var(--chili);stroke-width:2}
@keyframes marquee{to{transform:translateX(-50%)}}

/* ============ plates ============ */
.plates{display:grid;grid-template-columns:repeat(10,minmax(0,1fr));gap:var(--s2);margin-bottom:round(clamp(36px,4vw,56px),1px)}
.plate{display:grid;justify-items:center;align-content:start;gap:10px;padding:16px 8px 14px;min-width:0;border:var(--bw) solid transparent;border-radius:var(--r);text-align:center;transition:background .3s,border-color .3s,box-shadow .4s var(--pop),transform .4s var(--pop)}
.plate:hover{background:rgba(251,231,200,.6)}
.plate[aria-pressed=true]{background:var(--ivory);border-color:var(--ink);box-shadow:4px 5px 0 var(--ink);transform:translate(-2px,-2px)}
.plate-art{position:relative;width:min(100%,100px);aspect-ratio:1}
.plate-disc{position:absolute;inset:0;display:grid;place-items:center;border-radius:50%;border:var(--bw) solid var(--ink);color:var(--ink);
 background:radial-gradient(circle,var(--tint) 0 54%,rgba(42,26,18,.25) 54.5% 56%,var(--ivory) 56.5%);box-shadow:0 3px 0 var(--ink);transition:transform .45s var(--pop),box-shadow .3s}
.plate-disc .dish{width:40%;height:40%}
.plate-check{position:absolute;top:-4px;right:-4px;display:grid;place-items:center;width:30px;height:30px;border-radius:50%;background:var(--chili);color:var(--ivory);border:var(--bw) solid var(--ink);transform:scale(0) rotate(-90deg);transition:transform .45s var(--pop)}
.plate-check .icon{width:16px;height:16px;stroke-width:3}
.plate-name{position:relative;max-width:100%;font-size:15px;font-weight:700;line-height:1.25;white-space:nowrap;transition:color .25s}

.plate-count{margin-top:-4px;font-size:12px;color:var(--muted);white-space:nowrap}
.plate:hover .plate-disc{transform:translateY(-5px) rotate(-12deg);box-shadow:0 8px 0 var(--ink)}
.plate[aria-pressed=true] .plate-disc{transform:translateY(-4px);box-shadow:0 6px 0 var(--ink)}
.plate[aria-pressed=true] .plate-check{transform:scale(1) rotate(0)}
.plate[aria-pressed=true] .plate-name{color:var(--chili-deep)}
.plate:focus-visible{outline:3px solid var(--chili);outline-offset:2px}
.list-bar{display:flex;align-items:center;justify-content:space-between;gap:var(--s4);flex-wrap:wrap;margin-bottom:var(--s5)}
.list-bar h2,.list-bar h3{font-size:round(clamp(26px,2.6vw,38px),1px);font-weight:750}

/* ============ recipe cards ============ */
.recipe-grid{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:var(--grid-y) var(--grid-x)}
.grid-3{grid-template-columns:repeat(3,minmax(0,1fr))}
.card{position:relative;min-width:0;display:flex;flex-direction:column}
.card-img{position:relative;display:block;overflow:hidden;aspect-ratio:1.1;border:var(--bw) solid var(--ink);border-radius:var(--r);background:var(--clay);transition:transform .45s var(--pop),box-shadow .3s}
.card-img img{width:100%;height:100%;object-fit:cover;transition:transform .7s var(--ease)}
.card-img.no-photo{display:grid;place-items:center;color:var(--chili-deep);background:repeating-linear-gradient(45deg,var(--clay) 0 14px,#f5dcc0 14px 28px)}
.card-img.no-photo .dish{width:30%;height:auto}
.card:hover .card-img{transform:rotate(-1.2deg) translateY(-4px);box-shadow:var(--lift)}
.card:nth-child(even):hover .card-img{transform:rotate(1.2deg) translateY(-4px)}
.card:hover .card-img img{transform:scale(1.05)}
.card-save{position:absolute;top:calc(var(--bw) + 10px);right:calc(var(--bw) + 10px);z-index:2;display:grid;place-items:center;width:42px;height:42px;border:1.5px solid var(--ink);border-radius:50%;background:var(--ivory);box-shadow:2px 2px 0 var(--ink);transition:transform .35s var(--pop),background .2s,color .2s}
.card-save .icon{width:22px;height:22px;stroke-width:2}
.card:hover .card-save{transform:translateY(-4px) rotate(-1.2deg)}
.card-save:hover{background:var(--sun)}
.card-save:active{transform:scale(.9)!important}
.card-save[aria-pressed=true]{background:var(--chili);color:var(--ivory)}.card-save[aria-pressed=true] .icon{fill:currentColor}
.card-meta{display:flex;flex-wrap:wrap;align-items:center;gap:4px 6px;margin:var(--s4) 0 var(--s2);font-size:12px;font-weight:700;letter-spacing:.07em;text-transform:uppercase;color:var(--chili-deep)}
.card-meta .dot{opacity:.6}
.card h3{font-size:round(clamp(19px,1.55vw,23px),1px);font-weight:700;line-height:1.18}
.card h3 a{background:linear-gradient(var(--sun),var(--sun)) 0 92%/0 .32em no-repeat;transition:background-size .35s var(--ease)}
.card h3 a:hover{background-size:100% .32em}
.card h3 a::after{content:"";position:absolute;inset:0 0 auto;aspect-ratio:1.1}
.card-sub{display:block;margin-top:6px;font-size:14px;color:var(--muted);line-height:1.4}
.card.pop{animation:pop .55s var(--pop) both}
@keyframes pop{from{opacity:0;transform:translateY(18px) rotate(-2deg)}}
.empty-state{grid-column:1/-1;display:grid;justify-items:start;gap:var(--s3);padding:round(clamp(28px,4vw,48px),1px);border:var(--bw) dashed var(--ink);border-radius:var(--r-lg);background:var(--ivory)}
.empty-state h2{font-size:round(clamp(28px,3vw,40px),1px)}
.empty-state p{color:var(--muted);max-width:48ch}

/* ============ handi: crack and reveal ============ */
.handi-grid{display:grid;grid-template-columns:minmax(0,1fr) minmax(220px,.85fr) minmax(0,1fr);gap:round(clamp(24px,4vw,56px),1px);align-items:center}
.handi-copy .eyebrow{margin-bottom:var(--s3)}
.handi-copy p:not(.eyebrow){margin-top:var(--s4);font-size:18px;max-width:36ch}
.crack-btn{display:inline-block;margin-top:var(--s6);padding:0 0 6px;border-radius:999px;background:var(--ink)}
.crack-face{position:relative;display:inline-flex;align-items:center;gap:12px;min-height:62px;padding:0 28px 0 10px;border:var(--bw) solid var(--ink);border-radius:999px;background:var(--chili) linear-gradient(110deg,transparent 35%,rgba(255,250,241,.28) 50%,transparent 65%) 150% 0/250% 100% no-repeat;color:var(--ivory);font:700 17px/1 var(--body);transform:translateY(-6px);transition:transform .15s ease,background-position .7s ease}
.crack-face .icon{width:42px;height:42px;padding:9px;border-radius:50%;background:var(--sun);color:var(--ink);border:1.5px solid var(--ink);stroke-width:2.2;transition:transform .5s var(--pop)}
.crack-btn:hover .crack-face{transform:translateY(-9px);background-position:-50% 0}
.crack-btn:hover .crack-face .icon{transform:rotate(-40deg)}
.crack-btn:active .crack-face{transform:translateY(0)}
.crack-btn[disabled]{pointer-events:none}.crack-btn[disabled] .crack-face{transform:translateY(-2px);opacity:.85}
.handi-stage{position:relative;display:block;width:100%;max-width:290px;aspect-ratio:1;justify-self:center;border-radius:50%;cursor:pointer}
.handi-stage:focus-visible{outline-offset:8px}
.handi-pot,.handi-reveal,.sparks{position:absolute;inset:0;display:block}
.handi-pot svg{position:absolute;inset:0;width:100%;height:100%;overflow:visible}
.handi-whole{transform-origin:50% 90%;transition:transform .4s var(--pop)}
.handi-stage:is(.is-aiming,:focus-visible) .handi-whole{transform:rotate(-5deg)}
.handi-steam path{animation:steam 2.8s ease-in-out infinite;transform-box:fill-box;transform-origin:bottom}
.handi-steam path:nth-child(2){animation-delay:.4s}.handi-steam path:nth-child(3){animation-delay:.8s}
@keyframes steam{0%,100%{opacity:.35;transform:translateY(4px)}50%{opacity:1;transform:translateY(-6px)}}
.shard{opacity:0}
.handi-cracks path{fill:none;stroke:var(--ink);stroke-width:3.5;stroke-linecap:round;stroke-linejoin:round;stroke-dasharray:1;stroke-dashoffset:1}
.is-cracking .handi-whole{animation:rattle .42s linear}
.is-cracking .handi-steam{opacity:0}
.is-cracking .handi-cracks path{transition:stroke-dashoffset .34s ease var(--d);stroke-dashoffset:0}
@keyframes rattle{0%,100%{transform:none}20%{transform:translateX(-5px) rotate(-3deg)}40%{transform:translateX(5px) rotate(3deg)}60%{transform:translateX(-4px) rotate(-2deg)}80%{transform:translateX(3px) rotate(1deg)}}
.is-broken .handi-whole,.is-broken .handi-cracks{opacity:0}
.is-broken .shard{animation:fly 1s cubic-bezier(.15,.7,.3,1) var(--d) both}
@keyframes fly{0%{opacity:1;transform:none}65%{opacity:1}100%{opacity:0;transform:translate(var(--dx),var(--dy)) rotate(var(--r)) scale(.85)}}
.handi-reveal{display:grid;place-items:center;padding:36px;opacity:0;transform:scale(.3) rotate(-20deg)}
.is-broken .handi-reveal{opacity:1;transform:none;transition:transform .7s var(--pop) .12s,opacity .2s .12s}
.reveal-plate{display:block;width:100%;aspect-ratio:1;border-radius:50%;overflow:hidden;border:var(--bw) solid var(--ink);background:var(--clay);box-shadow:0 0 0 12px var(--ivory),0 0 0 14px var(--ink),8px 10px 0 14px var(--ink)}
.reveal-plate img{width:100%;height:100%;object-fit:cover}
.sparks{pointer-events:none}
.sparks i{position:absolute;left:calc(50% - 7px);top:calc(58% - 7px);width:14px;height:14px;border-radius:50%;background:var(--chili);border:1.5px solid var(--ink);opacity:0}
.sparks i:nth-child(even){background:var(--ivory);width:10px;height:10px}
.is-broken .sparks i{animation:spark .75s ease-out both}
@keyframes spark{0%{opacity:1;transform:rotate(var(--a)) translateX(0)}100%{opacity:0;transform:rotate(var(--a)) translateX(160px) scale(.4)}}
.is-reset .handi-whole{animation:drop .5s var(--pop)}
@keyframes drop{0%{transform:translateY(-36px);opacity:0}100%{transform:none;opacity:1}}
.handi-pick{min-height:300px;display:grid;align-items:center}
.handi-fridge{grid-column:1/-1;display:grid;grid-template-columns:auto minmax(0,1fr) auto;align-items:center;gap:20px;margin-top:calc(var(--s2) - round(clamp(24px,4vw,56px),1px) + var(--s5));padding:18px 20px 18px 18px;border:var(--bw) solid var(--ink);border-radius:var(--r);background:var(--ivory);box-shadow:var(--lift);transition:transform .35s var(--pop),box-shadow .3s}
.handi-fridge:hover{transform:translateY(-3px);box-shadow:var(--lift-lg)}
.handi-fridge-ic{display:grid;place-items:center;width:56px;height:56px;border:var(--bw) solid var(--ink);border-radius:50%;background:var(--sky)}
.handi-fridge-ic .icon{width:28px;height:28px;stroke-width:2}
.handi-fridge-txt{display:grid;gap:4px}
.handi-fridge-txt strong{font:800 24px/1.2 var(--display);color:var(--ink);font-variation-settings:var(--soft)}
.handi-fridge-txt span{font-size:16px;color:var(--muted)}
.handi-fridge-btn .icon{width:18px;height:18px;stroke-width:2;transition:transform .3s var(--pop)}
.handi-fridge:hover .handi-fridge-btn{background:var(--sun)}
.handi-fridge:hover .handi-fridge-btn .icon{transform:translateX(4px)}
.handi-empty{display:grid;justify-items:center;align-content:center;gap:var(--s2);min-height:300px;padding:var(--s5);border:var(--bw) dashed var(--ink);border-radius:var(--r-lg);text-align:center}
.handi-empty-icon{display:grid;place-items:center;width:64px;height:64px;margin-bottom:var(--s2);border-radius:50%;background:var(--ivory);border:var(--bw) solid var(--ink)}
.handi-empty-icon .icon{width:30px;height:30px;color:var(--chili)}
.handi-empty strong{font:700 24px/1.2 var(--display);font-variation-settings:var(--soft)}
.handi-empty span:not(.handi-empty-icon){font-size:15px}
.pick-card{display:grid;gap:var(--s3);padding:round(clamp(22px,2.4vw,32px),1px);border:var(--bw) solid var(--ink);border-radius:var(--r-lg);background:var(--ivory);box-shadow:var(--lift-lg)}
.pick-card .card-meta{margin:0}
.pick-card h3{font-size:round(clamp(26px,2.4vw,34px),1px);line-height:1.1}
.pick-card .card-sub{margin:0}
.pick-card .actions{margin-top:var(--s2)}
.pick-card .tool-outline[aria-pressed=true]{background:var(--chili);color:var(--ivory)}.pick-card .tool-outline[aria-pressed=true] .icon{fill:currentColor}
.pick-card.pop{animation:pop .55s var(--pop) both}

/* ============ notebook ============ */
.notebook{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:round(clamp(16px,2vw,28px),1px);align-items:stretch;padding-top:16px}
.notebook-3{grid-template-columns:repeat(3,minmax(0,1fr))}
.index-card{position:relative;display:flex;flex-direction:column;gap:var(--s3);min-height:300px;padding:40px 24px 24px;border:var(--bw) solid var(--ink);border-radius:var(--r);transform:rotate(-1.2deg);transition:transform .45s var(--pop),box-shadow .3s}
.index-card:nth-child(2){transform:rotate(1deg)}.index-card:nth-child(3){transform:rotate(-.5deg)}
.index-card:hover{transform:rotate(0) translateY(-8px);box-shadow:var(--lift-lg)}
.nb-sun{background:var(--sun)}.nb-doi{background:var(--doi)}.nb-paper{background:var(--ivory) repeating-linear-gradient(transparent 0 31px,#ecd8bf 31px 32px)}
.card-tab{position:absolute;top:-17px;left:20px;padding:3px 14px;border:var(--bw) solid var(--ink);border-bottom:0;border-radius:10px 10px 0 0;background:inherit;font-size:12px;font-weight:800;letter-spacing:.08em;text-transform:uppercase}
.index-icon{display:grid;place-items:center;width:56px;height:56px;border-radius:50%;background:var(--ivory);border:var(--bw) solid var(--ink)}
.index-icon .icon{width:28px;height:28px;color:var(--chili-deep)}
.index-card strong{font:800 round(clamp(25px,2.2vw,32px),1px)/1.04 var(--display);font-variation-settings:var(--soft)}
.index-copy{font-size:15px;line-height:1.5}
.round-go{margin-top:auto;display:grid;place-items:center;width:46px;height:46px;border-radius:50%;background:var(--ink);color:var(--ivory);transition:transform .4s var(--pop)}
.index-card:hover .round-go{transform:rotate(-45deg)}
.polaroid{display:block;padding:12px 12px 0;border:var(--bw) solid var(--ink);border-radius:var(--r);overflow:hidden;background:var(--white);transform:rotate(2.2deg);transition:transform .45s var(--pop),box-shadow .3s}
.polaroid img{border-radius:10px;aspect-ratio:.9;object-fit:cover;object-position:center 30%;width:100%}
.polaroid>span{display:flex;align-items:center;justify-content:center;gap:8px;min-height:56px;font:italic 600 21px/1 var(--display);font-variation-settings:var(--soft)}
a.polaroid:hover{transform:rotate(0) translateY(-8px);box-shadow:var(--lift-lg)}
.polaroid-lg{max-width:420px;margin-inline:auto}

/* ============ tickets / plans ============ */
.tickets{display:grid;gap:44px}
.ticket{position:relative;display:grid;grid-template-columns:1fr auto;gap:var(--s1) var(--s4);padding:22px 30px;border:var(--bw) solid var(--ink);border-radius:var(--r);background:var(--ivory);color:var(--ink);transition:transform .45s var(--pop)}
.ticket::before,.ticket::after{content:"";position:absolute;top:50%;width:26px;height:26px;border-radius:50%;background:var(--band,var(--begun));border:var(--bw) solid var(--ink);transform:translateY(-50%)}
.ticket::before{left:-14px;clip-path:inset(0 0 0 50%)}.ticket::after{right:-14px;clip-path:inset(0 50% 0 0)}
a.ticket:hover{transform:rotate(-1.5deg) translateX(6px)}
.ticket-hot{background:var(--sun)}
.ticket-name{font:800 round(clamp(28px,2.8vw,40px),1px)/1.05 var(--display);font-variation-settings:var(--soft)}
.ticket-price{align-self:center;font:700 round(clamp(22px,2vw,30px),1px)/1 var(--display);text-align:right}
.ticket-price small{font:600 14px var(--body)}
.ticket-perk{grid-column:1/-1;padding-top:var(--s3);border-top:var(--bw) dashed var(--ink);font-size:14px}
.st-ticket,.st-plan{width:104px;background:var(--chili);color:var(--ivory);font-size:15px;line-height:1.05;letter-spacing:.01em;filter:drop-shadow(3px 4px 0 var(--ink))}
.st-ticket>span,.st-plan>span{gap:5px;padding:14px}
.st-ticket .icon,.st-plan .icon{width:20px;height:20px;color:var(--ivory);fill:var(--ivory);stroke-width:2}
.st-ticket{top:-50px;right:auto;left:calc(50% - 40px);transform:rotate(8deg)}
.ticket-hot:hover>.st-ticket{transform:rotate(14deg) scale(1.06)}
.plans{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:round(clamp(20px,3vw,36px),1px);max-width:960px;margin:0 auto var(--s5);padding-top:24px}
.plan{position:relative;display:flex;flex-direction:column;padding:round(clamp(24px,3vw,40px),1px);border:var(--bw) solid var(--ink);border-radius:var(--r-lg);background:var(--ivory);box-shadow:var(--lift)}
.plan-hot{background:var(--sun);box-shadow:var(--lift-lg)}
.plan-tag{display:inline-flex;align-self:flex-start;align-items:center;justify-content:center;gap:7px;height:32px;margin-bottom:var(--s3);padding:1px 14px 0 11px;line-height:1;border:1.5px solid var(--ink);border-radius:999px;background:var(--paper-2);color:var(--ink);font-size:12px;font-weight:800;letter-spacing:.08em;text-transform:uppercase}
.plan-tag .icon{width:16px;height:16px;color:var(--chili)}
.plan-tag-hot{background:var(--ink);color:var(--sun)}.plan-tag-hot .icon{color:var(--sun);fill:var(--sun)}
html[data-lang=bn] .plan-tag{letter-spacing:0;text-transform:none;font-size:13px}
.plan h2{font-size:round(clamp(40px,4vw,56px),1px);margin-top:4px}
.plan-price{font:700 round(clamp(28px,2.6vw,36px),1px)/1 var(--display);margin:var(--s4) 0 var(--s5)}
.plan-price small{font:600 15px var(--body);color:var(--muted)}
.plan .ticks{margin-bottom:var(--s6)}
.plan .btn{margin-top:auto}
.plan.is-current{outline:4px solid var(--leaf);outline-offset:4px}
.st-plan{top:-44px;right:20px;transform:rotate(8deg)}
.plan-hot:hover>.st-plan{transform:rotate(14deg) scale(1.06)}
.ticks{display:grid;gap:var(--s3)}
.ticks li{display:grid;grid-template-columns:24px 1fr;gap:var(--s2);align-items:start;line-height:1.45}
.ticks .icon{width:22px;height:22px;stroke-width:2.6;color:var(--leaf);margin-top:1px}
.ticks-sm{gap:var(--s2);margin:var(--s4) 0 var(--s2);font-size:15px}
.member-status{max-width:960px;margin:0 auto var(--s6);padding:var(--s4) var(--s5);border:var(--bw) solid var(--ink);border-radius:var(--r);background:var(--leaf-2);display:flex;align-items:center;justify-content:space-between;gap:var(--s4);flex-wrap:wrap}
.faq-wrap{display:grid;grid-template-columns:minmax(0,4fr) minmax(0,8fr);gap:round(clamp(24px,5vw,72px),1px);align-items:start}
.faq-wrap .section-head p a{color:var(--chili-deep);text-decoration:underline;text-underline-offset:3px}
.faqs{display:grid;gap:var(--s3)}
.faq{border:var(--bw) solid var(--ink);border-radius:var(--r);background:var(--ivory);transition:box-shadow .3s}
.faq[open]{box-shadow:var(--lift)}
.faq summary{display:flex;align-items:center;justify-content:space-between;gap:var(--s4);min-height:64px;padding:var(--s3) var(--s3) var(--s3) var(--s5);font:700 19px/1.25 var(--display);cursor:pointer;list-style:none}
.faq summary::-webkit-details-marker{display:none}
.faq-ic{display:grid;place-items:center;width:36px;height:36px;flex:none;border-radius:50%;background:var(--paper-2);transition:transform .35s var(--pop),background .2s}
.faq[open] .faq-ic{transform:rotate(180deg);background:var(--sun)}
.faq p{padding:0 var(--s5) var(--s5);color:var(--muted)}

/* ============ recipe page ============ */
.recipe-hero{padding-block:var(--ph-pt) var(--rh-pb)}
.recipe-lead{display:grid;grid-template-columns:minmax(0,7fr) minmax(0,5fr);gap:var(--split-gap);align-items:center}
.recipe-lead.no-photo{grid-template-columns:minmax(0,1fr)}
.recipe-intro .crumb{margin-bottom:var(--s5)}
.cat-pill{display:inline-flex;align-items:center;gap:8px;min-height:36px;padding:0 14px;border-radius:999px;background:var(--ivory);color:var(--ink);font-size:13px;font-weight:700;margin-bottom:var(--s4);transition:background .2s}
.cat-pill .icon{width:17px;height:17px;color:var(--chili)}
.cat-pill:hover{background:var(--sun)}
.recipe-intro h1{font-size:round(clamp(38px,4.6vw,68px),1px);max-width:16ch}
.recipe-sub{margin-top:var(--s2);font-size:20px;color:var(--sun);font-weight:600}
.recipe-intro .lede{margin-top:var(--s4)}
.facts{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:var(--s3);margin-top:var(--s6);max-width:640px}
.fact{display:grid;grid-template-columns:auto 1fr;grid-template-rows:auto auto;column-gap:var(--s3);align-items:center;padding:var(--s3) var(--s4);border:var(--bw) solid var(--ink);border-radius:var(--r);background:var(--ivory);color:var(--ink)}
.fact:nth-child(even){background:var(--doi)}
.fact .icon{grid-row:span 2;width:24px;height:24px;color:var(--chili-deep)}
.fact dt{font-size:11px;font-weight:700;letter-spacing:.08em;text-transform:uppercase;color:var(--muted)}
.fact dd{font:700 19px/1.15 var(--display);font-variation-settings:var(--soft)}
.recipe-actions{margin-top:var(--s5)}
.recipe-actions [data-save][aria-pressed=true]{background:var(--sun);color:var(--ink);border-color:var(--ink)}
.recipe-actions [data-save][aria-pressed=true] .icon{fill:currentColor}
.recipe-photo{position:relative;width:100%;max-width:440px;justify-self:center}
.st-recipe{top:4%;left:-26px}
.recipe-body{display:grid;grid-template-columns:minmax(0,4.2fr) minmax(0,7.8fr);gap:round(clamp(28px,5vw,72px),1px);align-items:start;padding-block:var(--sec)}
.panel-head{display:flex;align-items:center;justify-content:space-between;gap:var(--s3);flex-wrap:wrap;margin-bottom:var(--s5)}
.panel-head h2{font-size:round(clamp(30px,3vw,42px),1px)}
.ingredient-panel{position:sticky;top:calc(var(--header-h) + 20px);padding:var(--s5) var(--s5) var(--s4);border:var(--bw) solid var(--ink);border-top:10px solid var(--chili);border-radius:var(--r);background:var(--ivory);box-shadow:var(--lift);max-height:calc(100vh - var(--header-h) - 40px);overflow:auto}
#prep-count{font-size:14px;font-weight:700;color:var(--muted);font-variant-numeric:tabular-nums}
.ingredient-list{display:grid}
.ingredient-row{display:grid;grid-template-columns:24px 1fr;gap:var(--s3);align-items:start;padding:11px 0;border-bottom:1.5px dashed var(--line);cursor:pointer;line-height:1.45}
.ingredient-row input{width:22px;height:22px;margin:1px 0 0;accent-color:var(--chili);cursor:pointer}
.ingredient-row:has(:checked) span{text-decoration:line-through;text-decoration-color:var(--chili);text-decoration-thickness:2px;color:var(--muted)}
#reset-ingredients{margin-top:var(--s2);font-size:15px}
.step-list{display:grid}
.step-list li{display:grid;grid-template-columns:52px 1fr;gap:var(--s4);padding:var(--s5) 0;border-bottom:1.5px dashed var(--line)}
.step-list li:first-child{padding-top:0}
.step-number{display:grid;place-items:center;width:46px;height:46px;border-radius:50%;border:var(--bw) solid var(--ink);background:var(--sun);box-shadow:0 3px 0 var(--ink);font:800 19px/1 var(--display);transition:transform .4s var(--pop)}
.step-list li:hover .step-number{transform:translateY(-3px) rotate(-8deg)}
.step-list p{font-size:18px;line-height:1.65;padding-top:8px}
.related{border-top:var(--bw) solid var(--ink);background:var(--paper-2)}
.cook-dialog{margin:auto;width:min(760px,calc(100% - 24px));max-height:calc(100% - 24px);padding:var(--s5);border-radius:var(--r-lg);box-shadow:var(--lift-lg)}
.cook-progress{margin-top:var(--s4);font-weight:700;color:var(--chili-deep)}
.cook-meter{width:100%;height:12px;margin-top:var(--s2);appearance:none;border:var(--bw) solid var(--ink);border-radius:999px;overflow:hidden;background:var(--paper)}
.cook-meter::-webkit-progress-bar{background:var(--paper)}.cook-meter::-webkit-progress-value{background:var(--sun);transition:width .3s}.cook-meter::-moz-progress-bar{background:var(--sun)}
.cook-step{margin:var(--s6) 0;font:500 round(clamp(22px,2.8vw,32px),1px)/1.4 var(--display);font-variation-settings:var(--soft);min-height:6em}
.cook-step:focus{outline:0}
.cook-ings{border-top:1.5px dashed var(--line);padding-top:var(--s3)}
.cook-ings summary{display:flex;align-items:center;gap:8px;min-height:44px;font-weight:700;cursor:pointer}
.cook-ings ul{columns:2;gap:var(--s5);font-size:15px;padding:var(--s2) 0}
.cook-ings li{break-inside:avoid;padding:3px 0}
.cook-controls{display:grid;grid-template-columns:1fr 1fr;gap:var(--s3);margin-top:var(--s4)}
.cook-controls .btn{min-height:60px;font-size:17px}

/* ============ heritage ============ */
.meal-order{display:grid;gap:var(--s3);margin-top:var(--s5)}
.meal-order li{display:grid;grid-template-columns:40px 1fr;gap:var(--s3);align-items:center;font-size:17px;line-height:1.45}
.meal-no{display:grid;place-items:center;width:40px;height:40px;border-radius:50%;border:var(--bw) solid var(--ink);background:var(--sun);font:800 17px/1 var(--display)}
.regions{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:round(clamp(16px,2vw,24px),1px)}
.region{display:flex;flex-direction:column;gap:var(--s3);padding:var(--s5);border:var(--bw) solid var(--ink);border-radius:var(--r);transition:transform .4s var(--pop),box-shadow .3s}
.region:hover{transform:translateY(-6px);box-shadow:var(--lift)}
.r-0{background:var(--ivory)}.r-1{background:var(--doi)}.r-2{background:var(--sky)}.r-3{background:var(--leaf-2)}
.region-pin{display:grid;place-items:center;width:46px;height:46px;border-radius:50%;background:var(--ivory);border:var(--bw) solid var(--ink);color:var(--leaf)}
.region h3{font-size:28px}
.region>p{font-size:15px;color:var(--muted)}
.region-links{display:grid;gap:2px;margin-top:auto;padding-top:var(--s3);border-top:1.5px dashed var(--ink)}
.region-links a{display:grid;grid-template-columns:18px 1fr;gap:8px;align-items:start;padding:6px 0;font-weight:700;font-size:15px;line-height:1.35;transition:color .2s}
.region-links .icon{width:16px;height:16px;margin-top:3px;transition:transform .3s var(--pop)}
.region-links a:hover{color:var(--chili-deep)}.region-links a:hover .icon{transform:translateX(3px)}

/* ============ guides / legal ============ */
.guide-layout{display:grid;grid-template-columns:minmax(0,3fr) minmax(0,9fr);gap:round(clamp(28px,5vw,72px),1px);align-items:start}
.guide-side{position:sticky;top:calc(var(--header-h) + 24px);display:grid;gap:var(--s6)}
.toc{display:grid;gap:2px;padding-left:var(--s4);border-left:var(--bw) solid var(--line)}
.toc .eyebrow{margin-bottom:var(--s2)}
.toc a{position:relative;padding:6px 0;font-size:15px;font-weight:600;color:var(--muted);transition:color .2s}
.toc a::before{content:"";position:absolute;left:calc(var(--s4) * -1 - 2px);top:6px;bottom:6px;width:var(--bw);background:var(--chili);transform:scaleY(0);transition:transform .3s var(--pop)}
.toc a:hover,.toc a.is-active{color:var(--ink)}
.toc a.is-active::before{transform:scaleY(1)}
.side-more{display:grid;gap:var(--s2)}
.mini-link{display:grid;grid-template-columns:20px 1fr 18px;align-items:center;gap:var(--s2);min-height:50px;padding:0 var(--s4);border:1.5px solid var(--ink);border-radius:var(--r);background:var(--ivory);font-weight:700;font-size:15px;transition:background .2s}
.mini-link .icon:first-child{color:var(--chili)}
.mini-link:hover{background:var(--sun)}
.guide-main{display:grid;gap:round(clamp(36px,4vw,56px),1px);max-width:820px}
.guide-sec h2{font-size:round(clamp(28px,2.8vw,40px),1px);margin-bottom:var(--s4)}
.guide-sec p{font-size:18px;line-height:1.7}
.guide-sec p+p{margin-top:var(--s3)}
.tip{display:grid;grid-template-columns:56px 1fr;gap:var(--s5);padding-bottom:round(clamp(36px,4vw,56px),1px);border-bottom:1.5px dashed var(--line)}
.tip-no{display:grid;place-items:center;width:52px;height:52px;border-radius:50%;border:var(--bw) solid var(--ink);background:var(--sun);box-shadow:0 3px 0 var(--ink);font:800 22px/1 var(--display)}
.spice-grid{display:grid;grid-template-columns:repeat(auto-fill,minmax(200px,1fr));gap:var(--s3)}
.spice{padding:var(--s4);border:var(--bw) solid var(--ink);border-radius:var(--r);background:var(--ivory);transition:transform .3s var(--pop),background .2s}
.spice:hover{transform:rotate(-1.5deg);background:var(--sun)}
.spice dt{font:700 19px/1.25 var(--display)}
.spice dd{margin-top:4px;font-size:15px;color:var(--chili-deep);font-weight:600}
.days{display:grid;grid-template-columns:repeat(auto-fill,minmax(220px,1fr));gap:var(--s4)}
.day{padding:var(--s5);border:var(--bw) solid var(--ink);border-radius:var(--r);background:var(--ivory)}
.day:nth-child(3n+2){background:var(--doi)}.day:nth-child(3n){background:var(--sky)}
.day h3{font-size:24px;margin-bottom:var(--s2)}
.day p{font-size:15px!important;line-height:1.55!important}
.callout{padding:var(--s5) var(--s6);border:var(--bw) solid var(--ink);border-radius:var(--r);background:var(--sun)}

/* ============ about ============ */
.promise{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:round(clamp(16px,2vw,28px),1px)}
.promise li{position:relative;padding:var(--s6) var(--s5);border:var(--bw) solid var(--ink);border-radius:var(--r);background:var(--ivory);transition:transform .4s var(--pop),box-shadow .3s}
.promise li:hover{transform:translateY(-6px);box-shadow:var(--lift)}
.promise-icon{display:grid;place-items:center;width:56px;height:56px;margin-bottom:var(--s4);border-radius:50%;background:var(--chili);color:var(--ivory);border:var(--bw) solid var(--ink)}
.promise-icon .icon{width:26px;height:26px}
.promise-no{position:absolute;top:var(--s5);right:var(--s5);font:800 28px/1 var(--display);color:var(--line)}
.promise h3{margin-bottom:var(--s2)}
.promise p{color:var(--muted)}

/* ============ panels, forms ============ */
.panel{position:relative;padding:round(clamp(22px,3vw,32px),1px);border:var(--bw) solid var(--ink);border-radius:var(--r-lg);background:var(--ivory)}
.panel h2{font-size:round(clamp(26px,2.4vw,34px),1px);margin-bottom:var(--s3)}
.panel-sun{background:var(--sun)}
.panel-sun h2 em{color:var(--chili-deep)}
.panel-icon{display:grid;place-items:center;width:52px;height:52px;margin-bottom:var(--s4);border-radius:50%;background:var(--ivory);border:var(--bw) solid var(--ink);color:var(--chili)}
.panel-icon .icon{width:24px;height:24px}
.contact-grid{display:grid;grid-template-columns:minmax(0,7fr) minmax(0,5fr);gap:round(clamp(24px,4vw,56px),1px);align-items:start}
.form-card{box-shadow:var(--lift-lg);display:grid;gap:var(--s5)}
.form-card h2{margin:0}
.contact-side{display:grid;gap:var(--s5)}
.social-rows{display:grid;gap:var(--s2);margin-top:var(--s4)}
.social-rows a{display:grid;grid-template-columns:22px 1fr 18px;align-items:center;gap:var(--s3);min-height:52px;padding:0 var(--s4);border:1.5px solid var(--ink);border-radius:var(--r);font-weight:700;transition:background .2s}
.social-rows a:hover{background:var(--sun)}
.au-form{display:grid;gap:var(--s5)}
.au-form fieldset{display:grid;gap:var(--s5);margin:0;padding:0;border:0;min-width:0}
[data-account-form] fieldset{margin:0;padding:0;border:0;min-width:0}
.au-field{display:grid;gap:var(--s2)}
.au-field label{font-weight:700;font-size:15px}
.au-input{display:flex;align-items:stretch;border:var(--bw) solid var(--ink);border-radius:var(--r-sm);background:var(--white);transition:box-shadow .2s;overflow:hidden}
.au-input:focus-within{box-shadow:4px 4px 0 var(--sun)}
.au-input:has([aria-invalid=true]){border-color:var(--chili);box-shadow:4px 4px 0 var(--doi)}
.au-input input,.au-input select,.au-input textarea{flex:1;min-width:0;min-height:52px;padding:12px 16px;border:0;background:transparent;outline:0;font-size:16px}
.au-input textarea{resize:vertical;min-height:150px}
.au-select{position:relative}.au-select select{appearance:none;cursor:pointer;padding-right:44px}.au-select .icon{position:absolute;right:14px;top:50%;transform:translateY(-50%);pointer-events:none}
.au-input [data-show]{flex:none;min-width:76px;padding:0 16px;border-left:1.5px dashed var(--line);font-size:14px;font-weight:700;color:var(--chili-deep);transition:background .2s}
.au-input [data-show]:hover{background:var(--paper)}
.au-field small{font-size:13px;color:var(--muted)}
.au-error{color:var(--chili-deep)!important;font-weight:700}
[data-feedback],.form-feedback{padding:var(--s3) var(--s4);border-radius:var(--r-sm);background:var(--doi);border:1.5px solid var(--chili);font-weight:600;font-size:15px}
[data-feedback][data-ok=true]{background:var(--leaf-2);border-color:var(--leaf)}
.au-submit{width:100%;min-height:54px}

/* ============ auth ============ */
.auth-page{position:relative;background:var(--leaf);padding-block:var(--sec);border-bottom:var(--bw) solid var(--ink)}
.auth-grid{display:grid;grid-template-columns:minmax(0,6fr) minmax(0,5fr);gap:var(--split-gap);align-items:center}
.auth-single{grid-template-columns:minmax(0,640px);justify-content:center}
.auth-card{position:relative;overflow:hidden;padding:calc(12px + round(clamp(28px,4vw,48px),1px)) round(clamp(24px,4vw,48px),1px) round(clamp(28px,4vw,44px),1px);border:var(--bw) solid var(--ink);border-radius:var(--r-lg);background:var(--ivory);box-shadow:var(--lift-lg)}
.gamcha-card{position:absolute;inset:0 0 auto;border-bottom:var(--bw) solid var(--ink)}
.auth-card .eyebrow{margin-bottom:var(--s3)}
.auth-card h1{font-size:round(clamp(40px,4.4vw,60px),1px)}
.auth-card .au-intro{margin:var(--s3) 0 var(--s5);color:var(--muted);font-size:17px}
.au-recover-link{margin-top:var(--s4);font-size:15px}
.au-recover-link a{display:inline-flex;align-items:center;gap:8px}
.au-recover-link a,.au-switch a{color:var(--chili-deep);font-weight:700;text-decoration:underline;text-underline-offset:3px}
.au-recover-link .icon{width:18px;height:18px}
.au-switch{margin-top:var(--s5);padding-top:var(--s4);border-top:1.5px dashed var(--line);font-size:15px;color:var(--muted)}
.auth-art{position:relative;max-width:420px;width:100%;justify-self:center}
.st-auth{top:-14px;left:-30px}
.note-static{right:-18px;bottom:8%;transform:rotate(-3deg);transition:transform .4s var(--pop)}
.note-static strong{font-size:22px}
.note-static:hover{transform:rotate(0) translateY(-4px)}
.au-receipt{display:grid;gap:var(--s3);padding:var(--s5);border:var(--bw) solid var(--ink);border-radius:var(--r);background:var(--sun)}
.au-receipt h2{font-size:28px}
.au-receipt input{min-height:52px;padding:0 16px;border:var(--bw) solid var(--ink);border-radius:var(--r-sm);background:var(--white);font:600 16px/1 ui-monospace,Menlo,monospace}
.au-receipt-actions{display:flex;flex-wrap:wrap;gap:var(--s3)}

.api-preview{display:flex;align-items:flex-start;gap:10px;margin:0 0 var(--s5);padding:var(--s3) var(--s4);border:1.5px dashed var(--ink);border-radius:var(--r-sm);background:var(--doi);font-size:14px;line-height:1.45}
.api-preview .icon{flex:none;width:18px;height:18px;margin-top:1px;color:var(--chili-deep)}
[data-account-dashboard] .api-preview{margin-bottom:var(--s6)}
.api-off{margin:0 0 var(--s5);padding:var(--s3) var(--s4);border:1.5px solid var(--ink);border-left:6px solid var(--sun);border-radius:var(--r-sm);background:var(--paper-2);font-size:15px;font-weight:600;line-height:1.45}
.form-card .api-off,[data-account-guest] .api-off{margin-bottom:var(--s2)}
/* ============ account ============ */
.acct-id{display:flex;align-items:center;gap:var(--s4);margin-top:var(--s5)}
.avatar-xl{width:72px;height:72px;font-size:32px;border-width:var(--bw);box-shadow:4px 4px 0 var(--ink)}
.acct-id strong{display:block;font:700 22px/1.2 var(--display)}
.acct-id span:not(.avatar){display:block;color:var(--on-dark);font-size:15px;overflow-wrap:anywhere}
.acct{display:grid;grid-template-columns:250px minmax(0,1fr);gap:round(clamp(24px,4vw,48px),1px);align-items:start}
.acct-side{position:sticky;top:calc(var(--header-h) + 24px)}
.acct-nav{display:grid;gap:4px;padding:8px;border:var(--bw) solid var(--ink);border-radius:var(--r);background:var(--ivory);box-shadow:var(--lift)}
.acct-nav a{display:flex;align-items:center;gap:12px;min-height:48px;padding:0 14px;border-radius:var(--r-sm);font-weight:600;font-size:15px;transition:background .2s,color .2s}
.acct-nav a .icon{color:var(--chili);transition:color .2s}
.acct-nav a:hover{background:var(--paper-2)}
.acct-nav a.is-active{background:var(--ink);color:var(--ivory)}.acct-nav a.is-active .icon{color:var(--sun)}
.acct-main{display:grid;gap:round(clamp(20px,2.4vw,28px),1px);min-width:0}
.acct-stats{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:round(clamp(12px,1.6vw,20px),1px)}
.stat{position:relative;display:grid;gap:6px;padding:var(--s5);border:var(--bw) solid var(--ink);border-radius:var(--r);transition:transform .4s var(--pop),box-shadow .3s}
.stat:hover{transform:translateY(-4px);box-shadow:var(--lift)}
.stat-sun{background:var(--sun)}.stat-doi{background:var(--doi)}.stat-sky{background:var(--sky)}
.stat-icon{display:grid;place-items:center;width:46px;height:46px;margin-bottom:var(--s2);border-radius:50%;background:var(--ivory);border:var(--bw) solid var(--ink)}
[data-account-form=logout] .btn .icon{width:20px;height:20px;stroke-width:2}
.stat-icon .icon{width:22px;height:22px;stroke-width:2;color:var(--chili-deep)}
/* each overview icon takes a deep shade of its own card colour */
.stat-sun .stat-icon .icon{color:#9a5a00}.stat-doi .stat-icon .icon{color:#b0412a}.stat-sky .stat-icon .icon{color:#2b6a61}
.stat-label{font-size:14px;font-weight:700}
.stat-num{font:800 round(clamp(32px,3.4vw,46px),1px)/1 var(--display);font-variation-settings:var(--soft)}
.stat-go{position:absolute;top:var(--s5);right:var(--s5);display:grid;place-items:center;width:36px;height:36px;border-radius:50%;background:var(--ink);color:var(--ivory);transition:transform .4s var(--pop)}
.stat-go .icon{width:16px;height:16px}
.stat:hover .stat-go{transform:rotate(-45deg)}
.acct-panel .panel-head{margin-bottom:var(--s4)}
.acct-panel .panel-head h2{font-size:round(clamp(26px,2.4vw,34px),1px);margin:0}
.acct-two{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1fr);gap:round(clamp(20px,2.4vw,28px),1px);align-items:start}
.profile{display:grid;grid-template-columns:auto 1fr;gap:var(--s3) var(--s5);margin-bottom:var(--s5);padding:var(--s4);border-radius:var(--r);background:var(--paper)}
.profile dt{font-weight:700;color:var(--muted)}
.profile dd{overflow-wrap:anywhere;font-weight:600}
.continue-list{display:grid;gap:var(--s2)}
.continue-list a{display:grid;grid-template-columns:56px 1fr auto;gap:var(--s4);align-items:center;padding:var(--s2);border-radius:var(--r);transition:background .2s}
.continue-list a:hover{background:var(--paper-2)}
.continue-list img,.continue-list .thumb{width:56px;height:56px;border-radius:50%;object-fit:cover;border:var(--bw) solid var(--ink);background:var(--clay)}
.continue-list strong{display:block;font:700 18px/1.2 var(--display)}
.cont-bar{display:block;height:8px;margin-top:6px;border-radius:999px;background:var(--paper-2);overflow:hidden;border:1px solid var(--ink)}
.cont-bar i{display:block;height:100%;background:var(--sun)}
.cont-step{font-size:13px;color:var(--muted);font-weight:600}
.continue-list .btn{min-height:40px}
.plan-line{display:flex;align-items:center;justify-content:space-between;gap:var(--s4);flex-wrap:wrap}
.plan-line strong{font:800 32px/1 var(--display)}
.badge{display:inline-flex;align-items:center;min-height:28px;padding:0 12px;border-radius:999px;background:var(--leaf);color:var(--ivory);font-size:12px;font-weight:700;letter-spacing:.06em;text-transform:uppercase}
.guest-panel{max-width:640px}
.guest-panel .actions{margin-top:var(--s5)}
.acct-empty{grid-column:1/-1;display:flex;align-items:center;justify-content:space-between;gap:var(--s4);flex-wrap:wrap;padding:var(--s5);border:var(--bw) dashed var(--ink);border-radius:var(--r)}

/* ============ saved dialog ============ */
.saved-row{display:grid;grid-template-columns:64px 1fr auto;gap:var(--s3);align-items:center;padding:var(--s3) 0;border-bottom:1.5px dashed var(--line)}
.saved-row img,.saved-row .thumb{width:64px;height:64px;border-radius:var(--r-sm);object-fit:cover;border:1.5px solid var(--ink);background:var(--clay)}
.saved-row a{font:700 18px/1.2 var(--display)}
.saved-row button{display:grid;place-items:center;width:40px;height:40px;border-radius:50%;color:var(--chili-deep);transition:background .2s}
.saved-row button:hover{background:var(--doi)}
.saved-empty{display:grid;justify-items:start;gap:var(--s3);padding:var(--s5);border:var(--bw) dashed var(--ink);border-radius:var(--r)}

/* ============ pagination, library ============ */
.pagination{display:flex;flex-wrap:wrap;justify-content:center;align-items:center;gap:var(--s2);margin-top:round(clamp(40px,5vw,64px),1px)}
.pagination a,.pagination span{display:inline-grid;place-items:center;min-width:46px;height:46px;padding:0 12px;border:1.5px solid var(--ink);border-radius:999px;font-weight:700;font-size:15px;transition:background .2s}
.pagination a:hover{background:var(--sun)}
.pagination [aria-current=page]{background:var(--ink);color:var(--ivory)}
.pagination .gap{border:0;min-width:20px}
.library .search-field{max-width:760px}
.cat-row{margin:var(--s5) 0 round(clamp(28px,3vw,40px),1px)}

/* ============ footer ============ */
.site-footer{position:relative;background:var(--chili-deep);color:var(--ivory)}
.foot-edge{border-top:var(--bw) solid var(--ink);border-bottom:var(--bw) solid var(--ink)}
.foot-edge .gamcha{height:14px}
.foot-cta{display:flex;align-items:center;justify-content:space-between;gap:var(--s5) var(--s7);flex-wrap:wrap;padding:round(clamp(48px,6vw,80px),1px) 0 round(clamp(36px,4vw,56px),1px);border-bottom:1.5px solid rgba(255,250,241,.25)}
.foot-cta h2{font-size:round(clamp(44px,5.6vw,84px),1px);color:var(--ivory)}
.foot-cta h2 em{color:var(--sun)}
.foot-cta .search-field{flex:1;max-width:520px;min-width:min(100%,300px)}
.foot-grid{display:grid;grid-template-columns:minmax(0,1.6fr) repeat(4,minmax(0,1fr));gap:var(--s6);padding-block:round(clamp(36px,4vw,56px),1px)}
.foot-brand p{margin:var(--s4) 0 var(--s5);max-width:32ch;color:#f6dfd3}
.socials{display:flex;gap:var(--s2)}
.socials a{display:grid;place-items:center;width:46px;height:46px;border:1.5px solid rgba(255,250,241,.6);border-radius:50%;transition:background .2s,color .2s,transform .3s var(--pop),border-color .2s}
.socials a:hover{background:var(--sun);color:var(--ink);border-color:var(--sun);transform:rotate(-10deg)}
.foot-col h2{font:700 13px/1.3 var(--body);letter-spacing:.12em;text-transform:uppercase;color:var(--sun);margin-bottom:var(--s4)}
.foot-col ul{display:grid;gap:2px}
.foot-col a{display:inline-flex;align-items:center;min-height:36px;color:#fbe9de;transition:color .2s,transform .2s}
.foot-col a:hover{color:var(--ivory);transform:translateX(3px)}
.foot-wordmark{font:700 round(clamp(34px,11.2vw,200px),1px)/1.25 "Baloo Bn",var(--body);text-align:center;color:#ac2d1a;white-space:nowrap;overflow:hidden;user-select:none;margin-bottom:-12px}
.foot-bottom{position:relative;display:flex;align-items:center;justify-content:space-between;gap:var(--s4);min-height:68px;border-top:1.5px solid rgba(255,250,241,.25);font-size:14px;color:#f6dfd3}
.back-top{display:inline-flex;align-items:center;gap:8px;min-height:44px;font-weight:700;color:var(--ivory)}
.back-top:hover .icon{transform:translateY(-3px)}.back-top .icon{transition:transform .3s var(--pop);width:18px;height:18px}

/* ============ toast, loader ============ */
.toast{position:fixed;z-index:70;left:50%;bottom:max(20px,env(safe-area-inset-bottom));max-width:calc(100vw - 32px);padding:12px 20px;border:var(--bw) solid var(--sun);border-radius:999px;background:var(--ink);color:var(--ivory);font-size:15px;font-weight:600;transform:translate(-50%,16px);opacity:0;pointer-events:none;transition:opacity .2s,transform .3s var(--pop)}
.toast.show{opacity:1;transform:translate(-50%,0)}
#site-loader{position:fixed;inset:0;z-index:80;display:grid;grid-template-rows:auto 1fr auto;background:var(--paper);color:var(--ink);visibility:hidden;pointer-events:none;clip-path:inset(0 0 0 0)}
html[data-loading] #site-loader,#site-loader.is-leaving{visibility:visible}
#site-loader.is-leaving{clip-path:inset(0 0 100% 0);transition:clip-path .7s cubic-bezier(.7,0,.2,1)}
#site-loader .gamcha{height:14px;border-block:var(--bw) solid var(--ink)}
.loader-art{display:grid;justify-items:center;align-content:center;gap:var(--s3);padding:var(--s5)}
#site-loader.is-leaving .loader-art{transform:translateY(-40px);opacity:0;transition:transform .5s var(--ease),opacity .35s}
.loader-pot{width:round(clamp(120px,16vw,168px),1px);height:auto;overflow:visible;margin-bottom:var(--s2)}
.ld-lid{transform-box:fill-box;transform-origin:50% 100%;animation:lid .42s ease-in-out infinite alternate}
@keyframes lid{0%{transform:translateY(0) rotate(0)}40%{transform:translateY(-7px) rotate(-5deg)}100%{transform:translateY(-3px) rotate(4deg)}}
.ld-steam path{animation:steam 1.2s ease-in-out infinite;transform-box:fill-box;transform-origin:bottom}
.ld-steam path:nth-child(2){animation-delay:.25s}.ld-steam path:nth-child(3){animation-delay:.5s}
.loader-name{font:800 round(clamp(26px,3vw,36px),1px)/1.1 var(--display);font-variation-settings:var(--soft)}
.loader-line{font:italic 600 18px/1.3 var(--display);color:var(--chili-deep)}
html[data-lang=bn] .loader-line{font-style:normal}
.loader-bar{position:relative;display:block;width:220px;height:14px;margin-top:var(--s3);border:var(--bw) solid var(--ink);border-radius:999px;background:var(--ivory);overflow:hidden}
.loader-bar i{position:absolute;inset:0 auto 0 0;width:0;background:linear-gradient(90deg,transparent 0 46%,rgba(29,85,55,.92) 46% 54%,transparent 54%) 0 0/24px 100%,var(--chili);animation:fill 1s cubic-bezier(.3,.6,.3,1) forwards}
@keyframes fill{to{width:100%}}
/* ============ youtube ============ */
.yt-band{background:var(--ink);color:var(--ivory);border-block:var(--bw) solid var(--ink)}
.yt-grid{display:grid;grid-template-columns:minmax(0,5fr) minmax(0,7fr);gap:var(--split-gap);align-items:center}
.yt-eyebrow{display:flex;align-items:center;gap:8px;margin-bottom:var(--s3)}
.yt-eyebrow .icon{width:22px;height:22px;color:var(--chili)}
.yt-copy h2{color:var(--ivory)}.yt-copy h2 em{color:var(--sun)}
.yt-copy>p:not(.eyebrow){margin-top:var(--s4);font-size:18px;color:var(--on-dark);max-width:44ch}
.yt-stats{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:var(--s3);margin-top:var(--s6);max-width:340px}
.yt-stats div{padding:var(--s3) var(--s4);border:1.5px solid rgba(255,250,241,.3);border-radius:var(--r)}
.yt-stats dt{font-size:12px;font-weight:700;letter-spacing:.08em;text-transform:uppercase;color:var(--on-dark-2)}
html[data-lang=bn] .yt-stats dt{letter-spacing:0;text-transform:none;font-size:13px}
.yt-stats dd{font:800 26px/1.15 var(--display);font-variation-settings:var(--soft);color:var(--sun)}
.yt-copy .actions{margin-top:var(--s6)}
.btn-yt{background:#e3261c;color:var(--white);border-color:var(--ivory)}.btn-yt:hover{background:#c41b12;box-shadow:4px 5px 0 var(--sun)}
.yt-note{margin-top:var(--s4);font-size:13px;color:var(--on-dark-2)}
.yt-media{display:grid;gap:var(--s6);min-width:0}
.yt-player{position:relative;aspect-ratio:16/9;border:var(--bw) solid var(--ivory);border-radius:var(--r);overflow:hidden;background:#000;box-shadow:8px 9px 0 var(--sun)}
.yt-player iframe{position:absolute;inset:0;width:100%;height:100%;border:0}
.yt-poster{position:absolute;inset:0;display:block;width:100%;text-align:left;color:var(--ivory)}
.yt-poster img{width:100%;height:100%;object-fit:cover;transition:transform .8s var(--ease)}
.yt-poster:hover img{transform:scale(1.04)}
.yt-poster::after{content:"";position:absolute;inset:0;background:linear-gradient(transparent 45%,rgba(20,12,8,.85))}
.yt-play{position:absolute;z-index:1;left:50%;top:50%;display:grid;place-items:center;width:84px;height:84px;margin:-42px 0 0 -42px;border-radius:50%;background:#e3261c;border:var(--bw) solid var(--ivory);box-shadow:0 6px 0 rgba(0,0,0,.35);transition:transform .4s var(--pop)}
.yt-play .icon{width:34px;height:34px;fill:var(--white);stroke:var(--white);margin-left:4px}
.yt-poster:hover .yt-play{transform:scale(1.1)}
.yt-caption{position:absolute;z-index:1;left:var(--s5);right:var(--s5);bottom:var(--s4);display:grid;gap:4px}
.yt-caption strong{font:700 round(clamp(19px,1.8vw,26px),1px)/1.2 var(--display);text-wrap:balance}
.yt-caption>span:last-child{font-size:14px;color:var(--on-dark)}
.yt-new{justify-self:start;padding:3px 10px;border-radius:999px;background:var(--sun);color:var(--ink);font-size:12px;font-weight:800;letter-spacing:.06em;text-transform:uppercase}
.yt-list{display:grid;grid-template-columns:repeat(5,minmax(0,1fr));gap:var(--s3)}
.yt-thumb{display:grid;gap:12px;width:100%;text-align:left;color:var(--ivory)}
.yt-thumb-img{position:relative;display:block;aspect-ratio:16/9;border:1.5px solid rgba(255,250,241,.35);border-radius:var(--r-sm);overflow:hidden;transition:border-color .2s,transform .35s var(--pop)}
.yt-thumb-img img{width:100%;height:100%;object-fit:cover}
.yt-thumb-img .icon{position:absolute;right:6px;bottom:6px;width:22px;height:22px;padding:4px;border-radius:50%;background:rgba(20,12,8,.75);fill:var(--white);stroke:none}
.yt-thumb:hover .yt-thumb-img{transform:translateY(-3px);border-color:var(--sun)}
.yt-thumb[aria-pressed=true] .yt-thumb-img{border:var(--bw) solid var(--sun);box-shadow:0 0 0 2px var(--ink),0 0 0 4px var(--sun)}
.yt-thumb-title{display:-webkit-box;-webkit-line-clamp:2;-webkit-box-orient:vertical;overflow:hidden;font-size:13px;font-weight:600;line-height:1.3}
.yt-views{margin-top:-6px;font-size:12px;color:var(--on-dark-2)}

/* ============ meal tabs (handi) ============ */
.meal-tabs{display:flex;flex-wrap:wrap;gap:var(--s2);margin-top:var(--s5)}
.meal-tab{position:relative;display:inline-flex;align-items:center;gap:8px;min-height:40px;padding:0 14px 0 10px;border:1.5px solid var(--ink);border-radius:999px;background:rgba(255,250,241,.55);font-size:14px;font-weight:700;transition:background .2s,color .2s,transform .3s var(--pop)}
.meal-tab .icon{width:18px;height:18px;color:var(--chili-deep)}
.meal-tab:hover{background:var(--ivory);transform:translateY(-2px)}
.meal-tab[aria-pressed=true]{background:var(--ink);color:var(--ivory)}.meal-tab[aria-pressed=true] .icon{color:var(--sun)}
.meal-now{display:none;margin-left:2px;padding:2px 7px;border-radius:999px;background:var(--chili);color:var(--ivory);font-size:11px;font-weight:800;letter-spacing:.04em;text-transform:uppercase}
html[data-lang=bn] .meal-now{text-transform:none;letter-spacing:0}
.meal-tab.is-now .meal-now{display:inline-block}
.meal-note{min-height:1.5em;margin-top:var(--s3)!important;font-size:15px!important;font-weight:600}
.handi-copy .crack-btn{margin-top:var(--s5)}

/* ============ signup perks ============ */
.perks{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:var(--s2);margin:0 0 var(--s6)}
.perks li{display:grid;justify-items:start;align-content:start;gap:var(--s2);padding:var(--s3);border-radius:var(--r);background:var(--paper-2);font-size:14px;font-weight:600;line-height:1.35}
.perk-ic{display:grid;place-items:center;width:36px;height:36px;border-radius:50%;background:var(--sun);border:1.5px solid var(--ink)}
.perk-ic .icon{width:18px;height:18px;color:var(--ink)}
.perks li:nth-child(2) .perk-ic{background:var(--doi)}.perks li:nth-child(3) .perk-ic{background:var(--leaf-2)}
.auth-card .au-intro{margin:var(--s3) 0 var(--s5)}

.reveal{opacity:0;translate:0 28px;transition:opacity .7s ease,translate .8s var(--pop)}
.reveal.in{opacity:1;translate:0 0}

/* ============ stepped spacing tokens (whole pixels per breakpoint) ============ */
@media(min-width:861px) and (max-width:1180px){.ticket{grid-template-columns:minmax(0,1fr)}.ticket-price{text-align:left}.st-ticket{top:-40px;left:auto;right:14px;width:92px;font-size:14px}.st-ticket .icon{width:18px;height:18px}}
@media(max-width:1279px){:root{--gutter:40px;--sec:100px;--sec-tight:56px;--hero-pt:56px;--hero-pb:88px;--ph-pt:40px;--ph-pb:64px;--rh-pb:72px;--head-gap:40px;--grid-y:36px;--grid-x:24px;--split-gap:64px}}
@media(max-width:860px){:root{--gutter:32px;--sec:84px;--sec-tight:48px;--hero-pt:40px;--hero-pb:72px;--ph-pt:32px;--ph-pb:56px;--rh-pb:64px;--head-gap:32px;--grid-y:32px;--grid-x:20px;--split-gap:40px}}
@media(max-width:640px){:root{--gutter:20px;--sec:64px;--sec-tight:40px;--hero-pt:32px;--hero-pb:64px;--ph-pt:28px;--ph-pb:44px;--rh-pb:48px;--head-gap:24px;--grid-y:28px;--grid-x:14px;--split-gap:32px}}
@media(max-width:380px){:root{--grid-y:24px;--grid-x:12px}}
/* ============ responsive ============ */
@media(max-width:1380px){.main-nav a .icon{display:none}.main-nav a{padding:0 14px}.header-bar{gap:var(--s3)}.header-tools .lang-switch{margin-right:var(--s1)}}
@media(max-width:1240px){.nav-login .icon{display:none}}
@media(max-width:1180px){
 .main-nav a{padding:0 9px;font-size:14px}
 .plates{grid-template-columns:repeat(5,minmax(0,1fr));row-gap:var(--s3)}
 .regions{grid-template-columns:repeat(2,minmax(0,1fr))}
 .facts{grid-template-columns:repeat(2,minmax(0,1fr))}
 .notebook{grid-template-columns:repeat(2,minmax(0,1fr));row-gap:40px}
 .notebook .polaroid img{aspect-ratio:auto;height:214px}
 .index-card{min-height:280px}
}
@media(max-width:1120px){
 .header-tools .tool-btn{width:46px;height:46px}.header-tools .tool-btn .icon{width:26px;height:26px;stroke-width:2}
 .hero-try .chip:nth-of-type(5){display:none}
 :root{--header-h:68px}
 .main-nav,.tool-divider,.header-tools .auth-out,.header-tools .account-chip,.header-tools .lang-switch{display:none!important}
 .header-tools{margin-left:auto}
 .menu-trigger{display:inline-grid}
}
@media(max-width:1020px){
 .yt-grid{grid-template-columns:minmax(0,1fr)}
 .yt-copy{display:grid;grid-template-columns:minmax(0,1fr) auto;column-gap:var(--s6);align-items:end}
 .yt-copy>*{grid-column:1}
 .yt-copy .yt-stats{grid-column:2;grid-row:2/5;margin:0;width:300px}
 .recipe-grid{grid-template-columns:repeat(3,minmax(0,1fr))}
 .handi-grid{grid-template-columns:minmax(0,1fr) minmax(0,1fr)}.handi-copy{grid-column:1/-1}
 .notebook{grid-template-columns:repeat(2,minmax(0,1fr));row-gap:40px}
 .foot-grid{grid-template-columns:repeat(4,minmax(0,1fr))}.foot-brand{grid-column:1/-1}
 .recipe-body{grid-template-columns:minmax(0,1fr)}
 .ingredient-panel{position:static;max-height:none}
 .guide-layout,.faq-wrap{grid-template-columns:minmax(0,1fr)}
 .guide-side{position:static}.toc{display:none}
 .side-more{grid-template-columns:repeat(2,minmax(0,1fr))}.side-more .eyebrow{grid-column:1/-1}
 .ingredient-list{display:block;columns:2;column-gap:var(--s6)}.ingredient-list li{break-inside:avoid}
 .acct{grid-template-columns:minmax(0,1fr)}
 .acct-side{position:sticky;top:calc(var(--header-h) + 8px);z-index:5}
 .acct-nav{display:flex;overflow-x:auto;scrollbar-width:none}.acct-nav::-webkit-scrollbar{display:none}
 .acct-nav a{flex:none}
 .acct-two{grid-template-columns:minmax(0,1fr)}
}
@media(max-width:860px){
  .split,.split-even,.contact-grid{grid-template-columns:minmax(0,1fr)}
 .split-figure{max-width:400px}
 .hero{grid-template-columns:minmax(0,1.3fr) minmax(0,.7fr);gap:28px}
 .hero h1{font-size:round(clamp(42px,6.6vw,56px),1px)}
 .hero{grid-template-columns:minmax(0,1.15fr) minmax(0,.85fr)}
 .note-card{right:-10px;bottom:-22px;max-width:180px;padding:8px 12px}.note-card strong{font-size:20px}.note-card .note-meta{display:none}
 .st-hero{left:-14px;top:-18px}
 .recipe-lead{grid-template-columns:minmax(0,1fr) minmax(0,230px);gap:28px;align-items:start}
 .recipe-photo{max-width:230px;margin-top:56px}
 .facts{grid-template-columns:repeat(2,minmax(0,1fr))}
 .auth-grid{grid-template-columns:minmax(0,600px);justify-content:center}
 .auth-art{display:none}
 .contact-side{grid-template-columns:repeat(2,minmax(0,1fr));align-items:start}
 .page-hero-in{grid-template-columns:minmax(0,1fr) auto;align-items:start}
 .hero-badge{width:96px;font-size:12px;margin-top:4px}.hero-badge .icon{width:20px;height:20px}.hero-badge>span{padding-inline:8px}
 .plates{display:flex;overflow-x:auto;scroll-snap-type:x mandatory;scroll-padding-inline:var(--gutter);margin-inline:calc(var(--gutter) * -1);padding:10px var(--gutter) 12px;scrollbar-width:none}
 .plates::-webkit-scrollbar{display:none}
 .plate{flex:0 0 108px;scroll-snap-align:start}
 .plate-art{width:84px}
 .cat-row{flex-wrap:nowrap;overflow-x:auto;margin-inline:calc(var(--gutter) * -1);padding:4px var(--gutter) 10px;scrollbar-width:none}.cat-row::-webkit-scrollbar{display:none}
 .promise{grid-template-columns:minmax(0,1fr)}
 .grid-3{grid-template-columns:repeat(2,minmax(0,1fr))}
}
@media(max-width:700px){
 .hero{grid-template-columns:minmax(0,1fr)}
 .hero-figure{max-width:380px}
 .plans{grid-template-columns:minmax(0,1fr);max-width:520px}
}
@media(max-width:640px){
 body{font-size:16px}
 .side-more{grid-template-columns:minmax(0,1fr)}
 .yt-copy{display:block}.yt-copy .yt-stats{width:auto;margin-top:var(--s5)}
 .yt-list{display:flex;overflow-x:auto;scroll-snap-type:x mandatory;scroll-padding-inline:var(--gutter);margin-inline:calc(var(--gutter) * -1);padding:4px var(--gutter) 8px;scrollbar-width:none}.yt-list::-webkit-scrollbar{display:none}
 .yt-list li{flex:0 0 46%;scroll-snap-align:start}
 .yt-play{width:64px;height:64px;margin:-32px 0 0 -32px}.yt-play .icon{width:26px;height:26px}
 .yt-caption{left:var(--s4);right:var(--s4);bottom:var(--s3)}
 .meal-tabs{flex-wrap:nowrap;overflow-x:auto;margin-inline:calc(var(--gutter) * -1);padding:4px var(--gutter) 6px;scrollbar-width:none}.meal-tabs::-webkit-scrollbar{display:none}.meal-tab{flex:none}
 .perks{grid-template-columns:minmax(0,1fr);gap:6px}.perks li{grid-template-columns:36px 1fr;align-items:center;padding:10px 12px}
 .recipe-lead{grid-template-columns:minmax(0,1fr)}
 .recipe-photo{order:-1;max-width:300px;margin-top:0;justify-self:center}
 .contact-side{grid-template-columns:minmax(0,1fr)}
 .ingredient-list{columns:1}
 .recipe-grid,.grid-3{grid-template-columns:repeat(2,minmax(0,1fr))}
 .card h3{font-size:18px}.card-meta{font-size:11px;margin-top:var(--s3)}
 .card-save{width:38px;height:38px;top:calc(var(--bw) + 8px);right:calc(var(--bw) + 8px)}.card-save .icon{width:20px;height:20px}
 .hero h1{font-size:round(clamp(42px,12vw,60px),1px)}
 .note-card{right:-4px;bottom:-24px;max-width:210px}.note-card strong{font-size:22px}
 .st-hero{left:4px;top:-14px}
 .hero-figure{margin-right:10px}
 .search-lg{min-height:58px}.search-lg .btn{min-height:48px;padding:0 18px}
 .search-field{padding-left:14px}
 .handi-grid{grid-template-columns:minmax(0,1fr)}.handi-stage{max-width:220px}.handi-reveal{padding:28px}.handi-pick,.handi-empty{min-height:220px}
 .crack-btn{width:100%}.crack-face{width:100%;justify-content:center}
 .handi-fridge{grid-template-columns:auto minmax(0,1fr);gap:14px 16px;margin-top:0}.handi-fridge-btn{grid-column:1/-1;width:100%}.handi-fridge-ic{width:48px;height:48px}.handi-fridge-txt strong{font-size:19px}.handi-fridge-txt span{font-size:15px}
 .polaroid{max-width:320px;width:100%;justify-self:center}
 .regions{grid-template-columns:minmax(0,1fr)}
 .ticket{grid-template-columns:minmax(0,1fr);padding:20px 26px}.ticket-price{text-align:left}.st-ticket,.st-plan{width:92px;font-size:14px}.st-ticket .icon,.st-plan .icon{width:18px;height:18px}.st-ticket{top:-40px;left:auto;right:14px}
 .st-table{right:-6px}.st-recipe{left:-6px;top:-8px}
 .page-hero-in{grid-template-columns:minmax(0,1fr)}.hero-badge{display:none}
 .facts{grid-template-columns:repeat(2,minmax(0,1fr))}
 .recipe-actions .btn-sun,.recipe-actions #start-cook{flex:1 1 100%}
 .recipe-actions .btn-light,.recipe-actions .btn-ghost-light{flex:1 1 0;min-width:0;padding:0 14px}
 .recipe-actions .tool-outline{flex:none}
 .step-list li{grid-template-columns:42px 1fr;gap:var(--s3)}.step-number{width:40px;height:40px;font-size:17px}.step-list p{font-size:17px;padding-top:6px}
 .cook-ings ul{columns:1}
 .tip{grid-template-columns:minmax(0,1fr);gap:var(--s3)}
 .foot-grid{grid-template-columns:repeat(2,minmax(0,1fr));gap:var(--s6) var(--s5)}
 .foot-cta .search-field .btn{padding:0 16px}
 .foot-bottom{flex-direction:column;justify-content:center;gap:0;padding-block:var(--s3)}
 .sheet-auth{grid-template-columns:minmax(0,1fr)}
 .search-close{top:-14px;right:-6px}
 .acct-stats{grid-template-columns:minmax(0,1fr)}
 .stat{grid-template-columns:46px 1fr;align-items:center;column-gap:var(--s3)}.stat-icon{grid-row:span 2;margin:0}.stat-go{top:50%;transform:translateY(-50%)}.stat:hover .stat-go{transform:translateY(-50%) rotate(-45deg)}
 .continue-list a{grid-template-columns:48px 1fr}.continue-list .btn{display:none}
}
@media(max-width:520px){
 .notebook,.notebook-3{grid-template-columns:minmax(0,1fr)}.index-card{min-height:0}.notebook .polaroid img{aspect-ratio:1.1;height:auto}
}
@media(max-width:380px){
 .brand{gap:8px}.brand-text{font-size:17px}.brand-mark{width:36px;height:36px}
 .header-tools{gap:0}.header-tools .tool-btn{width:40px;height:40px}.header-tools .tool-btn .icon{width:24px;height:24px}
 .search-lg .btn{padding:0 14px;font-size:14px}
}
@media(prefers-reduced-motion:reduce){
 html{scroll-behavior:auto}
 *,*::before,*::after{animation-duration:.001ms!important;animation-iteration-count:1!important;transition-duration:.001ms!important;animation-delay:0s!important;transition-delay:0s!important}
 .marquee{overflow-x:auto;scrollbar-width:none}.marquee-track{animation:none!important}.marquee ul[aria-hidden]{display:none}
 .reveal{opacity:1;translate:none}
 #site-loader{display:none}
}
@media print{
 .site-header,.site-footer,.recipe-actions,.related,.marquee,.sticker,.cook-dialog,.toast,#site-loader,[data-cook-shortcut],#reset-ingredients,.recipe-photo,.crumb,.cat-pill,.lang-note{display:none!important}
 body{background:#fff;font-size:11pt}
 .page-hero{background:#fff;color:#000;border:0;padding:0}.page-hero h1{color:#000}
 .recipe-lead,.recipe-body{display:block;padding:0}
 .ingredient-panel{position:static;box-shadow:none;border:1px solid #999;max-height:none;margin:12pt 0}
 .ingredient-row input{display:none}.step-list li{break-inside:avoid}
}
'''

# ------------------------------------------------------------------ fridge finder (/fridge/)
CSS += r'''
/* Current refinement: compact nav, footer language, paired handi actions. */
.main-nav{gap:0}
.main-nav a{padding-inline:14px}
@media(max-width:1380px){.main-nav a{padding-inline:13px}}
@media(max-width:1180px){.main-nav a{padding-inline:12px}}
.footer-language{display:flex;align-items:center;gap:16px}
.footer-language>span{display:flex;align-items:center;gap:8px}
.footer-language .lang-switch{color:var(--ink)}
.footer-language .icon{stroke-width:2}
.handi-actions{display:flex;align-items:center;gap:12px;margin-top:24px;flex-wrap:nowrap}
.handi-copy .handi-actions .crack-btn{margin-top:0;width:auto;flex:none}
.handi-actions .crack-face{min-height:50px;gap:8px;padding:0 14px 0 6px;font-size:14px}
.handi-actions .crack-face .icon{width:34px;height:34px;padding:6px}
.handi-open-fridge{min-height:56px;padding-inline:14px;font-size:14px;gap:7px;flex-shrink:0;background:var(--ivory)}
.handi-open-fridge .icon{width:20px;height:20px;stroke-width:2}
@media(max-width:640px){.foot-bottom{gap:16px;padding-block:24px}.handi-actions{gap:10px}.handi-actions .crack-face{padding-right:12px}.handi-open-fridge{padding-inline:12px}}
@media(max-width:374px){.handi-actions{gap:8px}.handi-actions .crack-face{font-size:13px;gap:6px;padding-right:10px}.handi-actions .crack-face .icon{width:30px;height:30px}.handi-open-fridge{font-size:13px;padding-inline:10px;gap:6px}}
/* ============ refinements: hero note, facts, ingredients, swaps, pagination ============ */
.note-card{gap:6px;padding:14px 20px 16px;max-width:270px}
.note-card .eyebrow{margin:0;line-height:1.3}
.note-slide{gap:4px}
.note-card strong{line-height:1.1}
.note-meta{line-height:1.45}
.sticker .icon{width:26px;height:26px;stroke-width:2}
.facts{display:flex;flex-wrap:wrap;gap:12px;max-width:none;margin-top:var(--s6)}
.fact{flex:0 1 auto;column-gap:12px;row-gap:4px;padding:14px 20px 14px 16px;min-width:0}
.fact dt,.fact dd{white-space:nowrap}
.fact dt{line-height:1.2}
.fact dd{line-height:1.15}
.time-disclaimer{margin-top:14px!important}
.recipe-preview-notice{margin-top:20px}
.recipe-intro .recipe-actions{margin-top:var(--s6)}
.ingredient-panel{display:flex;flex-direction:column;overflow:hidden;border-top:var(--bw) solid var(--ink);padding-top:calc(var(--s5) + 8px);background:linear-gradient(var(--chili),var(--chili)) top/100% 8px no-repeat,var(--ivory)}
.ingredient-panel .ingredient-list{flex:1 1 auto;min-height:0;overflow:auto;overscroll-behavior:contain;scrollbar-width:thin;margin-inline:-6px;padding-inline:6px}
.ingredient-panel .panel-head,.ingredient-panel .lang-note,#reset-ingredients{flex:none}
#reset-ingredients{align-self:flex-start;margin-top:var(--s3)}
#reset-ingredients:disabled{opacity:.4;cursor:not-allowed;text-decoration-color:transparent}
#reset-ingredients:disabled .icon{transform:none}
.swaps-head{align-items:end}
.swaps-title{display:grid;gap:0;max-width:640px}
.swaps-title h2{margin:0}
.swaps-title p{margin-top:var(--s3);max-width:56ch}
.swap-search{flex:0 1 380px;min-height:52px;padding-right:6px}
.swap-search input{font-size:15px}
.swap-clear{display:grid;place-items:center;flex:none;width:36px;height:36px;border-radius:50%;color:var(--ink);transition:background .2s}
.swap-clear:hover{background:var(--paper-2)}
.swap-clear .icon{width:18px;height:18px;stroke-width:2}
.swaps-more{margin-top:round(clamp(16px,2vw,24px),1px)}
.swaps-all{margin-top:40px;text-align:center}
.swaps-all .btn[aria-expanded=true] .icon{transform:rotate(180deg)}
.swaps-all .btn .icon{transition:transform .3s var(--pop)}
.swaps-empty{display:flex;align-items:center;gap:10px;margin-top:8px;padding:20px 22px;border:1.5px dashed var(--ink);border-radius:var(--r);background:var(--ivory);color:var(--muted)}
.swaps-empty .icon{width:20px;height:20px;stroke-width:2;color:var(--chili)}
.swaps-empty[hidden],.swaps-all[hidden],.swap-card[hidden]{display:none}
.pagination{gap:10px}
.pagination>a,.pagination>span{display:grid;place-items:center;width:46px;min-width:46px;height:46px;padding:0;border:1.5px solid var(--ink);border-radius:50%;font-weight:700;font-size:15px;line-height:1;background:var(--ivory);transition:background .2s,color .2s,transform .3s var(--pop)}
.pagination>a:hover{background:var(--sun);transform:translateY(-2px)}
.pagination>[aria-current=page]{background:var(--ink);color:var(--ivory)}
.pagination>.gap{width:auto;min-width:16px;border:0;background:none}
.pagination>a .icon{width:20px;height:20px;stroke-width:2}
.pagination span span,.pagination a span{border:0;width:auto;height:auto;min-width:0;padding:0;background:none}
@media(max-width:860px){.swap-search{flex:1 1 100%}}
@media(max-width:640px){.fact{padding:12px 14px;column-gap:10px}.facts{gap:10px}.pagination{gap:8px}.pagination>a,.pagination>span{width:42px;min-width:42px;height:42px;font-size:14px}}
/* ============ membership preview + recipe sharing ============ */
#membership-plans{scroll-margin-top:calc(var(--header-h) + 32px)}
.premium-preview .section-head .eyebrow{display:flex;align-items:center;gap:8px}
.premium-preview .section-head .eyebrow .icon{width:18px;height:18px;stroke-width:2}
.premium-grid{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:28px}
.premium-card{display:flex;flex-direction:column;min-width:0;overflow:hidden;border:var(--bw) solid var(--ink);border-radius:var(--r);background:var(--ivory);box-shadow:var(--lift);transition:transform .4s var(--ease),box-shadow .4s var(--ease)}
@media(hover:hover){.premium-card:hover{transform:translateY(-4px);box-shadow:var(--lift-lg)}}
.premium-photo{position:relative;aspect-ratio:1.3;overflow:hidden;border-bottom:var(--bw) solid var(--ink);background:var(--clay)}
.premium-photo img{display:block;width:100%;height:100%;object-fit:cover;transition:transform .7s var(--ease)}
.premium-photo::after{content:"";position:absolute;inset:55% 0 0;background:linear-gradient(transparent,rgba(42,26,18,.72));pointer-events:none}
.premium-badge{position:absolute;top:14px;left:14px;z-index:1;display:inline-flex;align-items:center;gap:7px;min-height:34px;padding:0 12px;border:1.5px solid var(--ink);border-radius:999px;background:var(--sun);color:var(--ink);font-size:13px;font-weight:800}
.premium-badge .icon{width:17px;height:17px;stroke-width:2}
.premium-demo{position:absolute;bottom:16px;left:20px;z-index:1;font-size:12px;font-weight:700;letter-spacing:.1em;text-transform:uppercase;color:var(--ivory)}
html[data-lang=bn] .premium-demo{letter-spacing:0;text-transform:none}
.premium-copy{display:flex;flex-direction:column;flex:1;gap:12px;padding:24px}
.premium-copy .eyebrow{margin:0;font-size:12px;color:var(--chili-deep)}
.premium-copy h3{font-size:26px;line-height:1.2}
.premium-subtitle{font-size:15px;line-height:1.5;color:var(--muted)}
.premium-card-foot{display:grid;justify-items:stretch;gap:16px;margin-top:auto;padding-top:12px}
.premium-card-foot .btn{font-size:14px;padding-inline:12px;min-height:48px}
.premium-card-foot .icon{width:18px;height:18px;stroke-width:2}
.premium-public{display:flex;align-items:center;justify-content:center;gap:8px;min-height:32px;color:var(--chili-deep);font-size:14px;font-weight:700;text-decoration:underline;text-underline-offset:4px}
.premium-notice{display:flex;align-items:flex-start;gap:12px;margin-top:32px;padding:18px 20px;border:1.5px dashed var(--ink);border-radius:var(--r);background:var(--ivory);font-size:14px;line-height:1.5;color:var(--muted)}
.premium-notice .icon{width:22px;height:22px;stroke-width:2;color:var(--ink)}
.recipe-share{padding-bottom:var(--sec)}
.share-copy-fallback{margin-top:16px;overflow-wrap:anywhere;font-size:14px;color:var(--chili-deep)}
.share-panel{position:relative;padding:32px;border:var(--bw) solid var(--ink);border-radius:var(--r);background:var(--paper-2);box-shadow:var(--lift)}
.share-copy{display:grid;grid-template-columns:56px minmax(0,1fr);gap:20px;align-items:start}
.share-stamp{display:grid;place-items:center;width:56px;height:56px;border:var(--bw) solid var(--ink);border-radius:50%;background:var(--sun)}
.share-stamp .icon{width:26px;height:26px;stroke-width:2}
.share-copy .eyebrow{margin:0 0 10px}
.share-copy h2{font-size:36px;line-height:1.15}
.share-copy h2+p{margin-top:12px;font-size:16px;line-height:1.5;color:var(--muted)}
.share-controls{display:flex;flex-wrap:wrap;gap:12px;margin:24px 0 0 76px}
.share-controls .btn{min-height:48px;font-size:14px;padding-inline:18px;background:var(--ivory)}
.share-controls .btn-primary{background:var(--chili)}
.share-controls .icon{width:20px;height:20px;stroke-width:2}
.share-controls [data-recipe-social=facebook] .icon{color:#1753a2}
.share-controls [data-recipe-social=whatsapp] .icon{color:#176b3b}
.share-controls [data-recipe-social=pinterest] .icon{color:var(--chili-deep)}
@media(max-width:1120px){.premium-grid{gap:20px}.premium-copy{padding:20px}.premium-copy h3{font-size:23px}}
@media(max-width:860px){.premium-grid{grid-template-columns:minmax(0,1fr);gap:24px}.premium-card{display:grid;grid-template-columns:minmax(0,.8fr) minmax(0,1fr)}.premium-photo{aspect-ratio:auto;border-bottom:0;border-right:var(--bw) solid var(--ink);min-height:300px}.premium-copy h3{font-size:26px}}
@media(max-width:640px){.share-panel{padding:24px 20px}.share-copy{grid-template-columns:44px minmax(0,1fr);gap:14px}.share-stamp{width:44px;height:44px}.share-stamp .icon{width:22px;height:22px}.share-copy h2{font-size:28px}.share-copy .eyebrow{font-size:10px;letter-spacing:.08em}.share-controls{margin-left:0;display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:10px}.share-controls .btn{padding-inline:10px;gap:7px}.share-controls>[data-recipe-native]{grid-column:1/-1}.premium-card{display:flex}.premium-photo{aspect-ratio:1.3;min-height:0;border-right:0;border-bottom:var(--bw) solid var(--ink)}.premium-copy{padding:24px}.premium-notice{padding:16px}.premium-grid{gap:28px}}
@media print{.recipe-share,.premium-preview{display:none!important}}

.card-time{display:inline-flex;align-items:center;gap:5px;text-transform:none;letter-spacing:0;color:var(--muted);font-size:12px;font-weight:600}
.card-time .icon{width:15px;height:15px;stroke-width:2}
.recipe-preview-badge{position:absolute;top:12px;left:12px;display:inline-flex;align-items:center;gap:5px;max-width:calc(100% - 72px);min-height:30px;padding:0 9px;border:1.5px solid var(--ink);border-radius:999px;background:var(--sun);color:var(--ink);font:800 11px/1.2 var(--body);z-index:1}
.recipe-preview-badge .icon{width:15px;height:15px;stroke-width:2}
.preview-label-short{display:none}
@media(max-width:640px){.recipe-preview-badge{font-size:11px;white-space:nowrap}.preview-label-full{display:none}.preview-label-short{display:inline}}
.card-plan-link{display:flex;align-items:center;gap:6px;width:fit-content;min-height:28px;margin-top:8px;font:700 12px/1.3 var(--body);color:var(--chili-deep);text-decoration:underline;text-underline-offset:3px}
.card-plan-link .icon{width:15px;height:15px;stroke-width:2}
.time-disclaimer{margin-top:16px!important;max-width:58ch;font-size:13px!important;line-height:1.5;color:var(--on-dark-2)!important}
.recipe-preview-notice{display:flex;align-items:center;flex-wrap:wrap;gap:8px;margin-top:16px;padding:12px 14px;border:1px dashed rgba(255,250,241,.5);border-radius:var(--r-sm);font-size:13px;color:var(--ivory)}
.recipe-preview-notice .icon{width:18px;height:18px;stroke-width:2}
.recipe-preview-notice a{font-weight:700;text-decoration:underline;text-underline-offset:3px;color:var(--sun)}
.premium-time{display:flex;align-items:center;gap:6px;color:var(--muted);font-size:13px}
.premium-time .icon{width:17px;height:17px;stroke-width:2}
.fr-grp:last-child{padding-bottom:24px}

/* ============ fridge finder ============ */
.fr-tool{display:grid;grid-template-columns:380px minmax(0,1fr);gap:48px;align-items:start}
.fr-panel{position:sticky;top:calc(var(--header-h) + 24px);max-height:calc(100vh - var(--header-h) - 48px);overflow:auto;overscroll-behavior:contain;padding:28px 24px 0;border:var(--bw) solid var(--ink);border-radius:var(--r);background:var(--ivory);box-shadow:var(--lift);scrollbar-width:none}
.fr-panel::-webkit-scrollbar{display:none}
.fr-step{display:flex;align-items:center;gap:12px;margin-bottom:16px}
.fr-meals+.fr-step{margin-top:28px;padding-top:24px;border-top:1.5px dashed rgba(42,26,18,.22)}
.fr-num{display:grid;place-items:center;flex:none;width:34px;height:34px;border-radius:50%;background:var(--chili);color:var(--ivory);font:800 16px/1 var(--display)}
.fr-step h2{font-size:22px;line-height:1.2;white-space:nowrap}
.fr-hint{margin:0 0 16px;font-size:14px;line-height:1.5;color:var(--muted)}
.fr-chip{display:inline-flex;align-items:center;gap:6px;min-height:38px;padding:0 14px;border:1.5px solid var(--ink);border-radius:999px;background:var(--white);font-size:14px;font-weight:600;line-height:1.15;text-align:left;transition:background .2s,color .2s,transform .3s var(--pop)}
.fr-chip:hover{background:var(--sun);transform:translateY(-2px)}
.fr-chip .icon{width:18px;height:18px;color:var(--chili);stroke-width:2;transition:color .2s}
.fr-chip[aria-pressed=true]{background:var(--ink);color:var(--ivory)}
.fr-chip[aria-pressed=true] .icon{color:var(--sun)}
.fr-chip .fr-tick{display:none;width:18px;height:18px;stroke-width:2}
.fr-chip[aria-pressed=true] .fr-tick{display:block}
.fr-meals{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:8px}
.fr-meals .fr-chip{justify-content:center;padding:0 8px}
.fr-switch{display:grid;grid-template-columns:minmax(0,1fr) 46px;gap:12px;align-items:center;margin:0 0 16px;padding:12px 14px;border-radius:var(--r-sm);background:var(--sky);font-size:14px;line-height:1.4;font-weight:600;cursor:pointer}
.fr-switch>.fr-track{grid-column:2;grid-row:1;margin-top:0}
.fr-switch>span:last-child{grid-column:1;grid-row:1}
.fr-switch small{display:block;margin-top:2px;font-weight:500;color:var(--muted)}
.fr-switch input{position:absolute;opacity:0;pointer-events:none}
.fr-track{position:relative;width:46px;height:26px;margin-top:1px;border:1.5px solid var(--ink);border-radius:999px;background:var(--white);transition:background .25s}
.fr-track::after{content:"";position:absolute;top:3px;left:3px;width:17px;height:17px;border-radius:50%;background:var(--ink);transition:transform .3s var(--pop),background .25s}
.fr-switch input:checked+.fr-track{background:var(--leaf)}
.fr-switch input:checked+.fr-track::after{transform:translateX(20px);background:var(--ivory)}
.fr-switch input:focus-visible+.fr-track{outline:3px solid var(--orange);outline-offset:2px}
.fr-search{min-height:50px;margin-bottom:6px;background:var(--white)}
.fr-search input{font-size:15px}
.fr-grp{padding:20px 0;border-top:1.5px dashed rgba(42,26,18,.22)}
.fr-grp:first-child{border-top:0}
.fr-grp h3{display:flex;align-items:center;gap:8px;margin-bottom:12px;font:700 15px/1.2 var(--body)}
.fr-grp h3 .icon{width:20px;height:20px;color:var(--chili);stroke-width:2}
.fr-grp h3 b{display:grid;place-items:center;min-width:24px;height:24px;margin-left:auto;padding:0 7px;border:1.5px solid var(--ink);border-radius:999px;background:var(--sun);font-size:12px;line-height:1}
.fr-chips{display:flex;flex-wrap:wrap;gap:8px}
.fr-more{margin-top:6px;min-height:36px;font-size:14px;font-weight:700;color:var(--chili-deep);text-decoration:underline;text-underline-offset:4px}
.fr-panel-foot{position:sticky;bottom:0;z-index:1;display:flex;justify-content:space-between;align-items:center;gap:12px;margin:16px -24px 0;padding:12px 24px;border-top:var(--bw) solid var(--ink);background:var(--ivory)}
.fr-panel-foot button{display:inline-flex;align-items:center;gap:6px;min-height:40px;font-weight:700;color:var(--chili-deep)}
.fr-panel-foot .icon{width:18px;height:18px;stroke-width:2}
.fr-picked{font-size:14px;font-weight:600;color:var(--muted)}
.fr-nothing{padding:12px 0;font-size:14px;color:var(--muted)}
/* results */
.fr-bar{display:flex;flex-wrap:wrap;align-items:center;justify-content:space-between;gap:14px 20px;min-height:52px;margin-bottom:20px}
.fr-bar h2{font-size:round(clamp(26px,2.4vw,36px),1px);line-height:1.1}
.fr-bar h2 em{color:var(--chili)}
.fr-tools{display:flex;flex-wrap:wrap;align-items:center;gap:10px}
.fr-seg{display:inline-flex;padding:4px;border:1.5px solid var(--ink);border-radius:999px;background:var(--ivory)}
.fr-seg button{display:inline-flex;align-items:center;gap:6px;min-height:34px;padding:0 14px;border-radius:999px;font-size:14px;font-weight:700;transition:background .2s,color .2s}
.fr-seg button .icon{width:17px;height:17px;stroke-width:2}
.fr-seg button[aria-pressed=true]{background:var(--ink);color:var(--ivory)}
.fr-basket{display:flex;flex-wrap:wrap;align-items:center;gap:8px;margin-bottom:40px;padding:12px 14px;border-radius:var(--r-sm);background:var(--paper-2)}
.fr-basket>span{margin-right:4px;font-size:13px;font-weight:700;letter-spacing:.08em;text-transform:uppercase;color:var(--chili-deep)}
html[data-lang=bn] .fr-basket>span{letter-spacing:0;text-transform:none}
.fr-tag{display:inline-flex;align-items:center;gap:6px;min-height:32px;padding:0 8px 0 13px;border-radius:999px;background:var(--ink);color:var(--ivory);font-size:13px;font-weight:600;transition:background .2s}
.fr-tag .icon{width:16px;height:16px;stroke-width:2.2}
.fr-tag:hover{background:var(--chili)}
.fr-pile{margin-bottom:64px;scroll-margin-top:calc(var(--header-h) + 20px)}
.fr-pile-head{display:flex;align-items:center;gap:16px;margin-bottom:28px;padding-bottom:20px;border-bottom:1.5px dashed rgba(42,26,18,.22)}
.fr-pile-ic{display:grid;place-items:center;flex:none;width:52px;height:52px;border:var(--bw) solid var(--ink);border-radius:50%}
.fr-pile-ic .icon{width:26px;height:26px;stroke-width:2}
.fr-pile-head h3{font-size:round(clamp(22px,2vw,28px),1px);line-height:1.15}
.fr-pile-head p{margin-top:3px;font-size:15px;color:var(--muted)}
.fr-pile-head .fr-n{display:grid;place-items:center;min-width:40px;height:40px;margin-left:auto;padding:0 10px;border:1.5px solid var(--ink);border-radius:999px;font-weight:800;font-size:14px;background:var(--ivory)}
.k-ready .fr-pile-ic{background:var(--leaf-2)}.k-swap .fr-pile-ic{background:var(--sun)}.k-one .fr-pile-ic{background:var(--doi)}.k-shop .fr-pile-ic{background:var(--sky)}.k-more .fr-pile-ic{background:var(--clay)}
.fr-grid{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:var(--grid-y) var(--grid-x)}
.fr-fit{margin-top:8px;font-size:14px;line-height:1.45;color:var(--muted)}
.fr-fit b{color:var(--ink);font-weight:700}
.fr-note{display:grid;grid-template-columns:34px minmax(0,1fr);gap:12px;align-items:start;margin-top:14px;padding-top:14px;border-top:1.5px dashed rgba(42,26,18,.22)}
.fr-note-ic{display:grid;place-items:center;width:34px;height:34px;border:1.5px solid var(--ink);border-radius:50%;color:var(--ink)}
.fr-note-ic .icon{width:18px;height:18px;stroke-width:2}
.fr-note-need .fr-note-ic{background:var(--doi)}
.fr-note-swap .fr-note-ic{background:var(--sun)}
.fr-note-k{display:flex;align-items:center;min-height:34px;font-size:12px;line-height:1.3;font-weight:800;letter-spacing:.08em;text-transform:uppercase;color:var(--chili-deep)}
html[data-lang=bn] .fr-note-k{letter-spacing:0;text-transform:none;font-size:13px}
.fr-note-swap .fr-note-k{color:var(--leaf)}
.fr-note-v{margin-top:-4px;font-size:14px;line-height:1.5;color:var(--ink)}
.fr-need{display:flex;flex-wrap:wrap;gap:6px;margin-top:-2px}
.fr-need>span{display:inline-block;padding:5px 11px;border:1.5px solid var(--ink);border-radius:999px;background:var(--ivory);font-size:13px;font-weight:600;line-height:1.2}
.fr-show{margin-top:28px}
.fr-empty{display:grid;justify-items:start;gap:14px;padding:round(clamp(28px,4vw,48px),1px);border:var(--bw) dashed var(--ink);border-radius:var(--r);background:var(--ivory)}
.fr-empty .fr-empty-ic{display:grid;place-items:center;width:72px;height:72px;border:var(--bw) solid var(--ink);border-radius:50%;background:var(--sun)}
.fr-empty .fr-empty-ic .icon{width:36px;height:36px;stroke-width:2}
.fr-empty h3{font-size:round(clamp(24px,2.4vw,32px),1px)}
.fr-empty p{max-width:46ch;color:var(--muted)}
.fr-jump{display:none}
/* how it works */
.fr-how{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:round(clamp(16px,2vw,24px),1px)}
.fr-how article{display:flex;flex-direction:column;gap:10px;padding:28px 24px;border:var(--bw) solid var(--ink);border-radius:var(--r);background:var(--ivory);box-shadow:var(--lift)}
.fr-how .fr-pile-ic{margin-bottom:8px}
.fr-how h3{font-size:22px;line-height:1.15}
.fr-how p{font-size:15px;line-height:1.5;color:var(--muted)}
/* swaps */
.swaps{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:round(clamp(16px,2vw,24px),1px)}
.swap-card{display:flex;flex-direction:column;gap:12px;padding:24px;border:var(--bw) solid var(--ink);border-radius:var(--r);background:var(--ivory)}
.swap-no{display:flex;align-items:center;gap:10px;font:800 21px/1.15 var(--display);font-variation-settings:var(--soft)}
.swap-no .icon{flex:none;width:38px;height:38px;padding:8px;border-radius:50%;background:var(--sun);stroke-width:2}
.swap-use{font-size:16px;line-height:1.5}
.swap-for{margin-top:auto;padding-top:12px;border-top:1.5px dashed rgba(42,26,18,.22);font-size:13px;line-height:1.45;color:var(--muted)}
.swap-for b{color:var(--ink)}
.swaps-all .swaps{text-align:left}
.swaps-all summary{display:inline-flex;align-items:center;gap:8px;cursor:pointer;list-style:none}
.swaps-all summary::-webkit-details-marker{display:none}
.swaps-all[open] summary .icon{transform:rotate(180deg)}
.swaps-all .swaps{margin-top:24px}
.fr-grid{row-gap:0}
.fr-grid>.card{display:grid;grid-row:span 6;grid-template-rows:subgrid;row-gap:0;margin-bottom:var(--grid-y);align-content:start}
.fr-grid>.card>.card-img{grid-row:1}
.fr-grid>.card>.card-meta{grid-row:2}
.fr-grid>.card>h3{grid-row:3}
.fr-grid>.card>.card-sub{grid-row:4}
.fr-grid>.card>.fr-fit{grid-row:5}
.fr-grid>.card>.fr-note{grid-row:6;align-self:start}
.fr-note-need{grid-template-columns:max-content minmax(0,1fr);gap:8px;align-items:start}
.fr-note-need>.fr-note-k{min-height:28px;white-space:nowrap;font-size:12px;letter-spacing:0;text-transform:none}
.fr-note-need>.fr-need{margin:0;gap:6px}
/* Cooking controls and matching message bubble. */
.handi-actions .handi-crack,.handi-actions .handi-open-fridge{min-height:48px;padding:0 16px;font-size:14px;gap:8px;flex-shrink:0}
.handi-actions .handi-crack .icon,.handi-actions .handi-open-fridge .icon{width:20px;height:20px;stroke-width:2}
/* hammer that follows the pointer over the handi, plus one short label */
.handi-hammer{position:absolute;z-index:5;left:0;top:0;width:120px;height:120px;margin:-52px 0 0 -16px;pointer-events:none;transform:translate3d(var(--hx,200px),var(--hy,80px),0);will-change:transform;contain:layout style}
.hammer-show,.hammer-sway,.hammer-swing{display:block;width:100%;height:100%;transform-origin:52% 92%}
.hammer-show{opacity:0;transform:scale(.55) rotate(-35deg);transition:opacity .22s ease,transform .3s var(--ease);will-change:opacity,transform}
.hammer-sway{animation:hammer-ready 1.2s ease-in-out infinite;animation-play-state:paused}
.handi-hammer svg{display:block;width:100%;height:100%;overflow:visible;filter:drop-shadow(3px 3px 0 #2a1a12)}
.handi-smash{position:absolute;z-index:4;left:50%;bottom:calc(100% + 6px);padding:8px 16px;border:var(--bw) solid var(--ink);border-radius:999px;background:var(--ivory);box-shadow:var(--lift);font:800 16px/1.2 var(--display);font-variation-settings:var(--soft);color:var(--ink);white-space:nowrap;opacity:0;pointer-events:none;transform:translate(-50%,8px) rotate(-3deg) scale(.95);transition:opacity .22s ease,transform .3s var(--ease);will-change:opacity,transform}
.handi-smash::after{content:"";position:absolute;left:calc(50% - 6px);bottom:-7px;width:10px;height:10px;background:var(--ivory);border-right:var(--bw) solid var(--ink);border-bottom:var(--bw) solid var(--ink);transform:rotate(45deg)}
.handi-stage:is(.is-aiming,:focus-visible) .handi-smash{opacity:1;transform:translate(-50%,0) rotate(-3deg) scale(1)}
.handi-stage:is(.is-aiming,:focus-visible) .hammer-show{opacity:1;transform:scale(1) rotate(-35deg)}
.handi-stage:is(.is-aiming,:focus-visible) .hammer-sway{animation-play-state:running}
.handi-stage:focus-visible:not(.is-aiming) .handi-hammer{left:64%;top:34%;transform:none!important}
.handi-stage.is-cracking .handi-smash{opacity:0;transform:translate(-50%,8px) rotate(-3deg) scale(.95)}
@keyframes hammer-ready{0%,100%{transform:rotate(0)}50%{transform:rotate(8deg)}}
@media(hover:hover) and (pointer:fine){.handi-stage.is-aiming{cursor:none}}
@media(hover:none){.handi-hammer{display:none}}
@media(prefers-reduced-motion:reduce){.hammer-sway{animation:none}.hammer-show,.handi-smash{transition-duration:.01s}}
@media(max-width:374px){.handi-actions .handi-crack,.handi-actions .handi-open-fridge{padding-inline:12px;font-size:13px;gap:6px}}
/* Plain comma-separated ingredients; continuation lines retain the list column. */
.fr-note-need>.fr-note-k{min-height:0;line-height:1.5;font-size:13px;font-weight:700}
.fr-note-need>.fr-need{display:block;margin:0;line-height:1.5;font-size:13px;color:var(--ink)}
.fr-need>span{display:inline;padding:0;border:0;border-radius:0;background:none;font:inherit}
/* Remove the final card-row spacer and last pile margin before section padding. */
.fr-grid{margin-bottom:calc(0px - var(--grid-y))}
.fr-pile:last-child{margin-bottom:0}
body[data-page=fridge] main>.section{padding-bottom:var(--sec)}
.faq[data-st=closed]{box-shadow:none}
.faq[data-st=closed] .faq-ic{transform:rotate(0);background:var(--paper-2)}
.faq[data-st=open] .faq-ic{transform:rotate(180deg);background:var(--sun)}
@media(max-width:1280px){.fr-tool{grid-template-columns:340px minmax(0,1fr);gap:36px}.fr-grid{grid-template-columns:repeat(2,minmax(0,1fr))}}
@media(max-width:1120px){.fr-how{grid-template-columns:repeat(2,minmax(0,1fr))}.swaps{grid-template-columns:repeat(2,minmax(0,1fr))}}
@media(max-width:900px){
 .fr-tool{grid-template-columns:minmax(0,1fr);gap:40px}
 .fr-panel{position:static;max-height:none;overflow:visible;padding-bottom:6px}
 .fr-panel-foot{position:static;margin:16px 0 0;padding:12px 0;background:none}
 .fr-grid{grid-template-columns:repeat(2,minmax(0,1fr))}
 .fr-jump{position:sticky;bottom:16px;z-index:5;display:flex;width:100%;margin-top:-16px;box-shadow:var(--lift);transition:opacity .25s,transform .3s var(--ease)}
 .fr-jump.is-off{opacity:0;transform:translateY(16px);pointer-events:none}
}
@media(max-width:640px){
 .fr-panel{padding:22px 18px 18px}
 .fr-step h2{font-size:21px}
 .fr-pile-head{flex-wrap:wrap}
 .fr-pile-ic{width:44px;height:44px}.fr-pile-ic .icon{width:22px;height:22px}
 .fr-how,.swaps{grid-template-columns:minmax(0,1fr)}
 .fr-bar{align-items:flex-start}
 .fr-tools{flex-wrap:nowrap;width:100%;justify-content:space-between}
 .fr-share{width:44px;min-width:44px;padding:0;justify-content:center}
 .fr-share span{display:none}
}
@media(max-width:520px){.fr-grid{grid-template-columns:minmax(0,1fr)}}
'''


def _unround(v):
    # round(EXPR,1px) -> EXPR, handling nested parentheses
    out, i = '', 0
    while True:
        j = v.find('round(', i)
        if j < 0:
            return out + v[i:]
        out += v[i:j]
        k, depth = j + 6, 1
        while depth:
            depth += {'(': 1, ')': -1}.get(v[k], 0)
            k += 1
        inner = v[j + 6:k - 1]
        cut, d = len(inner), 0
        for n, ch in enumerate(inner):            # drop the trailing ",1px" step argument
            d += {'(': 1, ')': -1}.get(ch, 0)
            if ch == ',' and d == 0:
                cut = n
        out += _unround(inner[:cut])
        i = k


def with_fallbacks(css):
    """Phones on older engines (Chrome < 125, Samsung Internet) drop any declaration using round().
    Give each one a plain clamp() twin first; modern engines then override it with the rounded value."""
    def decl(m):
        prop, val = m.group(1), m.group(2)
        if 'round(' not in val or prop.startswith('--'):
            return m.group(0)
        return f'{prop}:{_unround(val)};{prop}:{val}'
    css = re.sub(r'(?<=[{;\s])([a-z-]+):([^;{}]*round\([^;{}]*)', decl, css)
    # custom properties: plain value by default, rounded only where supported
    rounded = re.findall(r'(--[\w-]+):([^;{}]*round\([^;{}]*)', css)
    for prop, val in rounded:
        css = css.replace(f'{prop}:{val}', f'{prop}:{_unround(val)}', 1)
    if rounded:
        css += '@supports (width:round(1.5px,1px)){:root{' + ';'.join(f'{p}:{v}' for p, v in rounded) + '}}\n'
    # overflow-x:clip needs Chrome 90 / Safari 16: hidden first as a fallback
    css = css.replace('overflow-x:clip', 'overflow-x:hidden;overflow-x:clip')
    return css


(P / 'site.css').write_text(with_fallbacks(CSS.replace('__FLOWER__', flower()).strip() + '\n'), encoding='utf-8')
print('site.css', (P / 'site.css').stat().st_size)
