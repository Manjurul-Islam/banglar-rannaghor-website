# coding: utf-8
"""Shared page shell: <head>, icon sprite, header, footer and global dialogs (bilingual)."""
from html import escape as E
from i18n import L, A

V = '27'
YOUTUBE = 'https://www.youtube.com/channel/UCcf99XTO-KPPAGs03HcNXdA'
INSTAGRAM = 'https://www.instagram.com/banglarrannaghor/'

# One family: 24px grid, 1.75 stroke, round caps and joins. Kitchen objects drawn, not generic shapes.
_I = {
    'arrow': '<path d="M5 12h14M13 6l6 6-6 6"/>',
    'back': '<path d="M19 12H5M11 6l-6 6 6 6"/>',
    'down': '<path d="M12 5v14M6 13l6 6 6-6"/>',
    'up': '<path d="M12 19V5M6 11l6-6 6 6"/>',
    'chev': '<path d="M6 9.5l6 6 6-6"/>',
    'search': '<circle cx="11" cy="11" r="6.5"/><path d="M16 16l4.5 4.5"/>',
    'save': '<path d="M7 3.5h10a1 1 0 0 1 1 1V20.5l-6-4-6 4V4.5a1 1 0 0 1 1-1z"/>',
    'menu': '<path d="M4 7h16M4 12h16M4 17h10"/>',
    'close': '<path d="M6 6l12 12M18 6L6 18"/>',
    'user': '<circle cx="12" cy="8" r="4"/><path d="M4.5 20.5a7.5 7.5 0 0 1 15 0"/>',
    'clock': '<circle cx="12" cy="12" r="8.5"/><path d="M12 7.5V12l3 2"/>',
    'serves': '<path d="M3.5 11.5h17c0 4.7-3.8 8-8.5 8s-8.5-3.3-8.5-8z"/><path d="M9 4.5c-.8 1 .8 2 0 3M12.5 3.5c-.8 1 .8 2 0 3M16 4.5c-.8 1 .8 2 0 3"/>',
    'basket': '<path d="M3.5 10h17l-1.6 8.4a2 2 0 0 1-2 1.6H7.1a2 2 0 0 1-2-1.6z"/><path d="M8 10l3-6M16 10l-3-6M9 14v2.5M12 14v2.5M15 14v2.5"/>',
    'steps': '<path d="M4 20h4v-4h4v-4h4V8h4"/><path d="M15 3.5h5v5"/>',
    'print': '<path d="M7 9V3.5h10V9M7 17H5a1.5 1.5 0 0 1-1.5-1.5v-5A1.5 1.5 0 0 1 5 9h14a1.5 1.5 0 0 1 1.5 1.5v5A1.5 1.5 0 0 1 19 17h-2M7 14h10v6.5H7z"/>',
    'flame': '<path d="M12 21c3.9 0 6.5-2.6 6.5-6.2 0-3.8-3-6-4-9.8-2.4 1.6-3.6 3.6-3.8 5.8-1-.8-1.6-2-1.7-3.3C7 9.4 5.5 11.8 5.5 14.8 5.5 18.4 8.1 21 12 21z"/><path d="M12 21c-1.6 0-2.7-1.2-2.7-2.8 0-1.7 1.4-2.6 2.7-4.2 1.3 1.6 2.7 2.5 2.7 4.2 0 1.6-1.1 2.8-2.7 2.8z"/>',
    'check': '<path d="M5 12.5l4.5 4.5L19 7"/>',
    'mail': '<rect x="3.5" y="5.5" width="17" height="13" rx="2.5"/><path d="M4 7.5l8 5.5 8-5.5"/>',
    'globe': '<circle cx="12" cy="12" r="8.5"/><path d="M3.5 12h17M12 3.5c2.4 2.4 3.4 5.4 3.4 8.5s-1 6.1-3.4 8.5c-2.4-2.4-3.4-5.4-3.4-8.5s1-6.1 3.4-8.5z"/>',
    'logout': '<path d="M14 4h3.5a2 2 0 0 1 2 2v12a2 2 0 0 1-2 2H14M10 16l-4-4 4-4M6 12h10"/>',
    'key': '<circle cx="8" cy="15.5" r="3.5"/><path d="M10.5 13L19 4.5M16 7.5l2.5 2.5M13.5 10l2 2"/>',
    'star': '<path d="M12 3.8l2.5 5.1 5.6.8-4 4 1 5.6-5.1-2.7-5 2.7 1-5.6-4-4 5.6-.8z"/>',
    'book': '<path d="M4 5.5c2.7-1 5.3-1 8 .8 2.7-1.8 5.3-1.8 8-.8V19c-2.7-1-5.3-1-8 .8-2.7-1.8-5.3-1.8-8-.8z"/><path d="M12 6.3v13.5"/>',
    'spoon': '<ellipse cx="15.5" cy="7.5" rx="3.6" ry="4.6" transform="rotate(40 15.5 7.5)"/><path d="M12.6 11.2L4.5 19.5"/>',
    'leaf': '<path d="M5 19.5C5 11 10 5 19.5 4.5 19.5 14 14 19 5.5 19.5"/><path d="M5 19.5c3-4.2 6-7 10-9.5"/>',
    'chili': '<path d="M17.5 7.5c.2-1.6 1.2-2.7 2.6-3"/><path d="M17.6 7.4c-1.5-.9-3.4-.3-4 1.4-1 3-3.5 6.4-9.1 8.9 5.2 2.6 11.6.8 13.6-4.5.9-2.2.6-4.4-.5-5.8z"/>',
    'heart': '<path d="M12 20s-7.5-4.6-7.5-10.2A4.3 4.3 0 0 1 12 7a4.3 4.3 0 0 1 7.5 2.8C19.5 15.4 12 20 12 20z"/>',
    'play': '<path d="M8 5.5v13l10-6.5z"/>',
    'youtube': '<rect x="2.5" y="5.5" width="19" height="13" rx="4"/><path d="M10 9.2l5 2.8-5 2.8z" fill="currentColor"/>',
    'instagram': '<rect x="3.5" y="3.5" width="17" height="17" rx="5"/><circle cx="12" cy="12" r="4"/><circle cx="17" cy="7" r=".7" fill="currentColor"/>',
    # categories (same grid, drawn as dishes)
    'bowl': '<path d="M3.5 12h17c-.4 4.4-4 7.5-8.5 7.5S3.9 16.4 3.5 12z"/><path d="M9 21h6"/>',
    'rice': '<path d="M3.5 12.5h17c-.4 4.4-4 7.5-8.5 7.5s-8.1-3.1-8.5-7.5z"/><path d="M6 12.5C6.6 9.2 9.1 7 12 7s5.4 2.2 6 5.5M9.5 9.8l.6.4M12.6 8.8l.5.6M14.8 10.6l.4.6"/>',
    'fish': '<path d="M2.5 12c3.2-4 6.4-5.5 9.8-5.5 3 0 5.4 1.6 7.2 3.6L21.5 8v8l-2-2.1c-1.8 2-4.2 3.6-7.2 3.6-3.4 0-6.6-1.5-9.8-5.5z"/><path d="M10.5 8.8c.9 2 .9 4.4 0 6.4"/><circle cx="7" cy="11.2" r=".8" fill="currentColor"/>',
    'chicken': '<path d="M14.3 3.5c3.4 0 6.2 2.7 6.2 6 0 4.4-5.3 7-9.2 5.2C9.6 14 8.7 12.4 8.8 10.6c.2-4 2.3-7.1 5.5-7.1z"/><path d="M9.8 14.3l-3.4 3.4"/><path d="M6.4 17.7a1.7 1.7 0 1 0-1.3 3 1.7 1.7 0 1 0 3-1.3"/>',
    'pot': '<path d="M4 11h16v2.5c0 4-3.6 6.5-8 6.5s-8-2.5-8-6.5z"/><path d="M2.5 11h19M8 11c0-2.2 1.8-4 4-4s4 1.8 4 4M12 7V5.5"/>',
    'dal': '<path d="M3.5 12.5h17c-.4 4.4-4 7.5-8.5 7.5s-8.1-3.1-8.5-7.5z"/><path d="M6.5 12.5c1-1.3 2.2-1.3 3 0s2 1.3 3 0 2-1.3 3 0"/><path d="M15.5 9.5l5-6"/>',
    'egg': '<path d="M12 3.5c3.6 0 6.5 5.6 6.5 10a6.5 6.5 0 0 1-13 0c0-4.4 2.9-10 6.5-10z"/><circle cx="12" cy="14.5" r="2.8"/>',
    'snack': '<path d="M4 18.5L12 5l8 13.5z"/><path d="M8.6 14.5h6.8M10.6 11h2.8"/>',
    'bread': '<path d="M5 19.5h14v-7.8a3 3 0 0 0 1.5-2.5C20.5 6.6 16.7 4.5 12 4.5S3.5 6.6 3.5 9.2c0 1 .5 1.9 1.5 2.5z"/><path d="M9 11v3.5M15 11v3.5"/>',
    'sweet': '<path d="M3.5 13.5h17c-.4 4-4 7-8.5 7s-8.1-3-8.5-7z"/><circle cx="8.5" cy="10.8" r="2.4"/><circle cx="15.5" cy="10.8" r="2.4"/><circle cx="12" cy="8" r="2.4"/>',
}
# Optical centring: shift each icon's viewBox so its drawing (stroke included) sits dead centre in the box.
# Offsets are the measured bbox-centre minus 12, in icon units; the play triangle is left as drawn on purpose.
ICON_CENTRE = {"book": [0, 0.31], "bowl": [0, 4.5], "chev": [0, 0.5], "chicken": [0, 0.84], "chili": [0.3, -0.31], "dal": [0, -0.25], "egg": [0, -0.25], "flame": [0, 1], "heart": [0, 0.79], "key": [-0.25, -0.25], "leaf": [0.25, 0], "logout": [0.75, 0], "pot": [0, 0.75], "rice": [0, 1.5], "search": [0.5, 0.5], "serves": [0, -0.5], "snack": [0, -0.25], "spoon": [0.86, -1.42], "star": [0, -0.45], "steps": [0, -0.25], "sweet": [0, 1.05], "user": [0, 0.25]}


def _vb(k):
    dx, dy = ICON_CENTRE.get(k, (0, 0))
    return f'{dx:g} {dy:g} 24 24'


ICONS = ('<svg class="sprite" xmlns="http://www.w3.org/2000/svg" aria-hidden="true" width="0" height="0"><defs>'
         + ''.join(f'<symbol id="i-{k}" viewBox="{_vb(k)}">{v}</symbol>' for k, v in _I.items())
         + '<symbol id="i-brand" viewBox="0 0 100 100"><rect width="100" height="100" rx="22" fill="currentColor"/><g style="fill:var(--brand-fg,#fff3df)"><path fill-rule="evenodd" transform="translate(21.00 28.27) scale(0.11508) translate(-157 -136)" d="M352.5 529.5C392.4 521.9 423.8 497.4 442.5 459.5C449.5 445.1 453.9 432.2 456.7 417.9C458.2 410.3 458.5 403.5 458.5 382.0C458.4 358.3 458.2 354.4 456.1 345.0C446.7 301.4 422.9 267.3 388.8 248.6C356.8 231.0 311.1 228.6 281.5 243.1C271.2 248.1 258.4 257.8 249.2 267.4L242.0 275.0L242.0 206.7C242.0 154.9 241.7 138.1 240.8 137.2C239.1 135.5 159.9 135.5 158.2 137.2C156.5 138.9 156.5 524.1 158.2 525.8C159.9 527.5 239.1 527.5 240.8 525.8C241.6 525.0 242.0 519.8 242.0 508.9L242.0 493.2L247.8 498.7C268.0 517.9 288.0 527.9 312.0 530.9C321.9 532.2 342.5 531.5 352.5 529.5ZM569.8 525.7C570.5 524.9 571.0 503.6 571.3 461.5C571.7 392.6 571.8 390.9 577.9 372.6C588.1 342.1 613.0 324.0 647.0 322.3C653.3 322.0 659.3 321.3 660.3 320.8C661.9 320.0 662.0 317.1 661.8 276.7L661.5 233.5L649.5 233.7C635.1 234.0 625.0 236.3 613.5 241.9C600.1 248.6 586.4 262.2 576.8 278.4L571.5 287.3L571.0 263.4L570.5 239.5L529.0 239.5L487.5 239.5L487.2 381.0C487.1 458.8 487.2 523.5 487.5 524.8L488.0 527.0L528.4 527.0C559.8 527.0 569.0 526.7 569.8 525.7ZM291.7 457.5C268.9 451.8 249.9 430.9 243.3 404.4C242.1 399.4 241.6 393.4 241.6 382.5C241.6 364.5 242.9 358.1 250.2 343.2C254.3 334.5 256.4 331.5 262.8 325.1C276.7 311.0 291.5 305.3 311.0 306.3C340.8 307.8 363.4 327.5 372.1 359.5C375.0 370.1 375.3 393.8 372.7 404.4C366.7 428.7 349.7 448.6 328.8 456.0C320.6 458.9 300.5 459.7 291.7 457.5Z"/></g></symbol>'
         + '</defs></svg>')

LOADER = ('<div id="site-loader" aria-hidden="true"><div class="gamcha"></div><div class="loader-art">'
          '<svg class="loader-pot" viewBox="0 0 220 220"><g class="ld-steam" fill="none" stroke="#2a1a12" stroke-width="5" stroke-linecap="round">'
          '<path d="M84 52c-12-10 8-18-2-32"/><path d="M110 46c-12-12 10-20 0-36"/><path d="M136 52c-12-10 8-18-2-32"/></g>'
          '<path d="M58 82c-28 18-36 54-20 82 14 26 44 38 72 38s58-12 72-38c16-28 8-64-20-82z" fill="#c9361f" stroke="#2a1a12" stroke-width="5" stroke-linejoin="round"/>'
          '<path d="M44 128c40 14 92 14 132 0" fill="none" stroke="#f3b33d" stroke-width="9" stroke-linecap="round"/>'
          '<path d="M48 146c38 12 86 12 124 0" fill="none" stroke="#2a1a12" stroke-width="3" stroke-dasharray="2 9" stroke-linecap="round"/>'
          '<path d="M50 80h120" stroke="#2a1a12" stroke-width="10" stroke-linecap="round"/>'
          '<g class="ld-lid"><ellipse cx="110" cy="76" rx="58" ry="9" fill="#2a1a12"/><path d="M80 70c6-16 54-16 60 0" fill="#f3b33d" stroke="#2a1a12" stroke-width="5"/><circle cx="110" cy="56" r="7" fill="#2a1a12"/></g></svg>'
          '<span class="loader-name">' + L('Banglar Rannaghor', 'বাংলার রান্নাঘর') + '</span>'
          '<span class="loader-line">' + L('Bhaat is on the stove…', 'ভাত চুলায় চড়েছে…') + '</span>'
          '<span class="loader-bar"><i></i></span></div><div class="gamcha"></div></div>')

NAV = [('/recipes/', 'Recipes', 'রেসিপি', 'rice', ('recipes', 'recipe')),
       ('/bangladeshi-kitchen/', 'Bangladeshi kitchen', 'বাংলার রান্না', 'pot', ('heritage',)),
       ('/kitchen-guides/', 'Kitchen guides', 'রান্নার গাইড', 'book', ('guides', 'guide')),
       ('/membership/', 'Membership', 'মেম্বারশিপ', 'star', ('membership',))]


def icon(n, cls='icon'):
    return f'<svg class="{cls}" aria-hidden="true"><use href="#i-{n}"/></svg>'


def gamcha(cls=''):
    return f'<div class="gamcha {cls}" aria-hidden="true"></div>'


BRAND = lambda cls='': (f'<a class="brand {cls}" href="/" {A("aria-label", "Banglar Rannaghor home", "বাংলার রান্নাঘর হোম")}>{icon("brand", "brand-mark")}'
                        '<span class="brand-text">' + L('<span>Banglar</span><span>Rannaghor</span>', '<span>বাংলার</span><span>রান্নাঘর</span>', cls='brand-stack') + '</span></a>')

LANG = ('<div class="lang-switch" role="group" aria-label="Language / ভাষা"><span class="lang-thumb" aria-hidden="true"></span>'
        '<button type="button" data-lang-set="en" aria-pressed="true" lang="en">EN</button><button type="button" data-lang-set="bn" aria-pressed="false" lang="bn">বাং</button></div>')


def head(title, description, page, title_bn=''):
    full = title if title.endswith('Banglar Rannaghor') else f'{title} | Banglar Rannaghor'
    full_bn = f'{title_bn} | বাংলার রান্নাঘর' if title_bn else 'বাংলার রান্নাঘর'
    return f'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<script>try{{var l=localStorage.getItem('br:lang');if(l==='bn'){{document.documentElement.dataset.lang='bn';document.documentElement.lang='bn'}}}}catch(e){{}}document.documentElement.classList.add('js')</script>
<title>{E(full)}</title>
<meta name="br-title-bn" content="{E(full_bn)}">
<meta name="description" content="{E(description)}">
<meta name="theme-color" content="#fff3df">
<link rel="icon" href="/favicon.ico?v={V}" sizes="48x48"><link rel="icon" href="/assets/mark.svg?v={V}" type="image/svg+xml"><link rel="icon" href="/assets/favicon-32.png?v={V}" type="image/png" sizes="32x32"><link rel="apple-touch-icon" href="/assets/apple-touch-icon.png?v={V}"><link rel="manifest" href="/site.webmanifest">
<link rel="preload" href="/assets/fraunces-normal.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="/site.css?v={V}">
<script src="/loader.js?v={V}"></script>
<script defer src="/local-api.js?v={V}"></script><script defer src="/recipes.js?v={V}"></script><script defer src="/site.js?v={V}"></script><script defer src="/account-ui.js?v={V}"></script>
</head>
<body data-page="{page}">'''


def header(page):
    cur = ' aria-current="page"'
    links = ''.join(f'<a href="{h}"{cur if page in pages else ""}>{icon(ic)}{L(en, bn)}</a>' for h, en, bn, ic, pages in NAV)
    sheet = ''.join(f'<a href="{h}"{cur if page in pages else ""}><span class="sheet-ic">{icon(ic)}</span>{L(en, bn)}{icon("arrow")}</a>' for h, en, bn, ic, pages in NAV)
    return f'''{ICONS}{LOADER}
<a class="skip" href="#main">{L('Skip to content', 'মূল অংশে যান')}</a>
<header class="site-header" id="top">
 {gamcha('gamcha-thin')}
 <div class="wrap header-bar">
  {BRAND()}
  <nav class="main-nav" {A('aria-label', 'Main', 'প্রধান মেনু')}><span class="nav-hover" aria-hidden="true"></span><span class="nav-thumb" aria-hidden="true"></span>{links}</nav>
  <div class="header-tools">
   {LANG}
   <button class="tool-btn" type="button" data-search-open {A('aria-label', 'Search recipes', 'রেসিপি খুঁজুন')}>{icon('search')}</button>
   <button class="tool-btn saved-trigger" type="button" data-saved {A('aria-label', 'Saved recipes', 'সেভ করা রেসিপি')}>{icon('save')}<small id="saved-count" class="count" hidden></small></button>
   <span class="tool-divider" aria-hidden="true"></span>
   <div class="auth-out"><a class="nav-login" href="/login/" data-auth-link>{L('Log in', 'লগ ইন')}</a><a class="btn btn-primary btn-sm" href="/signup/" data-signup-link>{L('Sign up', 'সাইন আপ')}</a></div>
   <a class="auth-in account-chip" href="/account/"{cur if page == 'account' else ''} hidden><span class="avatar" data-user-initial>·</span>{L('My kitchen', 'আমার রান্নাঘর')}</a>
   <button class="tool-btn menu-trigger" type="button" data-menu {A('aria-label', 'Open menu', 'মেনু খুলুন')} aria-haspopup="dialog">{icon('menu')}</button>
  </div>
 </div>
</header>
<dialog class="sheet" id="menu-dialog" aria-labelledby="menu-title">
 <div class="sheet-head"><span id="menu-title" class="eyebrow">{L('Menu', 'মেনু')}</span><button type="button" class="tool-btn" data-close {A('aria-label', 'Close menu', 'মেনু বন্ধ করুন')}>{icon('close')}</button></div>
 <nav class="sheet-nav" {A('aria-label', 'Mobile', 'মোবাইল মেনু')}>{sheet}</nav>
 <div class="sheet-lang"><span>{icon('globe')}{L('Language', 'ভাষা')}</span>{LANG}</div>
 <div class="sheet-auth auth-out"><a class="btn btn-outline" href="/login/" data-auth-link>{L('Log in', 'লগ ইন')}</a><a class="btn btn-primary" href="/signup/" data-signup-link>{L('Sign up free', 'ফ্রি সাইন আপ')}</a></div>
 <div class="sheet-auth auth-in" hidden><a class="btn btn-outline" href="/account/">{icon('user')}{L('My kitchen', 'আমার রান্নাঘর')}</a><a class="btn btn-outline" href="/saved/">{icon('save')}{L('Saved', 'সেভ করা')}</a></div>
 <div class="sheet-foot"><a href="{YOUTUBE}" rel="noopener">{icon('youtube')} YouTube</a><a href="{INSTAGRAM}" rel="noopener">{icon('instagram')} Instagram</a></div>
</dialog>
<dialog class="search-dialog" id="search-dialog" aria-labelledby="search-title">
 <form action="/recipes/" method="get" role="search" class="search-field search-xl"><h2 id="search-title" class="sr-only">{L('Search recipes', 'রেসিপি খুঁজুন')}</h2><label class="sr-only" for="global-q">{L('Dish or ingredient', 'খাবার বা উপকরণ')}</label>{icon('search')}<input id="global-q" name="q" type="search" {A('placeholder', 'Dish or ingredient', 'খাবার বা উপকরণের নাম')} autocomplete="off"><button class="btn btn-primary" type="submit">{L('Search', 'খুঁজুন')}</button></form>
 <p class="search-hints"><span>{L('Popular', 'জনপ্রিয়')}</span><a href="/recipes/?q=biryani">{L('biryani', 'বিরিয়ানি')}</a><a href="/recipes/?q=bhorta">{L('bhorta', 'ভর্তা')}</a><a href="/recipes/?q=chicken+curry">{L('chicken curry', 'মুরগির তরকারি')}</a><a href="/recipes/?q=pitha">{L('pitha', 'পিঠা')}</a><a href="/recipes/?category=Fish">{L('fish', 'মাছ')}</a></p>
 <button type="button" class="tool-btn search-close" data-close {A('aria-label', 'Close search', 'সার্চ বন্ধ করুন')}>{icon('close')}</button>
</dialog>
<main id="main">'''


def footer():
    def col(en, bn, items):
        return (f'<div class="foot-col"><h2>{L(en, bn)}</h2><ul>'
                + ''.join(f'<li><a href="{h}"{a}>{L(te, tb)}</a></li>' for h, te, tb, a in items) + '</ul></div>')
    cols = (col('Cook', 'রান্না', [('/recipes/', 'All recipes', 'সব রেসিপি', ''), ('/bangladeshi-kitchen/', 'Bangladeshi kitchen', 'বাংলার রান্না', ''),
                                   ('/recipes/?category=Rice', 'Rice &amp; biryani', 'ভাত ও বিরিয়ানি', ''), ('/recipes/?category=Sweets', 'Sweets &amp; pitha', 'মিষ্টি ও পিঠা', '')])
            + col('Learn', 'শিখুন', [('/kitchen-guides/spices/', 'Spice glossary', 'মসলার তালিকা', ''), ('/kitchen-guides/techniques/', 'Kitchen hacks', 'রান্নার কৌশল', ''),
                                     ('/kitchen-guides/meal-plan/', 'Weekly meal plan', 'সাপ্তাহিক মেনু', ''), ('/about/', 'About us', 'আমাদের কথা', '')])
            + col('Your kitchen', 'আপনার রান্নাঘর', [('/membership/', 'Membership', 'মেম্বারশিপ', ''), ('/saved/', 'Saved recipes', 'সেভ করা রেসিপি', ''),
                                                    ('/account/', 'My account', 'আমার অ্যাকাউন্ট', ''), ('/signup/', 'Sign up', 'সাইন আপ', ' data-signup-link')])
            + col('Help', 'সাহায্য', [('/contact/', 'Contact', 'যোগাযোগ', ''), ('/privacy/', 'Privacy', 'গোপনীয়তা', ''), ('/terms/', 'Terms', 'শর্তাবলি', '')]))
    return f'''</main>
<footer class="site-footer">
 <div class="foot-edge" aria-hidden="true">{gamcha()}</div>
 <div class="wrap">
  <div class="foot-cta">
   <h2>{L('Kitchen’s <em>open.</em>', 'রান্নাঘর <em>খোলা।</em>')}</h2>
   <form action="/recipes/" method="get" role="search" class="search-field"><label class="sr-only" for="foot-q">{L('Search recipes', 'রেসিপি খুঁজুন')}</label>{icon('search')}<input id="foot-q" name="q" type="search" {A('placeholder', 'What are we cooking?', 'আজ কী রান্না হবে?')} autocomplete="off"><button class="btn btn-sun" type="submit">{L('Search', 'খুঁজুন')}</button></form>
  </div>
  <div class="foot-grid">
   <div class="foot-brand">{BRAND('brand-light')}
    <p>{L('Bangladeshi home cooking, tested in a family kitchen before it reaches yours.', 'বাংলাদেশি ঘরোয়া রান্না, আপনার রান্নাঘরে পৌঁছানোর আগে আমাদের পরিবারের রান্নাঘরে পরীক্ষিত।')}</p>
    <div class="socials"><a href="{YOUTUBE}" rel="noopener" aria-label="YouTube">{icon('youtube')}</a><a href="{INSTAGRAM}" rel="noopener" aria-label="Instagram">{icon('instagram')}</a></div></div>
   {cols}
  </div>
 </div>
 <div class="foot-wordmark" lang="bn" aria-hidden="true">বাংলার রান্নাঘর</div>
 <div class="wrap foot-bottom"><span>{L('© 2026 Banglar Rannaghor', '© ২০২৬ বাংলার রান্নাঘর')}</span><a href="#top" class="back-top">{L('Back to top', 'উপরে যান')} {icon('up')}</a></div>
</footer>
<dialog class="sheet" id="saved-dialog" aria-labelledby="saved-title">
 <div class="sheet-head"><h2 id="saved-title">{L('Saved recipes', 'সেভ করা রেসিপি')}</h2><button type="button" class="tool-btn" data-close {A('aria-label', 'Close saved recipes', 'বন্ধ করুন')}>{icon('close')}</button></div>
 <p class="sheet-note" data-save-scope>{L('Saved on this device.', 'এই ডিভাইসে সেভ করা।')}</p><div id="saved-list"></div>
</dialog>
<p class="toast" id="toast" role="status"></p>
</body></html>'''
