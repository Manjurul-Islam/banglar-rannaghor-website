from pathlib import Path
import json
# coding: utf-8
"""Shared page shell: <head>, icon sprite, header, footer and global dialogs (bilingual)."""
from html import escape as E
from i18n import L, A

V = '34'
YOUTUBE = 'https://www.youtube.com/channel/UCcf99XTO-KPPAGs03HcNXdA'
INSTAGRAM = 'https://www.instagram.com/banglarrannaghor/'

# One family: 24px grid, 1.75 stroke, round caps and joins. Kitchen objects drawn, not generic shapes.
# Icons: Hugeicons Free (stroke rounded), MIT License, (c) 2025 Hugeicons, https://hugeicons.com
# Generated into tools/data/hugeicons.json by tools/hugeicons_build.py; see that file for the context mapping.
_I = json.loads((Path(__file__).parent / 'data' / 'hugeicons.json').read_text(encoding='utf-8'))['icons']
def _vb(k):
    return '0 0 24 24'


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

NAV = [('/recipes/', 'Recipes', 'রেসিপি', 'cookbook', ('recipes', 'recipe')),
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
<div id="top" tabindex="-1" aria-hidden="true"></div>
<header class="site-header">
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
    cols = (col('Cook', 'রান্না', [('/recipes/', 'All recipes', 'সব রেসিপি', ''), ('/fridge/', 'Cook with what you have', 'যা আছে তা দিয়ে রান্না', ''), ('/bangladeshi-kitchen/', 'Bangladeshi kitchen', 'বাংলার রান্না', ''),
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
