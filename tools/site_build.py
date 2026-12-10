# coding: utf-8
"""Build the complete, self-contained, bilingual Banglar Rannaghor website. Run: python3 tools/site_build.py"""
import json, math, random, re, shutil
from html import escape as E
from pathlib import Path
import sitedata
from sitedata import CATEGORIES, LABEL
from shell import head, header, footer, icon, gamcha, YOUTUBE, INSTAGRAM, V
from account_pages import field, form, receipt
from i18n import L, A, num, time_bn, CAT_BN, MEAL_BN, HACKS_BN, DAYS_BN, SPICE_HEAD_BN, SPICE_BN, SERVER_BN

P = Path(__file__).resolve().parents[1]
RECIPES, GUIDES = sitedata.load()
BY_SLUG = {r['slug']: r for r in RECIPES}
CAT_ICON = {k: i for k, _, i in CATEGORIES}
COUNT = len(RECIPES)
from titlecase import apply_titles, titlecase
PAGES = []
YT = json.loads((P / 'tools' / 'data' / 'youtube.json').read_text(encoding='utf-8'))
from sitedata import sentence as _sentence
for _v in YT['videos']:
    _v['title'] = titlecase(_sentence(_v['title']))


def views(n):
    en = f'{n / 1000:.1f}'.rstrip('0').rstrip('.') + 'K views' if n >= 1000 else f'{n} views'
    bn = (num(f'{n / 1000:.1f}'.rstrip('0').rstrip('.')) + ' হাজার বার দেখা') if n >= 1000 else num(n) + ' বার দেখা'
    return en, bn


def youtube_section():
    ch, vids = YT['channel'], YT['videos']
    first, rest = vids[0], vids[1:5]
    thumb = lambda v, on: (f'<li><button type="button" class="yt-thumb" data-yt-pick="{v["id"]}" data-title="{E(v["title"])}" data-views-en="{views(v["views"])[0]}" data-views-bn="{views(v["views"])[1]}" aria-pressed="{"true" if on else "false"}">'
                           f'<span class="yt-thumb-img"><img src="/assets/yt/{v["id"]}.jpg" alt="" width="960" height="540" loading="lazy">{icon("play")}</span>'
                           f'<span class="yt-thumb-title">{E(v["title"])}</span><span class="yt-views">{L(*views(v["views"]))}</span></button></li>')
    sub = ch['url'] + '?sub_confirmation=1'
    return f'''<section class="section yt-band" id="youtube" aria-labelledby="yt-title"><div class="wrap yt-grid">
 <div class="yt-copy">
  <p class="eyebrow eyebrow-light yt-eyebrow">{icon('youtube')}{L('On YouTube', 'ইউটিউবে')} · {ch['handle']}</p>
  <h2 id="yt-title">{L('Cook along with <em>1.99M</em> home cooks', '<em>১৯.৯ লাখ</em> রাঁধুনির সাথে রাঁধুন')}</h2>
  <p>{L('Every recipe here started as a video. Watch the pan, hear the sizzle, and see exactly how thick the masala should be.', 'এখানকার প্রতিটি রেসিপির শুরু একটি ভিডিও থেকে। প্যান দেখুন, ছ্যাঁৎ শব্দ শুনুন, আর বুঝে নিন মসলা ঠিক কতটা ঘন হবে।')}</p>
  <dl class="yt-stats"><div><dt>{L('Subscribers', 'সাবস্ক্রাইবার')}</dt><dd>{L(ch['subscribers'], '১৯.৯ লাখ')}</dd></div><div><dt>{L('Videos', 'ভিডিও')}</dt><dd>{L(ch['videos'], '১.৭ হাজার')}</dd></div></dl>
  <div class="actions"><a class="btn btn-yt" href="{sub}" rel="noopener">{icon('youtube')}{L('Subscribe', 'সাবস্ক্রাইব করুন')}</a><a class="link-arrow link-light" href="{ch['url']}" rel="noopener">{L('Visit the channel', 'চ্যানেলে যান')}{icon('arrow')}</a></div>
  <p class="yt-note">{L('Counts from YouTube on 4 December 2026.', 'সংখ্যাগুলো ইউটিউব থেকে, ৪ ডিসেম্বর ২০২৬।')}</p>
 </div>
 <div class="yt-media">
  <div class="yt-player" data-yt-player><button type="button" class="yt-poster" data-yt-play="{first['id']}" {A('aria-label', 'Play: ' + first['title'], 'চালান: ' + first['title'])}><img src="/assets/yt/{first['id']}.jpg" alt="" width="960" height="540"><span class="yt-play">{icon('play')}</span><span class="yt-caption"><span class="yt-new">{L('New', 'নতুন')}</span><strong data-yt-title>{E(first['title'])}</strong><span data-yt-views>{L(*views(first['views']))}</span></span></button></div>
  <ul class="yt-list" {A('aria-label', 'More videos', 'আরও ভিডিও')}>{thumb(first, True)}{''.join(thumb(v, False) for v in rest)}</ul>
 </div>
</div></section>'''



def url(r): return f'/post/{r["slug"]}/'
def cat(k): return L(E(LABEL.get(k, k)), CAT_BN.get(k, k))
def tl(r): return L(E(r['title']), E(r['bt']))
def tm(s): return L(E(s), time_bn(s)) if s else ''


def write(path, page, title, title_bn, description, body, attrs=''):
    html = head(title, description, page, title_bn)
    if page == 'recipe':
        from urllib.parse import urljoin
        r = BY_SLUG[path.split('/')[1]]
        public_url = 'https://banglar-rannaghor.vercel.app/' + path.removesuffix('index.html')
        tags = f'<link rel="canonical" href="{E(public_url)}"><meta property="og:type" content="article"><meta property="og:site_name" content="Banglar Rannaghor"><meta property="og:url" content="{E(public_url)}"><meta property="og:title" content="{E(title)}"><meta property="og:description" content="{E(description)}">'
        if r['img']:
            image_url = urljoin('https://banglar-rannaghor.vercel.app', r['img'])
            tags += f'<meta property="og:image" content="{E(image_url)}"><meta property="og:image:alt" content="{E(title)}"><meta name="twitter:card" content="summary_large_image">'
        html = html.replace('</head>', tags + '\n</head>')
    if attrs: html = html.replace(f'<body data-page="{page}">', f'<body data-page="{page}" {attrs}>')
    out = P / path; out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(apply_titles(html + header(page) + body + footer()), encoding='utf-8'); PAGES.append(path)


def sticker(ic, en, bn, cls=''):
    return f'<span class="sticker {cls}" aria-hidden="true"><span>{icon(ic)}{L(en, bn)}</span></span>'


def crumb(*items):
    parts = [f'<a href="/">{L("Home", "হোম")}</a>'] + [f'<a href="{h}">{L(en, bn)}</a>' if h else f'<span aria-current="page">{L(en, bn)}</span>' for h, en, bn in items]
    return f'<nav class="crumb" {A("aria-label", "Breadcrumb", "অবস্থান")}>' + '<span class="crumb-sep" aria-hidden="true">/</span>'.join(parts) + '</nav>'


def page_hero(h_en, h_bn, lede_en='', lede_bn='', crumbs=(), eyebrow=None, badge=None, extra=''):
    """Every sub-page opens with the same leaf-green hero: crumb, eyebrow, title, lede, and a labelled badge."""
    b = f'<div class="hero-badge" aria-hidden="true">{icon(badge[0])}<span>{L(badge[1], badge[2])}</span></div>' if badge else ''
    return (f'<section class="page-hero"><div class="wrap page-hero-in"><div class="page-hero-copy">{crumb(*crumbs)}'
            + (f'<p class="eyebrow">{L(*eyebrow)}</p>' if eyebrow else '') + f'<h1>{L(h_en, h_bn)}</h1>'
            + (f'<p class="lede">{L(lede_en, lede_bn)}</p>' if lede_en else '') + extra + f'</div>{b}</div></section>')


def card(r, lazy=True):
    img = (f'<img src="{E(r["img"])}" alt="" width="760" height="700"' + (' loading="lazy" decoding="async"' if lazy else '') + '>') if r['img'] \
        else icon(CAT_ICON.get(r['cat'], 'bowl'), 'dish')
    meta = cat(r['cat']) + f'<span class="dot" aria-hidden="true">·</span><span class="card-time">{icon("clock")}{L("Est.", "প্রায়")} {tm(r["time"])}</span>'
    preview = (f'<span class="recipe-preview-badge">{icon("lock")}<span class="preview-label-full">{L("Premium preview", "প্রিমিয়াম প্রিভিউ")}</span><span class="preview-label-short">{L("Preview", "প্রিভিউ")}</span></span>' if r['premium_preview'] else '')
    plan_link = (f'<a class="card-plan-link" href="/membership/#premium-preview-title">{L("Preview · View plans", "প্রিভিউ · প্ল্যান দেখুন")}{icon("arrow")}</a>' if r['premium_preview'] else '')
    return (f'<article class="card"><a class="card-img{"" if r["img"] else " no-photo"}" href="{url(r)}" tabindex="-1" aria-hidden="true">{img}{preview}</a>'
            f'<button type="button" class="card-save" data-save="{E(r["id"])}" {A("aria-label", "Save " + r["title"], r["bt"] + " সেভ করুন")} aria-pressed="false">{icon("save")}</button>'
            f'<p class="card-meta">{meta}</p><h3><a href="{url(r)}">{tl(r)}</a></h3><span class="card-sub">{L(E(r["bt"]), E(r["title"]))}{plan_link}</span></article>')


def find(*words, n=1, need_img=True):
    out = []
    for w in words:
        for r in RECIPES:
            if re.search(w, r['title'], re.I) and r not in out and (r['img'] or not need_img):
                out.append(r)
                if len([x for x in out if re.search(w, x['title'], re.I)]) >= n: break
    return out


# ------------------------------------------------------------------ public data
MEAL_RX = {
    'b': r'\b(paratha|porota|parota|roti|ruti|luchi|puri|poori|omelet+e?|egg|eggs|dim|deem|khichuri|khichdi|halwa|halua|suji|sujir|chilla|toast|pancakes?|sandwich|dosa|crepe|nasta|breakfast|sobji|sabji|bhaji|bhapa|pitha|shakshuka|oats|bread)\b',
    'l': r'\b(dal|daal|bhorta|vorta|curry|jhol|bhuna|shaak|shak|tehari|polao|pulao|biryani|biriyani|khichuri|fish|mach|macher|rice|sobji|labra)\b',
    's': r'\b(tea|chai|pakora|pakoda|piyaju|singara|samosa|chop|chaat|chat|fuchka|puchka|fries|momo|bhel|cutlet|patties|kabab|kebab|roll|biscuits?|cake|bora|nimki|toast|noodles?|wonton|chow mein|fritters?|balls?|wings|nachos|salad)\b',
    'd': r'\b(biryani|biriyani|polao|pulao|kacchi|kachchi|tehari|curry|korma|rezala|roast|naan|haleem|nihari|kabab|mandi|bhuna|handi|kalia|chaap|steak|tikka)\b'}


def meals(r):
    t, c, m = r['title'].lower(), r['cat'], set()
    for k, rx in MEAL_RX.items():
        if re.search(rx, t): m.add(k)
    if c in ('Eggs', 'Bread'): m.add('b')
    if c in ('Rice', 'Fish', 'Dal & Vegetables'): m.add('l')
    if c == 'Snacks': m.add('s')
    if c in ('Chicken', 'Meat'): m.add('d')
    if c == 'Sweets':
        m.add('w'); m.discard('l'); m.discard('d')
    return ''.join(sorted(m)) or 'l'


def write_data():
    pub = [dict(id=r['id'], slug=r['slug'], title=r['title'], bt=r['bt'], cat=r['cat'], img=r['img'], time=r['time'],
                featured=r['featured'], premium_preview=r['premium_preview'], time_minutes=r['time_minutes'], time_basis=r['time_basis'], terms=r['terms'], steps=len(r['d'].get('steps', [])), m=meals(r)) for r in RECIPES]
    labels = {k: [v, CAT_BN[k]] for k, v in LABEL.items()}
    (P / 'recipes.js').write_text('window.BR_RECIPES = ' + json.dumps(pub, ensure_ascii=False, separators=(',', ':')) + ';\n'
                                  'window.BR_LABELS = ' + json.dumps(labels, ensure_ascii=False) + ';\n'
                                  'window.BR_SERVER_BN = ' + json.dumps(SERVER_BN, ensure_ascii=False) + ';\n', encoding='utf-8')


# ------------------------------------------------------------------ the handi (cracks and shatters)
POT = ('<ellipse cx="110" cy="80" rx="62" ry="12" fill="#2a1a12"/>'
       '<path d="M58 82c-28 18-36 54-20 82 14 26 44 38 72 38s58-12 72-38c16-28 8-64-20-82z" fill="#c9361f" stroke="#2a1a12" stroke-width="5" stroke-linejoin="round"/>'
       '<path d="M44 128c40 14 92 14 132 0" fill="none" stroke="#f3b33d" stroke-width="9" stroke-linecap="round"/>'
       '<path d="M48 146c38 12 86 12 124 0" fill="none" stroke="#2a1a12" stroke-width="3" stroke-dasharray="2 9" stroke-linecap="round"/>'
       '<path d="M60 170c30 10 70 10 100 0" fill="none" stroke="#9c2616" stroke-width="4" stroke-linecap="round"/>'
       '<path d="M50 80h120" stroke="#2a1a12" stroke-width="10" stroke-linecap="round"/>'
       '<path d="M80 70c6-16 54-16 60 0" fill="#f3b33d" stroke="#2a1a12" stroke-width="5"/><circle cx="110" cy="56" r="7" fill="#2a1a12"/>')
BODY = 'M58 82c-28 18-36 54-20 82 14 26 44 38 72 38s58-12 72-38c16-28 8-64-20-82z'


def handi_markup():
    rnd = random.Random(7); cx, cy = 50, 58; n = 9
    angles = [i * 360 / n + rnd.uniform(-12, 12) for i in range(n)]
    pt = lambda a, r: (cx + r * math.cos(math.radians(a)), cy + r * math.sin(math.radians(a)))
    shards, cracks = '', ''
    for i in range(n):
        a1, a2 = angles[i], angles[(i + 1) % n] + (360 if i == n - 1 else 0)
        poly = [(cx, cy)] + [pt(a1 + (a2 - a1) * t, 95) for t in (0, .5, 1)]
        mid = math.radians((a1 + a2) / 2); dist = rnd.uniform(130, 190)
        dx, dy, rot = math.cos(mid) * dist, math.sin(mid) * dist + 70, rnd.choice([-1, 1]) * rnd.uniform(35, 130)
        shards += (f'<svg class="shard" viewBox="0 0 220 220" style="clip-path:polygon({",".join(f"{x:.1f}% {y:.1f}%" for x, y in poly)});'
                   f'--dx:{dx:.0f}px;--dy:{dy:.0f}px;--r:{rot:.0f}deg;--d:{rnd.randint(0, 90)}ms"><use href="#handi-pot"/></svg>')
        x, y, d = cx * 2.2, cy * 2.2, f'M{cx * 2.2:.1f} {cy * 2.2:.1f}'
        for k in range(1, 6):
            r = k * 17; jit = rnd.uniform(-7, 7)
            x = cx * 2.2 + r * math.cos(math.radians(a1 + jit)); y = cy * 2.2 + r * math.sin(math.radians(a1 + jit)); d += f'L{x:.1f} {y:.1f}'
        cracks += f'<path d="{d}" pathLength="1" style="--d:{i * 22}ms"/>'
    sparks = ''.join(f'<i style="--a:{i * 45 + 20}deg"></i>' for i in range(8))
    defs = (f'<svg width="0" height="0" class="sprite" aria-hidden="true"><defs><symbol id="handi-pot" viewBox="0 0 220 220">{POT}</symbol>'
            f'<clipPath id="pot-body"><path d="{BODY}"/></clipPath></defs></svg>')
    whole = (f'<svg class="handi-whole" viewBox="0 0 220 220"><g class="handi-steam" fill="none" stroke="#2a1a12" stroke-width="5" stroke-linecap="round">'
             f'<path d="M84 52c-12-10 8-18-2-32"/><path d="M110 46c-12-12 10-20 0-36"/><path d="M136 52c-12-10 8-18-2-32"/></g><use href="#handi-pot"/></svg>')
    crack_svg = f'<svg class="handi-cracks" viewBox="0 0 220 220"><g clip-path="url(#pot-body)">{cracks}</g></svg>'
    return defs, (f'<span class="handi-reveal"><span class="reveal-plate"><img data-reveal-img alt="" width="400" height="400"></span></span>'
                  f'<span class="handi-pot">{whole}{shards}{crack_svg}</span><span class="sparks">{sparks}</span>')


# ------------------------------------------------------------------ home
def home():
    hero = BY_SLUG['mishti-doi-recipe-the-perfect-bengali-sweet-yogurt']
    slides = [(hero, ('Sweet yogurt set in a clay pot', 'মাটির হাঁড়িতে জমানো মিষ্টি দই'), 'Mishti doi setting in a terracotta pot, lid lifted', ('Mishti doi', 'মিষ্টি দই'))] + HERO_SLIDES()
    dishes = [('Bhaat', 'ভাত'), ('Bhorta', 'ভর্তা'), ('Dal', 'ডাল'), ('Doi mach', 'দই মাছ'), ('Mishti doi', 'মিষ্টি দই'), ('Sylheti akhni', 'সিলেটি আখনি'),
              ('Pitha', 'পিঠা'), ('Khichuri', 'খিচুড়ি'), ('Haleem', 'হালিম'), ('Puran Dhakar tehari', 'পুরান ঢাকার তেহারি'), ('Shaak', 'শাক'), ('Ilish', 'ইলিশ')]
    items = ''.join(f'<li>{L(en, bn)}{icon("chili")}</li>' for en, bn in dishes)
    counts = {k: sum(1 for r in RECIPES if r['cat'] == k) for k, *_ in CATEGORIES}
    tints = ['var(--doi)', 'var(--sky)', 'var(--leaf-2)', 'var(--clay)', '#f6dc8f']

    def plate(key, en, bn, ic, tint, n, on=False):
        full = E(LABEL.get(key, 'Our picks'))
        return (f'<button type="button" class="plate" data-cat="{E(key)}" aria-pressed="{"true" if on else "false"}">'
                f'<span class="plate-art"><span class="plate-disc" style="--tint:{tint}">{icon(ic, "dish")}</span><span class="plate-check">{icon("check")}</span></span>'
                f'<span class="plate-name" title="{full}">{L(en, bn)}</span><span class="plate-count">{L(f"{n} recipes", f"{num(n)}টি রেসিপি")}</span></button>')
    short = {'Rice': ('Rice', 'ভাত'), 'Fish': ('Fish', 'মাছ'), 'Chicken': ('Chicken', 'মুরগি'), 'Meat': ('Meat', 'মাংস'), 'Dal & Vegetables': ('Dal &amp; veg', 'ডাল-সবজি'),
             'Eggs': ('Eggs', 'ডিম'), 'Snacks': ('Snacks', 'নাশতা'), 'Bread': ('Breads', 'রুটি'), 'Sweets': ('Sweets', 'মিষ্টি')}
    plates = plate('All', 'Our picks', 'বাছাই', 'serves', 'var(--sun)', COUNT, True)
    plates += ''.join(plate(k, *short[k], ic, tints[i % 5], counts[k]) for i, (k, lbl, ic) in enumerate(CATEGORIES))
    tries = ''.join(f'<a class="chip chip-dash" href="/recipes/?q={q.replace(" ", "+")}">{L(q, bn)}</a>'
                    for q, bn in (('dal', 'ডাল'), ('biryani', 'বিরিয়ানি'), ('bhorta', 'ভর্তা'), ('egg curry', 'ডিমের তরকারি'), ('pitha', 'পিঠা')))
    picks = [r for r in RECIPES if r['featured'] and r['img']][:8]
    notebook = [('/kitchen-guides/spices/', ('Pantry', 'ভাঁড়ার'), ('Spice glossary', 'মসলার তালিকা'), ('Holud, jeera, tejpata and the rest of the masala box, in Bangla and English.', 'হলুদ, জিরা, তেজপাতা থেকে পুরো মসলার বাক্স, বাংলা ও ইংরেজিতে।'), 'chili', 'nb-sun'),
                ('/kitchen-guides/techniques/', ('Tips', 'কৌশল'), ('Kitchen hacks', 'রান্নার কৌশল'), ('Fluffier rice, quicker ginger-garlic paste, smoother mustard.', 'ঝরঝরে ভাত, ঝটপট আদা-রসুন বাটা, মসৃণ সরিষা বাটা।'), 'spoon', 'nb-doi'),
                ('/kitchen-guides/meal-plan/', ('Plan', 'পরিকল্পনা'), ('Weekly meal plan', 'সাপ্তাহিক মেনু'), ('Seven days of meals, with leftovers that carry into tomorrow.', 'সাত দিনের খাবার, আজকের বেঁচে যাওয়া খাবার কালকের কাজে।'), 'rice', 'nb-paper')]
    nb = ''.join(f'<a class="index-card {c}" href="{h}"><span class="card-tab">{L(*tab)}</span><span class="index-icon">{icon(ic)}</span><strong>{L(*t)}</strong><span class="index-copy">{L(*d)}</span><span class="round-go">{icon("arrow")}</span></a>' for h, tab, t, d, ic, c in notebook)
    defs, stage = handi_markup()
    hero_imgs = hero_notes = ''
    for n, (r, meta, alt, nm) in enumerate(slides):
        on = n == 0
        hidden = '' if on else ' aria-hidden="true"'
        tab = '0' if on else '-1'
        load = 'fetchpriority="high"' if on else 'loading="lazy"'
        act = ' is-active' if on else ''
        label = A('aria-label', 'Open the ' + r['title'] + ' recipe', tl_plain(r) + ' রেসিপি খুলুন')
        hero_imgs += f'<a class="hero-slide{act}" href="{url(r)}" tabindex="{tab}"{hidden} {label}><img src="{r["img"]}" alt="{E(alt)}" width="1080" height="1080" {load}></a>'
        hero_notes += f'<span class="note-slide{act}"{hidden}><a href="{url(r)}" tabindex="{tab}"><strong>{L(*nm)}</strong></a><span class="note-meta">{L(*meta)}</span></span>'
    now_l = L('now', 'এখন')
    meal_tabs = ''.join(f'<button type="button" class="meal-tab" data-meal="{k}" aria-pressed="false">{icon(ic)}{L(en, bn)}<span class="meal-now">{now_l}</span></button>' for k, ic, en, bn in MEALS)
    body = f'''{defs}
<section class="hero wrap" aria-labelledby="home-title">
 <div class="hero-copy">
  <p class="pill-kicker">{icon('flame')}{L(f'{COUNT} family recipes', f'{num(COUNT)}টি ঘরোয়া রেসিপি')}</p>
  <h1 id="home-title">{L('Bhaat, dal <span class="amp">&amp;</span> <em>everything</em> in&nbsp;between.', 'ভাত, ডাল <span class="amp">আর</span> <em>মাঝের সবকিছু।</em>')}</h1>
  <p class="lede">{L('Bangladeshi home cooking for weeknights, iftar and Eid. Every recipe is cooked a few times in our kitchen before it reaches yours.', 'রোজকার রাত, ইফতার আর ঈদের বাংলাদেশি ঘরোয়া রান্না। প্রতিটি রেসিপি আপনার কাছে পৌঁছানোর আগে আমাদের রান্নাঘরে কয়েকবার রাঁধা হয়।')}</p>
  <form class="search-field search-lg" method="get" action="/recipes/" role="search"><label class="sr-only" for="query">{L('Search recipes', 'রেসিপি খুঁজুন')}</label>{icon('search')}<input id="query" name="q" type="search" {A('placeholder', 'Dish or ingredient', 'খাবার বা উপকরণের নাম')} autocomplete="off"><button class="btn btn-primary" type="submit">{L('Find recipes', 'খুঁজুন')}</button></form>
  <p class="chip-row hero-try"><span class="chip-label">{L('Try', 'চেষ্টা করুন')}</span>{tries}</p>
 </div>
 <figure class="hero-figure" data-hero-slider>
  <div class="arch arch-photo arch-lift hero-arch">{hero_imgs}</div>
  {sticker('checkcircle', 'Tested<br>at home', 'ঘরে<br>পরীক্ষিত', 'st-hero')}
  <figcaption class="note-card"><span class="eyebrow">{L('On the stove this week', 'এই সপ্তাহের চুলায়')}</span><span class="note-stack">{hero_notes}</span></figcaption>
 </figure>
</section>
<div class="marquee" {A('aria-label', 'Dishes we cook', 'আমাদের রান্না')}>{gamcha()}<div class="marquee-track"><ul>{items}</ul><ul aria-hidden="true">{items}</ul></div>{gamcha()}</div>
<section class="section" id="recipes" aria-labelledby="recipes-title"><div class="wrap">
 <div class="section-head"><h2 id="recipes-title" tabindex="-1">{L('Pick a <em>plate</em>', 'একটা <em>থালা</em> বাছুন')}</h2><p>{L('Choose a plate and the table below fills with that kind of dish.', 'একটা থালা বেছে নিন, নিচের টেবিলে সেই ধরনের রান্না সাজানো হবে।')}</p></div>
 <div class="plates" role="group" {A('aria-label', 'Recipe categories', 'রেসিপির ধরন')}>{plates}</div>
 <div class="list-bar"><h3 id="result-heading">{L('Our picks', 'বাছাই করা')}</h3><a id="archive-link" class="link-arrow" href="/recipes/"><span data-archive-label>{L(f'All {COUNT} recipes', f'সব {num(COUNT)}টি রেসিপি')}</span>{icon('arrow')}</a></div>
 <p class="sr-only" id="result-status" role="status"></p>
 <div id="recipe-grid" class="recipe-grid">{''.join(card(r) for r in picks)}</div>
</div></section>
{youtube_section()}
<section class="section band band-sun scallop" aria-labelledby="handi-title"><div class="wrap handi-grid">
 <div class="handi-copy"><p class="eyebrow">{L('Can’t decide?', 'ঠিক করতে পারছেন না?')}</p><h2 id="handi-title">{L('Crack the <em>handi.</em>', 'হাঁড়িটা <em>ভাঙুন।</em>')}</h2>
  <p>{L('We read the time where you are and fill the pot for that meal. One tap breaks it open. Don’t fancy it? Crack another.', 'আপনার এখানকার সময় দেখে সেই বেলার খাবার হাঁড়িতে ভরা হয়। এক টোকায় হাঁড়ি ভাঙুন। পছন্দ না হলে আরেকটা।')}</p>
  <div class="meal-tabs" role="group" {A('aria-label', 'Meal', 'কোন বেলার খাবার')}>{meal_tabs}</div>
  <p class="meal-note" data-meal-note aria-live="polite"></p>
  <div class="handi-actions"><button type="button" class="btn btn-primary handi-crack" data-spin>{icon("crack")}<span data-spin-label>{L("Crack the handi", "হাঁড়ি ভাঙুন")}</span></button><a class="btn btn-outline handi-open-fridge" href="/fridge/">{icon("fridge")}{L("Open the fridge", "ফ্রিজ খুলুন")}</a></div></div>
 <button type="button" class="handi-stage" data-spin {A('aria-label', 'Crack the handi for a random recipe', 'এলোমেলো একটি রেসিপির জন্য হাঁড়ি ভাঙুন')}>{stage}<span class="handi-hammer" aria-hidden="true"><span class="hammer-show"><span class="hammer-sway"><span class="hammer-swing"><svg viewBox="0 0 96 96"><g stroke="#2a1a12" stroke-width="4" stroke-linejoin="round" stroke-linecap="round"><rect x="41" y="36" width="14" height="54" rx="7" fill="#d99a5b"/><path d="M41 66h14v17a7 7 0 0 1-14 0z" fill="#2a1a12"/><rect x="14" y="12" width="64" height="30" rx="9" fill="#fffaf1"/><rect x="38" y="9" width="20" height="36" rx="6" fill="#f3b33d"/></g></svg></span></span></span></span><span class="handi-smash" aria-hidden="true">{L('Smash the handi!', 'হাঁড়িটা ভাঙুন!')}</span></button>
 <div class="handi-pick" data-pick aria-live="polite"><div class="handi-empty"><span class="handi-empty-icon">{icon('serves')}</span><strong>{L('Your dish lands here.', 'আপনার খাবার এখানে আসবে।')}</strong><span>{L(f'One of {COUNT} recipes, picked at random.', f'{num(COUNT)}টি রেসিপির যেকোনো একটি।')}</span></div></div>
</div></section>
<section class="section band band-leaf scallop" id="bangladeshi-kitchen" aria-labelledby="table-title"><div class="wrap split">
 <figure class="split-figure"><div class="arch arch-photo arch-light"><img src="/assets/table.webp" width="1080" height="1080" loading="lazy" alt="A home meal tray with rice, bhorta and curries"></div>{sticker('serves', 'Bhorta<br>day!', 'আজ<br>ভর্তা!', 'st-doi st-table')}</figure>
 <div class="split-copy">
  <p class="eyebrow eyebrow-light">{L('The Bangladeshi table', 'বাংলার টেবিল')}</p>
  <h2 id="table-title">{L('At the <em>Bangladeshi</em> table', '<em>বাংলার</em> খাবার টেবিলে')}</h2>
  <p>{L('Bhorta and dal on ordinary days. Sylheti akhni when the whole family turns up. Start with a dish you know, then try one from another district.', 'সাধারণ দিনে ভর্তা আর ডাল। পুরো পরিবার এলে সিলেটি আখনি। চেনা একটা খাবার দিয়ে শুরু করুন, তারপর অন্য জেলার একটা চেখে দেখুন।')}</p>
  <ul class="chip-row chips-light">{''.join(f'<li><a class="chip" href="{url(r)}">{tl(r)}</a></li>' for r in [BY_SLUG['sylheti-akhni'], BY_SLUG['palong-shaak-dal-recipe'], hero])}</ul>
  <a class="btn btn-light" href="/bangladeshi-kitchen/">{L('Explore the kitchen', 'রান্নাঘর ঘুরে দেখুন')}{icon('arrow')}</a>
 </div>
</div></section>
<section class="section" id="guides" aria-labelledby="guides-title"><div class="wrap">
 <div class="section-head"><h2 id="guides-title">{L('From the <em>kitchen notebook</em>', '<em>রান্নার খাতা</em> থেকে')}</h2><p>{L('Short, practical pages to keep open while you cook.', 'রান্নার সময় খুলে রাখার মতো ছোট, কাজের পাতা।')}</p></div>
 <div class="notebook">{nb}<a class="polaroid" href="/about/"><img src="/assets/family.webp" loading="lazy" width="680" height="774" alt="Fardeen and his mother holding a bowl of food"><span>{L('Meet the cooks', 'রাঁধুনিদের সাথে পরিচয়')}{icon('arrow')}</span></a></div>
</div></section>
<section class="section band band-begun scallop" aria-labelledby="members-title"><div class="wrap split split-even">
 <div class="split-copy"><p class="eyebrow eyebrow-light">{L('Membership', 'মেম্বারশিপ')}</p><h2 id="members-title">{L('Pull up a chair <em>in our kitchen</em>', '<em>আমাদের রান্নাঘরে</em> বসে পড়ুন')}</h2><p>{L('Every recipe here is free. Membership adds full-length cooking videos, test-kitchen notes and a vote on what we cook next.', 'এখানের সব রেসিপি ফ্রি। মেম্বারশিপে থাকছে পুরো রান্নার ভিডিও, টেস্ট-কিচেনের নোট আর পরের রান্না বাছাইয়ে আপনার ভোট।')}</p>
  <div class="actions"><a class="btn btn-light" href="/membership/">{L('Compare plans', 'প্ল্যান দেখুন')}{icon('arrow')}</a><a class="link-arrow link-light" href="/signup/" data-signup-link>{L('Or make a free account', 'অথবা ফ্রি অ্যাকাউন্ট খুলুন')}{icon('arrow')}</a></div></div>
 {tickets(link=True)}
</div></section>'''
    write('index.html', 'home', 'Bangladeshi recipes for home cooks', 'বাংলাদেশি ঘরোয়া রেসিপি', f'{COUNT} Bangladeshi home recipes, kitchen guides and a family test kitchen. Search by dish or ingredient.', body)


def tl_plain(r):
    return E(r.get('bt') or r['title'])


def HERO_SLIDES():
    want = [('sylheti-akhni', ('Sylhet’s one-pot beef and rice', 'সিলেটের এক হাঁড়ির মাংস-ভাত')),
            ('daab-chingri', ('Prawns cooked inside a green coconut', 'ডাবের ভেতরে রাঁধা চিংড়ি')),
            ('authentic-puran-dhakar-special-tehari-recipe-banglar-rannaghor', ('Old Dhaka’s mustard-oil tehari', 'সরিষার তেলে পুরান ঢাকার তেহারি')),
            ('the-best-crispy-onion-piyaju-recipe', ('Crispy lentil fritters for iftar', 'ইফতারের মুচমুচে পেঁয়াজু'))]
    names = {'sylheti-akhni': ('Sylheti akhni', 'সিলেটি আখনি'), 'daab-chingri': ('Daab chingri', 'ডাব চিংড়ি'),
             'authentic-puran-dhakar-special-tehari-recipe-banglar-rannaghor': ('Puran Dhakar tehari', 'পুরান ঢাকার তেহারি'), 'the-best-crispy-onion-piyaju-recipe': ('Piyaju', 'পেঁয়াজু')}
    return [(BY_SLUG[s], meta, BY_SLUG[s]['title'], names[s]) for s, meta in want if s in BY_SLUG and BY_SLUG[s]['img']]


MEALS = [('b', 'flame', 'Breakfast', 'সকালের নাশতা'), ('l', 'rice', 'Lunch', 'দুপুরের খাবার'), ('s', 'tea', 'Tea time', 'বিকেলের নাশতা'), ('d', 'pot', 'Dinner', 'রাতের খাবার'), ('w', 'sweet', 'Something sweet', 'মিষ্টিমুখ')]

PLANS = [('bondhu', 'Friend', 'বন্ধু', 'CA$4.99', ('month', 'মাস'), [('Full-length cooking videos, every detail', 'পুরো রান্নার ভিডিও, প্রতিটি ধাপসহ'), ('Test-kitchen notes: the versions that didn’t make the cut', 'টেস্ট-কিচেনের নোট: যে সংস্করণগুলো বাদ পড়েছে'), ('Ask BR: send in your kitchen questions', 'আস্ক বিআর: রান্নার প্রশ্ন পাঠান'), ('Cancel anytime', 'যেকোনো সময় বাতিল')], False),
         ('poribar', 'Family', 'পরিবার', 'CA$49.99', ('year', 'বছর'), [('Everything in Friend, for a full year', 'বন্ধুর সবকিছু, পুরো এক বছর'), ('Seasonal recipe collections (PDF) to keep', 'মৌসুমি রেসিপি সংকলন (পিডিএফ)'), ('A vote on what we cook next', 'পরের রান্না বাছাইয়ে ভোট'), ('Your name on our Family wall, if you like', 'চাইলে পরিবার দেয়ালে আপনার নাম'), ('About two months free compared with monthly', 'মাসিকের তুলনায় প্রায় দুই মাস ফ্রি')], True)]


def tickets(link=False):
    out = []
    for key, name, bn, price, per, perks, hot in PLANS:
        tag = 'a' if link else 'div'
        href = ' href="/membership/"' if link else ''
        out.append(f'<{tag} class="ticket{" ticket-hot" if hot else ""}"{href}>' + (sticker('heart', 'Most<br>loved', 'সবার<br>প্রিয়', 'st-ticket') if hot else '')
                   + f'<span class="ticket-name">{L(name, bn)}</span><span class="ticket-price">{price}<small>/{L(*per)}</small></span>'
                   f'<span class="ticket-perk">{L(" · ".join(p[0] for p in perks[:3]), " · ".join(p[1] for p in perks[:3]))}</span></{tag}>')
    return '<div class="tickets">' + ''.join(out) + '</div>'


# ------------------------------------------------------------------ recipes index
def recipes_index():
    chips = f'<a class="chip" href="/recipes/" data-cat-link="All">{icon("serves")}{L("All", "সব")}</a>' + ''.join(f'<a class="chip" href="/recipes/?category={E(k)}" data-cat-link="{E(k)}">{icon(ic)}{cat(k)}</a>' for k, l, ic in CATEGORIES)
    first = ''.join(card(r) for r in RECIPES[:16])
    body = page_hero('All <em>recipes</em>', 'সব <em>রেসিপি</em>', f'{COUNT} dishes from our kitchen. Search by name, or by <a href="/fridge/">what’s already in your fridge</a>.', f'আমাদের রান্নাঘরের {num(COUNT)}টি পদ। নাম দিয়ে খুঁজুন, অথবা <a href="/fridge/">ফ্রিজে যা আছে তা দিয়ে</a>।',
                     [(None, 'Recipes', 'রেসিপি')], ('Recipe library', 'রেসিপির ভাণ্ডার'), ('rice', f'{COUNT} dishes', f'{num(COUNT)}টি পদ')) + f'''
<section class="section section-tight"><div class="wrap library">
 <form class="search-field search-lg" id="library-form" role="search"><label class="sr-only" for="library-q">{L('Search recipes', 'রেসিপি খুঁজুন')}</label>{icon('search')}<input type="search" id="library-q" name="q" {A('placeholder', 'Try “chingri”, “spinach” or “eid”', 'যেমন “চিংড়ি”, “পালং” বা “ঈদ”')} autocomplete="off"><button class="btn btn-primary" type="submit">{L('Search', 'খুঁজুন')}</button></form>
 <nav class="chip-row cat-row" id="library-cats" {A('aria-label', 'Categories', 'ধরন')}>{chips}</nav>
 <div class="list-bar"><h2 id="library-count" tabindex="-1">{L(f'{COUNT} recipes', f'{num(COUNT)}টি রেসিপি')}</h2><a class="link-arrow" href="/recipes/" id="library-clear" hidden>{L('Clear search', 'সার্চ মুছুন')}{icon('close')}</a></div>
 <p class="sr-only" id="library-status" role="status"></p>
 <div id="library-grid" class="recipe-grid">{first}</div>
 <nav id="library-pages" class="pagination" {A('aria-label', 'Pages', 'পাতা')}></nav>
</div></section>'''
    write('recipes/index.html', 'recipes', 'All recipes', 'সব রেসিপি', f'Search {COUNT} Bangladeshi home recipes by dish, ingredient or category.', body)


# ------------------------------------------------------------------ recipe detail
from urllib.parse import quote

def recipe_page(r):
    d = r['d']; ings, steps = d.get('ingredients', []), d.get('steps', [])
    line = lambda s: E(re.sub(r'\s*\(?\s*https?://\S+?\s*\)?(?=\s|$)', '', str(s)).replace('—', ', ').strip())
    desc = d.get('description', '')
    if len(desc) > 240: desc = desc[:240].rsplit(' ', 1)[0] + '…'
    facts = [('clock', ('Estimated time', 'আনুমানিক সময়'), tm(r['time'])), ('serves', ('Makes', 'পরিমাণ'), E(r['yield'])),
             ('basket', ('Ingredients', 'উপকরণ'), L(str(len(ings)), num(len(ings)))), ('steps', ('Steps', 'ধাপ'), L(str(len(steps)), num(len(steps))))]
    facts_html = ''.join(f'<div class="fact">{icon(ic)}<dt>{L(*k)}</dt><dd>{v}</dd></div>' for ic, k, v in facts if v)
    photo = (f'<figure class="recipe-photo"><div class="arch arch-photo arch-light"><img src="{E(r["img"])}" alt="{E(r["title"])}" width="760" height="760" fetchpriority="high"></div>'
             + sticker(CAT_ICON.get(r['cat'], 'bowl'), 'Cook<br>along', 'সাথে<br>রাঁধুন', 'st-recipe') + '</figure>') if r['img'] else ''
    ing = ''.join(f'<li><label class="ingredient-row"><input type="checkbox" data-ingredient="{i}"><span>{line(s)}</span></label></li>' for i, s in enumerate(ings))
    method = ''.join(f'<li><span class="step-number" aria-hidden="true">{L(str(i + 1), num(i + 1))}</span><p>{line(s)}</p></li>' for i, s in enumerate(steps))
    related = [x for x in RECIPES if x['cat'] == r['cat'] and x is not r and x['img']]
    related = (sorted(related, key=lambda x: (not x['featured'], abs(hash(x['slug'] + r['slug'])) % 997)))[:4]
    cook = (f'<dialog class="cook-dialog" id="cook-dialog" aria-labelledby="cook-title"><div class="sheet-head"><h2 id="cook-title">{L("Cook mode", "রান্নার মোড")}</h2><button class="tool-btn" data-cook="close" type="button" {A("aria-label", "Exit cook mode", "রান্নার মোড বন্ধ করুন")}>{icon("close")}</button></div>'
            f'<p class="cook-progress" id="cook-progress" role="status"></p><progress class="cook-meter" id="cook-meter" aria-label="Cooking progress"></progress><p id="cook-step" class="cook-step" tabindex="-1"></p>'
            f'<details class="cook-ings"><summary>{icon("basket")}{L("Ingredients", "উপকরণ")}</summary><ul>' + ''.join(f'<li>{line(s)}</li>' for s in ings) + '</ul></details>'
            f'<div class="cook-controls"><button class="btn btn-outline" data-cook="prev" type="button">{icon("back")}{L("Previous", "আগের ধাপ")}</button><button class="btn btn-primary" data-cook="next" type="button"><span data-next-label>{L("Next step", "পরের ধাপ")}</span>{icon("arrow")}</button></div></dialog>')
    note = f'<p class="lang-note l-bn" lang="bn">{icon("globe")}এই রেসিপির উপকরণ ও ধাপগুলো ইংরেজিতে লেখা।</p>' if ings or steps else ''
    body = f'''
<article class="recipe">
<section class="page-hero recipe-hero"><div class="wrap recipe-lead{" no-photo" if not r["img"] else ""}">
 <div class="recipe-intro">
  {crumb(('/recipes/', 'Recipes', 'রেসিপি'), (f'/recipes/?category={r["cat"]}', E(LABEL.get(r['cat'], r['cat'])), CAT_BN.get(r['cat'], '')), (None, E(r['title']), E(r['bt'])))}
  <a class="cat-pill" href="/recipes/?category={E(r['cat'])}">{icon(CAT_ICON.get(r['cat'], 'bowl'))}{cat(r['cat'])}</a>
  <h1>{tl(r)}</h1><p class="recipe-sub">{L(E(r['bt']), E(r['title']))}</p>
  {f'<p class="lede">{E(desc)}</p>' if desc else ''}
  <dl class="facts">{facts_html}</dl>
  <p class="time-disclaimer">{L('Time is approximate. Where no source time is available, the estimate uses the recipe steps or dish category. Resting, chilling and batch size can change the total.', 'সময় আনুমানিক। মূল সময় না থাকলে রান্নার ধাপ বা খাবারের ধরন থেকে হিসাব করা হয়েছে। বিশ্রাম, ঠান্ডা করা ও পরিমাণ অনুযায়ী সময় বদলাতে পারে।')}</p>
  {f'<p class="recipe-preview-notice">{icon("lock")}{L("Premium card preview. This recipe is free.", "প্রিমিয়াম কার্ডের প্রিভিউ। এই রেসিপিটি ফ্রি।")} <a href="/membership/#premium-preview-title">{L("View plans", "প্ল্যান দেখুন")}</a></p>' if r['premium_preview'] else ''}
  <div class="actions recipe-actions"><a class="btn btn-sun" href="#recipe-card">{L('Jump to recipe', 'রেসিপিতে যান')}{icon('down')}</a><button class="btn btn-light" id="start-cook" type="button">{icon('flame')}<span data-cook-label>{L('Start cooking', 'রান্না শুরু করুন')}</span></button><button class="btn btn-ghost-light" data-save="{E(r['id'])}" type="button">{icon('save')}<span data-save-label>{L('Save', 'সেভ')}</span></button><button class="tool-btn tool-outline tool-light" id="print-recipe" type="button" {A('aria-label', 'Print recipe', 'রেসিপি প্রিন্ট করুন')}>{icon('print')}</button></div>
 </div>
 {photo}
</div></section>
<div class="recipe-body wrap" id="recipe-card">
 <aside class="ingredient-panel" aria-labelledby="ingredients"><div class="panel-head"><h2 id="ingredients">{L('Ingredients', 'উপকরণ')}</h2><output id="prep-count"></output></div>{note}<ul class="ingredient-list">{ing}</ul><button type="button" class="link-arrow" id="reset-ingredients" disabled>{icon('close')}{L('Uncheck all', 'সব টিক তুলে দিন')}</button></aside>
 <section class="method" aria-labelledby="method"><div class="panel-head"><h2 id="method">{L('Method', 'রান্নার ধাপ')}</h2><button type="button" class="btn btn-sun btn-sm" data-cook-shortcut>{icon('flame')}{L('Cook mode', 'রান্নার মোড')}</button></div><ol class="step-list">{method}</ol></section>
</div>

<section class="recipe-share wrap" aria-labelledby="recipe-share-title" data-recipe-share data-share-title="{E(r['title'])}" data-share-title-bn="{E(r['bt'])}" data-share-path="/post/{E(r['slug'])}/">
 <div class="share-panel"><div class="share-copy"><span class="share-stamp" aria-hidden="true">{icon('share')}</span><div><p class="eyebrow">{L('From your kitchen to theirs', 'আপনার রান্নাঘর থেকে সবার কাছে')}</p><h2 id="recipe-share-title">{L('Good Food Is Better <em>Shared</em>', 'ভালো খাবার <em>ভাগ করে নিন</em>')}</h2><p>{L('Send this recipe to someone you’d love to cook with.', 'যার সাথে রাঁধতে চান, তাকে রেসিপিটা পাঠিয়ে দিন।')}</p></div></div>
 <div class="share-controls" role="group" {A('aria-label', 'Share this recipe', 'রেসিপিটি শেয়ার করুন')}>
  <a class="btn btn-outline recipe-social" data-recipe-social="facebook" target="_blank" rel="noopener noreferrer" href="https://www.facebook.com/sharer/sharer.php?u={quote('https://banglar-rannaghor.vercel.app/post/' + r['slug'] + '/', safe='')}">{icon('facebook')}Facebook</a>
  <a class="btn btn-outline recipe-social" data-recipe-social="whatsapp" target="_blank" rel="noopener noreferrer" href="https://wa.me/?text={quote(r['title'] + ' https://banglar-rannaghor.vercel.app/post/' + r['slug'] + '/', safe='')}">{icon('whatsapp')}WhatsApp</a>
  <a class="btn btn-outline recipe-social" data-recipe-social="pinterest" target="_blank" rel="noopener noreferrer" href="https://pinterest.com/pin/create/button/?url={quote('https://banglar-rannaghor.vercel.app/post/' + r['slug'] + '/', safe='')}&amp;description={quote(r['title'], safe='')}{'&amp;media=' + quote('https://banglar-rannaghor.vercel.app' + r['img'], safe='') if r['img'] else ''}">{icon('pinterest')}Pinterest</a>
  <button class="btn btn-outline" type="button" data-recipe-copy>{icon('link')}<span>{L('Copy link', 'লিংক কপি')}</span></button>
  <button class="btn btn-primary" type="button" data-recipe-native hidden>{icon('share')}{L('More', 'আরও')}</button>
 </div><p class="sr-only" data-recipe-share-status role="status" aria-live="polite"></p></div>
</section>
</article>
{f'<section class="section related"><div class="wrap"><div class="section-head"><h2>{L("More <em>" + E(LABEL.get(r["cat"], r["cat"]).lower()) + "</em>", "আরও <em>" + CAT_BN.get(r["cat"], "") + "</em>")}</h2><a class="link-arrow" href="/recipes/?category={E(r["cat"])}">{L("See all", "সব দেখুন")}{icon("arrow")}</a></div><div class="recipe-grid">{"".join(card(x) for x in related)}</div></div></section>' if related else ''}
{cook}'''
    write(f'post/{r["slug"]}/index.html', 'recipe', r['title'], r['bt'], (desc or f'{r["title"]}: a Banglar Rannaghor recipe.')[:155], body, f'data-slug="{E(r["slug"])}"')


# ------------------------------------------------------------------ guides & heritage
def tidy(s):
    s = s.replace('—', ', ')
    for a, b in [('The guide describes a meal built around rice: ', 'A Bangladeshi meal is built around rice: '), ('For everyday bhorta, the guide points to ', 'Everyday bhorta means '),
                 ('the guide suggests adding', 'add'), (' See the original guide for the shopping list.', ''), ('Browse the original for ', 'Cook your way through ')]:
        s = s.replace(a, b)
    return s


def heritage():
    regions = [('Old Dhaka', 'পুরান ঢাকা', 'Tehari, haleem, bakarkhani and rezala: rich, slow and made for sharing.', 'তেহারি, হালিম, বাকরখানি আর রেজালা: ভারী, ধীরে রাঁধা, ভাগ করে খাওয়ার জন্য।', ['tehari', 'haleem', 'bakarkhani', 'rezala']),
               ('Sylhet', 'সিলেট', 'Akhni: rice and meat cooked together for iftar, weddings and Eid.', 'আখনি: ইফতার, বিয়ে আর ঈদে মাংস আর চাল একসাথে রান্না।', ['akhni']),
               ('Chattogram', 'চট্টগ্রাম', 'Mezbani beef, cooked in huge pots for community feasts.', 'মেজবানির গরুর মাংস, বিশাল ডেকচিতে সবার জন্য রান্না।', ['mezbani', 'kala bhuna']),
               ('Rivers & coast', 'নদী ও সাগর', 'Rui and pabda from the rivers, ilish in season, shutki along the coast.', 'নদীর রুই আর পাবদা, মৌসুমে ইলিশ, উপকূলে শুঁটকি।', ['ilish', 'pabda', 'rui', 'shutki', 'chingri'])]
    reg = ''
    for i, (name, bn, copy, copy_bn, words) in enumerate(regions):
        hits = find(*[rf'\b{w}' for w in words], n=1)[:3]
        links = ''.join(f'<li><a href="{url(h)}">{icon("arrow")}{tl(h)}</a></li>' for h in hits)
        reg += f'<article class="region r-{i % 4}"><span class="region-pin">{icon("pin")}</span><h3>{L(name, bn)}</h3><p>{L(copy, copy_bn)}</p>' + (f'<ul class="region-links">{links}</ul>' if links else '') + '</article>'
    starters = find(r'bhorta', r'\bdal\b|daal', r'khichuri', r'tehari', r'pitha', r'biryani|biriyani', r'ilish|hilsa', r'rezala', n=1)[:8]
    secs = GUIDES['heritage']['sections']
    meal = ''.join(f'<p>{L(E(tidy(p)), MEAL_BN[i])}</p>' for i, p in enumerate(secs[0]['paragraphs']))
    order = [(('Something bitter or a bhorta', 'তেতো কিছু বা ভর্তা'), ('to wake the plate up', 'দিয়ে শুরু')), (('Dal and vegetables', 'ডাল আর সবজি'), ('the everyday heart of the meal', 'রোজকার খাবারের প্রাণ')), (('Fish or meat', 'মাছ বা মাংস'), ('to finish, with more rice', 'শেষে, আরেকটু ভাতের সাথে'))]
    order_html = ''.join(f'<li><span class="meal-no">{L(str(i), num(i))}</span><span><strong>{L(*a)}</strong> {L(*b)}</span></li>' for i, (a, b) in enumerate(order, 1))
    body = page_hero('The <em>Bangladeshi</em> kitchen', '<em>বাংলার</em> রান্নাঘর', 'Rice at the centre, rivers on every side, and a dish for every district. Here’s how we eat, and where to start cooking.', 'মাঝখানে ভাত, চারপাশে নদী, আর প্রতিটি জেলার নিজের পদ। আমরা কীভাবে খাই আর কোথা থেকে রান্না শুরু করবেন, এখানে।',
                     [(None, 'Bangladeshi kitchen', 'বাংলার রান্না')], ('Food & heritage', 'খাবার ও ঐতিহ্য'), ('pot', '64 districts', '৬৪ জেলা')) + f'''
<section class="section"><div class="wrap split">
 <figure class="split-figure"><div class="arch arch-photo"><img src="/assets/table.webp" alt="A home meal tray with rice, bhorta and curries" width="1080" height="1080"></div>{sticker('rice', 'Bhaat<br>first', 'আগে<br>ভাত', 'st-table')}</figure>
 <div class="split-copy prose"><p class="eyebrow">{L('How we eat', 'আমরা যেভাবে খাই')}</p><h2>{L('Around the <em>rice table</em>', '<em>ভাতের টেবিল</em> ঘিরে')}</h2>{meal}<ol class="meal-order">{order_html}</ol></div>
</div></section>
<section class="section band band-paper2 scallop"><div class="wrap"><div class="section-head"><h2>{L('A taste of <em>every region</em>', '<em>প্রতিটি অঞ্চলের</em> স্বাদ')}</h2><p>{L('A few places to start. Each one could fill a cookbook.', 'শুরু করার কয়েকটি জায়গা। প্রতিটি নিয়েই একটা রান্নার বই হয়ে যায়।')}</p></div><div class="regions">{reg}</div></div></section>
<section class="section"><div class="wrap"><div class="section-head"><h2>{L('Where to <em>start</em>', 'কোথা থেকে <em>শুরু</em>')}</h2><a class="link-arrow" href="/recipes/">{L('All recipes', 'সব রেসিপি')}{icon('arrow')}</a></div><div class="recipe-grid">{''.join(card(r) for r in starters)}</div></div></section>'''
    write('bangladeshi-kitchen/index.html', 'heritage', 'The Bangladeshi kitchen', 'বাংলার রান্নাঘর', 'How a Bangladeshi meal comes together, regional dishes worth knowing, and where to start cooking.', body)


GUIDE_META = [('spices', 'spice-glossary', ('Spice <em>glossary</em>', 'মসলার <em>তালিকা</em>'), ('Spice glossary', 'মসলার তালিকা'), ('Pantry', 'ভাঁড়ার'), ('The masala box in Bangla and English, so a recipe never stops you at the shop.', 'বাংলা আর ইংরেজিতে মসলার বাক্স, যাতে দোকানে গিয়ে আটকে না যান।'), 'chili', 'nb-sun'),
              ('techniques', 'kitchen-hacks', ('Kitchen <em>hacks</em>', 'রান্নার <em>কৌশল</em>'), ('Kitchen hacks', 'রান্নার কৌশল'), ('Tips', 'কৌশল'), ('Small habits that make rice fluffier, pastes quicker and curries calmer.', 'ছোট ছোট অভ্যাস: ঝরঝরে ভাত, ঝটপট বাটা, নিশ্চিন্ত তরকারি।'), 'spoon', 'nb-doi'),
              ('meal-plan', 'meal-planning', ('Weekly <em>meal plan</em>', 'সাপ্তাহিক <em>মেনু</em>'), ('Weekly meal plan', 'সাপ্তাহিক মেনু'), ('Plan', 'পরিকল্পনা'), ('Decide once for the whole week. Cook once, eat twice.', 'পুরো সপ্তাহের জন্য একবারেই ঠিক করুন। একবার রাঁধুন, দুবার খান।'), 'rice', 'nb-paper')]


def guides():
    cards = ''.join(f'<a class="index-card {c}" href="/kitchen-guides/{k}/"><span class="card-tab">{L(*tab)}</span><span class="index-icon">{icon(ic)}</span><strong>{L(*plain)}</strong><span class="index-copy">{L(*lede)}</span><span class="round-go">{icon("arrow")}</span></a>' for k, _, _, plain, tab, lede, ic, c in GUIDE_META)
    write('kitchen-guides/index.html', 'guides', 'Kitchen guides', 'রান্নার গাইড', 'Spice glossary, kitchen tips and a weekly Bangladeshi meal plan.',
          page_hero('Kitchen <em>guides</em>', 'রান্নার <em>গাইড</em>', 'Short, practical pages to keep open while you cook.', 'রান্নার সময় খুলে রাখার মতো ছোট, কাজের পাতা।', [(None, 'Kitchen guides', 'রান্নার গাইড')], ('Learn', 'শিখুন'), ('book', '3 guides', '৩টি গাইড'))
          + f'<section class="section section-tight"><div class="wrap"><div class="notebook notebook-3">{cards}</div></div></section>')
    for k, src, title, plain, tab, lede, ic, c in GUIDE_META:
        secs = GUIDES[src]['sections']; toc_items = []
        if k == 'spices':
            blocks = ''
            for s in secs:
                sid = 'g-' + slugify(s['heading']); toc_items.append((sid, s['heading'], SPICE_HEAD_BN[s['heading']]))
                pairs = [p.split(' — ') if ' — ' in p else [p, ''] for p in re.split(r';\s*', s['paragraphs'][0].rstrip('.'))]
                blocks += f'<section class="guide-sec" id="{sid}"><h2>{L(E(s["heading"]), SPICE_HEAD_BN[s["heading"]])}</h2><dl class="spice-grid">' + ''.join(
                    f'<div class="spice"><dt>{L(E(a.strip().capitalize()), SPICE_BN.get(a.strip().lower(), E(b.strip())))}</dt><dd>{L(E(b.strip()), E(a.strip().capitalize()))}</dd></div>' for a, b in pairs) + '</dl></section>'
        elif k == 'meal-plan':
            days = [s for s in secs if s['heading'] != 'Make it fit the week']; tip = [s for s in secs if s['heading'] == 'Make it fit the week']
            toc_items += [('g-week', 'The week', 'সপ্তাহজুড়ে'), ('g-fit', 'Make it fit the week', 'সপ্তাহের সাথে মিলিয়ে নিন')]
            blocks = f'<section class="guide-sec" id="g-week"><h2>{L("The week", "সপ্তাহজুড়ে")}</h2><div class="days">' + ''.join(
                f'<article class="day"><h3>{L(E(s["heading"]), DAYS_BN[s["heading"]][0])}</h3><p>{L(E(tidy(s["paragraphs"][0])), DAYS_BN[s["heading"]][1])}</p></article>' for s in days) + '</div></section>'
            blocks += ''.join(f'<section class="guide-sec callout" id="g-fit"><h2>{L(E(s["heading"]), DAYS_BN[s["heading"]][0])}</h2><p>{L(E(tidy(s["paragraphs"][0])), DAYS_BN[s["heading"]][1])}</p></section>' for s in tip)
        else:
            blocks = ''
            for i, s in enumerate(secs, 1):
                sid = 'g-' + slugify(s['heading']); hb, pb = HACKS_BN[i - 1]; toc_items.append((sid, s['heading'], hb))
                blocks += f'<section class="guide-sec tip" id="{sid}"><span class="tip-no" aria-hidden="true">{L(str(i), num(i))}</span><div><h2>{L(E(s["heading"]), hb)}</h2><p>{L(" ".join(E(tidy(p)) for p in s["paragraphs"]), pb)}</p></div></section>'
        toc = f'<nav class="toc" {A("aria-label", "On this page", "এই পাতায়")}><p class="eyebrow">{L("On this page", "এই পাতায়")}</p>' + ''.join(f'<a href="#{i}">{L(E(en), bn)}</a>' for i, en, bn in toc_items) + '</nav>'
        others = ''.join(f'<a class="mini-link" href="/kitchen-guides/{k2}/">{icon(ic2)}{L(*p2)}{icon("arrow")}</a>' for k2, _, _, p2, _, _, ic2, _ in GUIDE_META if k2 != k)
        body = page_hero(*title, *lede, [('/kitchen-guides/', 'Kitchen guides', 'রান্নার গাইড'), (None, *plain)], tab, (ic, 'Keep it open<br>while cooking', 'রান্নার সময়<br>খুলে রাখুন')) + \
            f'<section class="section section-tight"><div class="wrap guide-layout"><aside class="guide-side">{toc}<div class="side-more"><p class="eyebrow">{L("More guides", "আরও গাইড")}</p>{others}</div></aside><div class="guide-main">{blocks}</div></div></section>'
        write(f'kitchen-guides/{k}/index.html', 'guide', plain[0], plain[1], lede[0], body)


def slugify(s): return re.sub(r'[^a-z0-9]+', '-', s.lower()).strip('-')


# ------------------------------------------------------------------ about, membership, contact, legal
def about():
    picks = [r for r in RECIPES if r['featured'] and r['img']][:4]
    promise = [(('Cooked more than once', 'একবারের বেশি রাঁধা'), ('Every recipe is made several times in our home kitchen before it goes up.', 'প্রতিটি রেসিপি প্রকাশের আগে আমাদের ঘরের রান্নাঘরে কয়েকবার রাঁধা হয়।'), 'flame'),
               (('Written for home cooks', 'ঘরের রাঁধুনির জন্য লেখা'), ('Normal pans, normal stoves, and ingredients you can find in a Bangladeshi or South Asian grocer.', 'সাধারণ হাঁড়ি-পাতিল, সাধারণ চুলা, আর দেশি দোকানে পাওয়া যায় এমন উপকরণ।'), 'pot'),
               (('Honest about the misses', 'ভুলগুলোও খোলাখুলি'), ('When something fails, like a doi that wouldn’t set, we say so and tell you what fixed it.', 'কিছু না হলে, যেমন দই না জমলে, আমরা তা বলি আর কীভাবে ঠিক হলো সেটাও জানাই।'), 'heart')]
    pr = ''.join(f'<li><span class="promise-icon">{icon(ic)}</span><span class="promise-no">{L(f"0{i}", "০" + num(i))}</span><h3>{L(*h)}</h3><p>{L(*p)}</p></li>' for i, (h, p, ic) in enumerate(promise, 1))
    body = page_hero('A family <em>kitchen</em>', 'একটি পারিবারিক <em>রান্নাঘর</em>', 'Banglar Rannaghor started as a family cooking project in 2016. It’s still cooked the same way: at home, a few times over, before anything is shared.', 'বাংলার রান্নাঘর শুরু হয়েছিল ২০১৬ সালে, একটি পারিবারিক রান্নার উদ্যোগ হিসেবে। এখনো একইভাবে রাঁধা হয়: ঘরে, কয়েকবার, তারপর ভাগ করা হয়।',
                     [(None, 'About', 'আমাদের কথা')], ('Our story', 'আমাদের গল্প'), ('heart', 'Since<br>2016', '২০১৬<br>থেকে')) + f'''
<section class="section section-tight"><div class="wrap split">
 <figure class="split-figure"><div class="polaroid polaroid-lg"><img src="/assets/family.webp" alt="Fardeen and his mother holding a bowl of homemade food" width="680" height="774"><span>{L('Fardeen &amp; Ammu', 'ফারদিন ও আম্মু')}</span></div></figure>
 <div class="split-copy prose"><p class="eyebrow">{L('Our story', 'আমাদের গল্প')}</p><h2>{L('The food we <em>grew up on</em>', 'যে খাবারে <em>বড় হয়েছি</em>')}</h2>
  <p>{L('Many of the recipes here are the dishes Fardeen grew up eating, taught by his mother: the dal on a weekday, the akhni when relatives arrive, the mishti doi that took three tries to set.', 'এখানের অনেক রেসিপিই ফারদিনের ছোটবেলার খাবার, মায়ের হাতে শেখা: সপ্তাহের মাঝের ডাল, আত্মীয় এলে আখনি, তিনবারের চেষ্টায় জমা মিষ্টি দই।')}</p>
  <p>{L('We cook Bangladeshi food first, and we cook what our family loves from further away too, from butter chicken to jollof rice.', 'আমরা আগে বাংলাদেশি রান্না করি, আর দূরের যেসব খাবার আমাদের পরিবারের প্রিয়, সেগুলোও: বাটার চিকেন থেকে জলোফ রাইস।')}</p></div>
</div></section>
<section class="section band band-sun scallop"><div class="wrap"><div class="section-head"><h2>{L('How we <em>test</em>', 'আমরা যেভাবে <em>পরীক্ষা</em> করি')}</h2><p>{L('If it isn’t good enough for our own table, it isn’t good enough for yours.', 'যা আমাদের নিজেদের টেবিলের যোগ্য নয়, তা আপনার টেবিলেরও নয়।')}</p></div>
 <ol class="promise">{pr}</ol></div></section>
<section class="section"><div class="wrap"><div class="section-head"><h2>{L('Cook with <em>us</em>', 'আমাদের সাথে <em>রাঁধুন</em>')}</h2><a class="link-arrow" href="{YOUTUBE}" rel="noopener">{icon('youtube')}{L('Watch on YouTube', 'ইউটিউবে দেখুন')}{icon('arrow')}</a></div><div class="recipe-grid">{''.join(card(r) for r in picks)}</div></div></section>'''
    write('about/index.html', 'about', 'About us', 'আমাদের কথা', 'Banglar Rannaghor is a family kitchen sharing tested Bangladeshi home recipes since 2016.', body)


def membership():
    chosen = [next(r for r in RECIPES if r['slug'] == slug) for slug in ['kacchi-biryani', 'chicken-tikka-biryani', 'comillar-mini-rasmalai']]
    premium_cards = ''
    for r in chosen:
        short_title = {'kacchi-biryani':'Kacchi Biryani','chicken-tikka-biryani':'Chicken Tikka Biryani','comillar-mini-rasmalai':'Comilla’s Mini Rasmalai'}[r['slug']]
        premium_cards += f'''<article class="premium-card"><div class="premium-photo"><img src="{E(r['img'])}" alt="" width="760" height="620" loading="lazy"><span class="premium-badge">{icon('lock')}{L('Members only', 'শুধু সদস্যদের জন্য')}</span><span class="premium-demo">{L('Card preview', 'কার্ডের প্রিভিউ')}</span></div><div class="premium-copy"><p class="eyebrow">{cat(r['cat'])}</p><p class="premium-time">{icon("clock")}{L("Est.", "প্রায়")} {tm(r["time"])}</p><h3>{L(E(short_title), E(r["bt"]))}</h3><p class="premium-subtitle">{L(E(r['bt']), E(short_title))}</p><div class="premium-card-foot"><a class="btn btn-primary" href="#membership-plans">{icon('lock')}{L('View membership plans', 'মেম্বারশিপ প্ল্যান দেখুন')}</a><a class="premium-public" href="/post/{E(r['slug'])}/">{L('Read the free recipe', 'ফ্রি রেসিপিটি পড়ুন')}{icon('arrow')}</a></div></div></article>'''
    cards = '' 
    for key, name, bn, price, per, perks, hot in PLANS:
        cards += (f'<article class="plan{" plan-hot" if hot else ""}" data-plan-card="{key}">' + (sticker('heart', 'Most<br>loved', 'সবার<br>প্রিয়', 'st-plan') if hot else '')
                  + (f'<p class="plan-tag plan-tag-hot">{icon("star")}{L("Yearly · best value", "বার্ষিক · সেরা দাম")}</p>' if hot else f'<p class="plan-tag">{icon("clock")}{L("Monthly", "মাসিক")}</p>') + f'<h2>{L(name, bn)}</h2><p class="plan-price">{price}<small> / {L(*per)}</small></p><ul class="ticks">'
                  + ''.join(f'<li>{icon("check")}{L(*p)}</li>' for p in perks) + f'</ul><button type="button" class="btn {"btn-primary" if hot else "btn-outline"} btn-block" data-plan="{key}"><span data-plan-label>{L("Choose " + name, bn + " বেছে নিন")}</span></button></article>')
    faq = [(('Do I need a membership to cook?', 'রান্না করতে কি মেম্বারশিপ লাগবে?'), ('No. Every recipe, guide and meal plan on this site is free, and so is a recipe account for saving dishes.', 'না। এই সাইটের সব রেসিপি, গাইড আর মেনু ফ্রি, রেসিপি সেভ করার অ্যাকাউন্টও ফ্রি।')),
           (('What happens when I choose a plan?', 'প্ল্যান বাছলে কী হয়?'), ('Your plan is reserved on your account. Online payment isn’t switched on yet, so you won’t be charged anything today. We’ll ask you to confirm before your first payment.', 'প্ল্যানটি আপনার অ্যাকাউন্টে রিজার্ভ হয়। অনলাইন পেমেন্ট এখনো চালু হয়নি, তাই আজ কোনো টাকা কাটা হবে না। প্রথম পেমেন্টের আগে আপনার সম্মতি নেওয়া হবে।')),
           (('Can I switch or cancel?', 'প্ল্যান বদলানো বা বাতিল করা যাবে?'), ('Yes. Change or cancel your reservation from your account page at any time.', 'হ্যাঁ। অ্যাকাউন্ট পাতা থেকে যেকোনো সময় রিজার্ভেশন বদলাতে বা বাতিল করতে পারবেন।')),
           (('What’s the difference between the plans?', 'দুই প্ল্যানের পার্থক্য কী?'), ('Family includes everything in Friend for a full year, plus seasonal PDF collections and a vote on what we cook next.', 'পরিবার প্ল্যানে পুরো এক বছরের বন্ধু সুবিধা, সাথে মৌসুমি পিডিএফ সংকলন আর পরের রান্নায় ভোট।'))]
    faq_html = ''.join(f'<details class="faq" name="faq"><summary>{L(*q)}<span class="faq-ic">{icon("chev")}</span></summary><p>{L(*a)}</p></details>' for q, a in faq)
    body = page_hero('Pull up a <em>chair</em>', 'বসে <em>পড়ুন</em>', 'We’ve been cooking with you for a decade. Join the family and help decide what we cook next.', 'এক দশক ধরে আপনাদের সাথে রাঁধছি। পরিবারে যোগ দিন, পরের রান্না বাছাইয়ে আপনিও থাকুন।',
                     [(None, 'Membership', 'মেম্বারশিপ')], ('Membership', 'মেম্বারশিপ'), ('star', 'From<br>CA$4.99', 'শুরু<br>CA$4.99')) + f'''
<section class="section section-tight"><div class="wrap">
 <div class="member-status" data-membership-status hidden></div>
 <div class="plans" id="membership-plans">{cards}</div>
 <p class="fine center">{L('Prices in Canadian dollars. Choosing a plan reserves it; no payment is taken yet.', 'দাম কানাডিয়ান ডলারে। প্ল্যান বাছলে তা রিজার্ভ হয়; এখনো কোনো পেমেন্ট নেওয়া হয় না।')}</p>
</div></section>
<section class="section premium-preview band band-paper2 scallop" aria-labelledby="premium-preview-title"><div class="wrap">
 <div class="section-head"><div><p class="eyebrow">{icon('idea')}{L('Design preview', 'ডিজাইন প্রিভিউ')}</p><h2 id="premium-preview-title">{L('A Look at <em>Members-Only Recipes</em>', 'সদস্যদের রেসিপি <em>যেমন দেখাবে</em>')}</h2></div><p>{L('A preview of the premium card design. These sample dishes are still free to read and cook.', 'প্রিমিয়াম কার্ডের ডিজাইন প্রিভিউ। নমুনার এই রেসিপিগুলো এখনো ফ্রি পড়তে ও রাঁধতে পারবেন।')}</p></div>
 <div class="premium-grid">{premium_cards}</div>
 <div class="premium-notice">{icon('idea')}<p>{L('Preview only. No recipe is locked and choosing a plan reserves it, without taking payment.', 'শুধু প্রিভিউ। কোনো রেসিপি লক করা নেই। প্ল্যান বাছলে শুধু রিজার্ভ হয়, কোনো পেমেন্ট নেওয়া হয় না।')}</p></div>
</div></section>
<section class="section"><div class="wrap faq-wrap"><div class="section-head stack"><h2>{L('Good <em>questions</em>', 'ভালো <em>প্রশ্ন</em>')}</h2><p>{L('Still unsure? <a href="/contact/">Ask us</a>.', 'এখনো দ্বিধা? <a href="/contact/">আমাদের জিজ্ঞেস করুন</a>।')}</p></div><div class="faqs">{faq_html}</div></div></section>'''
    write('membership/index.html', 'membership', 'Membership', 'মেম্বারশিপ', 'Friend and Family memberships: full-length cooking videos, test-kitchen notes and seasonal collections.', body)


def ffield(fid, name, en, bn, control, hint=''):
    return f'<div class="au-field"><label for="{fid}">{L(en, bn)}</label>{control}{hint}<small class="au-error" id="{fid}-error" hidden></small></div>'


def contact():
    topics = [('recipe', 'A recipe question', 'রেসিপি নিয়ে প্রশ্ন'), ('membership', 'Membership', 'মেম্বারশিপ'), ('account', 'My account', 'আমার অ্যাকাউন্ট'), ('other', 'Something else', 'অন্য কিছু')]
    opts = ''.join(f'<option value="{k}" data-bn="{bn}">{en}</option>' for k, en, bn in topics)
    body = page_hero('Say <em>hello</em>', '<em>যোগাযোগ</em> করুন', 'A recipe question, a dish you want us to try, or a problem with your account. We read every message.', 'রেসিপি নিয়ে প্রশ্ন, কোনো পদ রাঁধার অনুরোধ, বা অ্যাকাউন্টের সমস্যা। প্রতিটি বার্তা আমরা পড়ি।',
                     [(None, 'Contact', 'যোগাযোগ')], ('Contact', 'যোগাযোগ'), ('mail', 'We read<br>every note', 'প্রতিটি বার্তা<br>পড়ি')) + f'''
<section class="section section-tight"><div class="wrap contact-grid">
 <form class="panel form-card" data-contact-form novalidate>
  <h2>{L('Write to the <em>kitchen</em>', '<em>রান্নাঘরে</em> লিখুন')}</h2>
  {ffield('c-name', 'name', 'Your name', 'আপনার নাম', '<div class="au-input"><input id="c-name" name="name" autocomplete="name" required maxlength="80"></div>')}
  {ffield('c-email', 'email', 'Email address', 'ইমেইল ঠিকানা', '<div class="au-input"><input id="c-email" name="email" type="email" autocomplete="email" required></div>')}
  {ffield('c-topic', 'topic', 'What’s it about?', 'বিষয় কী?', f'<div class="au-input au-select"><select id="c-topic" name="topic">{opts}</select>{icon("chev")}</div>')}
  {ffield('c-message', 'message', 'Message', 'বার্তা', '<div class="au-input"><textarea id="c-message" name="message" rows="6" required minlength="10" maxlength="3000"></textarea></div>', '<small id="c-message-hint">' + L('At least 10 characters.', 'অন্তত ১০ অক্ষর।') + '</small>')}
  <p class="form-feedback" data-feedback role="alert" tabindex="-1" hidden></p>
  <button class="btn btn-primary btn-block" type="submit"><span data-label>{L('Send message', 'বার্তা পাঠান')}</span>{icon('arrow')}</button>
 </form>
 <aside class="contact-side">
  <div class="panel panel-sun"><span class="panel-icon">{icon('spoon')}</span><h2>{L('Recipe <em>stuck?</em>', 'রেসিপিতে <em>আটকে গেছেন?</em>')}</h2><p>{L('Tell us which recipe and which step. Describe what you see too: colour, texture, how long it’s been on the heat.', 'কোন রেসিপি আর কোন ধাপ, জানান। যা দেখছেন তাও লিখুন: রং, ঘনত্ব, কতক্ষণ চুলায় আছে।')}</p></div>
  <div class="panel"><span class="panel-icon">{icon('heart')}</span><h2>{L('Find <em>us</em>', 'আমাদের <em>খুঁজুন</em>')}</h2><p>{L('New videos and kitchen moments go up here first.', 'নতুন ভিডিও আর রান্নাঘরের মুহূর্ত প্রথমে এখানেই আসে।')}</p><div class="social-rows"><a href="{YOUTUBE}" rel="noopener">{icon('youtube')}YouTube{icon('arrow')}</a><a href="{INSTAGRAM}" rel="noopener">{icon('instagram')}Instagram{icon('arrow')}</a></div></div>
 </aside>
</div></section>'''
    write('contact/index.html', 'contact', 'Contact', 'যোগাযোগ', 'Send Banglar Rannaghor a recipe question or account message.', body)


def legal():
    privacy = [(('What we collect', 'আমরা কী সংগ্রহ করি'), [('If you make an account: your name, email address and password. Passwords are stored only as a salted hash.', 'অ্যাকাউন্ট খুললে: আপনার নাম, ইমেইল আর পাসওয়ার্ড। পাসওয়ার্ড শুধু সল্টেড হ্যাশ হিসেবে রাখা হয়।'),
                                                              ('Recipes you save while logged in, and any membership plan you reserve.', 'লগ ইন থাকা অবস্থায় সেভ করা রেসিপি আর রিজার্ভ করা মেম্বারশিপ প্ল্যান।'),
                                                              ('Messages you send through the contact form: your name, email, topic and message.', 'যোগাযোগ ফর্মে পাঠানো বার্তা: নাম, ইমেইল, বিষয় আর বার্তা।')]),
               (('What stays on your device', 'যা আপনার ডিভাইসে থাকে'), [('Without an account, saved recipes, ingredient checklists and cook-mode progress live in your browser’s local storage. Clearing site data removes them.', 'অ্যাকাউন্ট ছাড়া সেভ করা রেসিপি, উপকরণের টিক আর রান্নার মোডের অগ্রগতি ব্রাউজারের লোকাল স্টোরেজে থাকে। সাইট ডেটা মুছলে এগুলোও মুছে যায়।')]),
               (('Cookies', 'কুকি'), [('We set one cookie, br_session, only after you log in. It keeps you signed in for up to seven days. There are no advertising or tracking cookies.', 'লগ ইন করার পরই শুধু একটি কুকি (br_session) রাখা হয়, যা সাত দিন পর্যন্ত আপনাকে লগ ইন রাখে। কোনো বিজ্ঞাপন বা ট্র্যাকিং কুকি নেই।')]),
               (('What we don’t do', 'আমরা যা করি না'), [('No ads, no analytics trackers, no selling or sharing your details.', 'কোনো বিজ্ঞাপন নেই, ট্র্যাকার নেই, আপনার তথ্য বিক্রি বা শেয়ার করা হয় না।')]),
               (('Your choices', 'আপনার পছন্দ'), [('Change your password from your account page. To delete your account and its data, send us a message from the contact page using your account email.', 'অ্যাকাউন্ট পাতা থেকে পাসওয়ার্ড বদলান। অ্যাকাউন্ট ও তথ্য মুছতে অ্যাকাউন্টের ইমেইল দিয়ে যোগাযোগ পাতা থেকে বার্তা পাঠান।')])]
    terms = [(('Using the recipes', 'রেসিপি ব্যবহার'), [('Recipes, photos and videos are © Banglar Rannaghor. Cook them, share links to them, and tell your friends. Please don’t republish them as your own.', 'রেসিপি, ছবি ও ভিডিও © বাংলার রান্নাঘর। রাঁধুন, লিংক শেয়ার করুন, বন্ধুদের বলুন। দয়া করে নিজের নামে পুনঃপ্রকাশ করবেন না।')]),
             (('Cooking safely', 'নিরাপদে রান্না'), [('Use your judgement with heat, knives and allergens. Check ingredients against your own dietary needs.', 'আগুন, ছুরি আর অ্যালার্জির ব্যাপারে নিজের বিবেচনা ব্যবহার করুন। নিজের খাদ্যাভ্যাস অনুযায়ী উপকরণ যাচাই করুন।')]),
             (('Your account', 'আপনার অ্যাকাউন্ট'), [('Keep your password and recovery code private. You’re responsible for activity on your account.', 'পাসওয়ার্ড আর রিকভারি কোড গোপন রাখুন। অ্যাকাউন্টের কার্যকলাপের দায় আপনার।')]),
             (('Membership', 'মেম্বারশিপ'), [('Choosing a plan reserves it. No payment is taken until online checkout opens and you confirm. You can cancel a reservation at any time.', 'প্ল্যান বাছলে তা রিজার্ভ হয়। অনলাইন চেকআউট চালু হয়ে আপনি সম্মতি না দেওয়া পর্যন্ত কোনো পেমেন্ট নেওয়া হয় না। যেকোনো সময় রিজার্ভেশন বাতিল করা যায়।')]),
             (('Changes', 'পরিবর্তন'), [('If these terms change in a meaningful way, we’ll update this page and note the date.', 'শর্তে গুরুত্বপূর্ণ পরিবর্তন হলে এই পাতা হালনাগাদ করে তারিখ উল্লেখ করা হবে।')])]
    for slug, title, secs, lede, ic in [('privacy', ('Privacy', 'গোপনীয়তা'), privacy, ('What we keep, why, and how to remove it. Written in plain language.', 'আমরা কী রাখি, কেন রাখি, আর কীভাবে মুছবেন। সহজ ভাষায়।'), 'key'),
                                        ('terms', ('Terms', 'শর্তাবলি'), terms, ('The short version of the rules for using this site.', 'এই সাইট ব্যবহারের নিয়ম, সংক্ষেপে।'), 'book')]:
        blocks = ''.join(f'<section class="guide-sec" id="g-{slugify(h[0])}"><h2>{L(*h)}</h2>' + ''.join(f'<p>{L(*p)}</p>' for p in ps) + '</section>' for h, ps in secs)
        toc = f'<nav class="toc" {A("aria-label", "On this page", "এই পাতায়")}><p class="eyebrow">{L("On this page", "এই পাতায়")}</p>' + ''.join(f'<a href="#g-{slugify(h[0])}">{L(*h)}</a>' for h, _ in secs) + '</nav>'
        write(f'{slug}/index.html', slug, title[0], title[1], lede[0], page_hero(*title, *lede, [(None, *title)], ('Updated December 2026', 'হালনাগাদ: ডিসেম্বর ২০২৬'), (ic, 'Plain<br>language', 'সহজ<br>ভাষায়'))
              + f'<section class="section section-tight"><div class="wrap guide-layout"><aside class="guide-side">{toc}</aside><div class="guide-main prose">{blocks}</div></div></section>')


# ------------------------------------------------------------------ accounts
def accounts():
    email = field('email', 'Email address', 'ইমেইল ঠিকানা', 'email', 'username')
    aside = lambda r, q: (f'<aside class="auth-art"><div class="arch arch-photo arch-light"><img src="{r["img"]}" alt="" width="760" height="760"></div>{sticker(q[0], q[1], q[2], "st-auth")}'
                          f'<a class="note-card note-static" href="{url(r)}"><span class="eyebrow">{L("Cook this next", "এরপর এটা রাঁধুন")}</span><strong>{tl(r)}</strong></a></aside>')
    perks = '<ul class="perks">' + ''.join(f'<li><span class="perk-ic">{icon(ic)}</span><span class="perk-t">{L(*t)}</span></li>' for ic, t in [('save', ('Saved recipes on every device', 'সব ডিভাইসে সেভ করা রেসিপি')), ('flame', ('Cook mode picks up where you stopped', 'যেখানে থেমেছিলেন সেখান থেকে রান্না')), ('heart', ('Free, no card needed', 'ফ্রি, কোনো কার্ড লাগবে না'))]) + '</ul>'
    for signup in (False, True):
        route = 'signup' if signup else 'login'
        inputs = (field('name', 'Your name', 'আপনার নাম', 'text', 'name') if signup else '') + email + field('password', 'Password', 'পাসওয়ার্ড', 'password', 'new-password' if signup else 'current-password', new=signup)
        switch = (L('Already have an account?', 'আগেই অ্যাকাউন্ট আছে?') + f' <a href="/login/" data-auth-switch>{L("Log in", "লগ ইন")}</a>') if signup else (L('New here?', 'নতুন?') + f' <a href="/signup/" data-auth-switch>{L("Create a free account", "ফ্রি অ্যাকাউন্ট খুলুন")}</a>')
        extra = receipt if signup else f'<p class="au-recover-link"><a href="/recover/" data-auth-switch>{icon("key")}{L("Forgot your password?", "পাসওয়ার্ড ভুলে গেছেন?")}</a></p>'
        r = BY_SLUG['sylheti-akhni' if signup else 'palong-shaak-dal-recipe']
        title = ('Join the <em>kitchen</em>', '<em>রান্নাঘরে</em> যোগ দিন') if signup else ('Welcome <em>back</em>', 'আবার <em>স্বাগতম</em>')
        intro = ('Save recipes and keep your cooking in one place.', 'রেসিপি সেভ করুন, আপনার রান্না এক জায়গায় রাখুন।') if signup else ('Open your saved recipes and pick up where you left off.', 'সেভ করা রেসিপি খুলুন, যেখানে থেমেছিলেন সেখান থেকে শুরু করুন।')
        body = (f'<section class="auth-page"><div class="wrap auth-grid"><div class="auth-card">{gamcha("gamcha-card")}<p class="eyebrow">{L(*(("Free recipe account", "ফ্রি রেসিপি অ্যাকাউন্ট") if signup else ("Log in", "লগ ইন")))}</p><h1>{L(*title)}</h1>'
                f'<p class="au-intro">{L(*intro)}</p>{perks if signup else ""}{form(route, inputs, *(("Create account", "অ্যাকাউন্ট খুলুন") if signup else ("Log in", "লগ ইন")), icon)}{extra}<p class="au-switch">{switch}</p></div>'
                f'{aside(r, ("rice", "Bhaat<br>&amp; love", "ভাত<br>ও ভালোবাসা") if signup else ("dal", "Dal<br>tonight?", "আজ রাতে<br>ডাল?"))}</div></section>')
        write(f'{route}/index.html', route, 'Sign up' if signup else 'Log in', 'সাইন আপ' if signup else 'লগ ইন', 'Create a free Banglar Rannaghor recipe account.' if signup else 'Log in to your Banglar Rannaghor account.', body)
    rec_inputs = email + field('code', 'Recovery code', 'রিকভারি কোড', 'text', 'off') + field('newPassword', 'New password', 'নতুন পাসওয়ার্ড', 'password', 'new-password', new=True)
    body = (f'<section class="auth-page"><div class="wrap auth-grid auth-single"><div class="auth-card">{gamcha("gamcha-card")}<p class="eyebrow">{L("Account recovery", "অ্যাকাউন্ট পুনরুদ্ধার")}</p><h1>{L("Reset your <em>password</em>", "<em>পাসওয়ার্ড</em> রিসেট করুন")}</h1>'
            f'<p class="au-intro">{L("Use the recovery code you saved when you made your account.", "অ্যাকাউন্ট খোলার সময় যে রিকভারি কোড রেখেছিলেন, সেটি দিন।")}</p>{form("recover", rec_inputs, "Reset password", "পাসওয়ার্ড রিসেট করুন", icon)}{receipt}'
            f'<p class="au-switch"><a href="/login/" data-auth-switch>{L("Back to log in", "লগ ইনে ফিরুন")}</a> · {L("Lost your code?", "কোড হারিয়েছেন?")} <a href="/contact/">{L("Contact us", "যোগাযোগ করুন")}</a></p></div></div></section>')
    write('recover/index.html', 'recover', 'Reset password', 'পাসওয়ার্ড রিসেট', 'Reset your Banglar Rannaghor password with your recovery code.', body)
    pw = field('currentPassword', 'Current password', 'বর্তমান পাসওয়ার্ড', 'password', 'current-password') + field('newPassword', 'New password', 'নতুন পাসওয়ার্ড', 'password', 'new-password', new=True)
    side = [('overview', 'serves', 'Overview', 'সারসংক্ষেপ'), ('saved', 'save', 'Saved recipes', 'সেভ করা রেসিপি'), ('membership', 'star', 'Membership', 'মেম্বারশিপ'), ('profile', 'user', 'Profile', 'প্রোফাইল'), ('security', 'key', 'Password', 'পাসওয়ার্ড')]
    side_html = ''.join(f'<a href="#acct-{k}">{icon(ic)}{L(en, bn)}</a>' for k, ic, en, bn in side)
    stat = lambda k, ic, en, bn, val, href, cls: (f'<a class="stat {cls}" href="{href}"><span class="stat-icon">{icon(ic)}</span><span class="stat-label">{L(en, bn)}</span><strong class="stat-num" {k}>{val}</strong><span class="stat-go">{icon("arrow")}</span></a>')
    hero_extra = '<div class="acct-id" data-account-private hidden><span class="avatar avatar-xl" data-user-initial>·</span><div><strong data-profile-name></strong><span data-profile-email></span></div></div>'
    body = page_hero('Your <em>kitchen</em>', 'আপনার <em>রান্নাঘর</em>', '', '', [(None, 'My account', 'আমার অ্যাকাউন্ট')], ('My account', 'আমার অ্যাকাউন্ট'), ('user', 'Your<br>corner', 'আপনার<br>কোণ'),
                     extra=f'<p class="lede" data-account-greeting>{L("Checking your session…", "সেশন যাচাই করা হচ্ছে…")}</p>{hero_extra}') + f'''
<section class="section section-tight" data-account-dashboard><div class="wrap">
 <p role="status" class="sr-only" data-session-status></p><button class="btn btn-outline" type="button" data-session-retry hidden>{L('Try again', 'আবার চেষ্টা করুন')}</button>
 <div class="panel guest-panel" data-account-guest hidden><span class="panel-icon">{icon('user')}</span><h2>{L('Log in to see <em>your kitchen</em>', '<em>আপনার রান্নাঘর</em> দেখতে লগ ইন করুন')}</h2><p>{L('Your saved recipes, cooking progress, membership and settings live here.', 'সেভ করা রেসিপি, রান্নার অগ্রগতি, মেম্বারশিপ আর সেটিংস এখানে থাকে।')}</p><div class="actions"><a class="btn btn-primary" href="/login/?returnTo=%2Faccount%2F">{L('Log in', 'লগ ইন')}{icon('arrow')}</a><a class="btn btn-outline" href="/signup/">{L('Create an account', 'অ্যাকাউন্ট খুলুন')}</a></div></div>
 <div class="acct" data-account-private hidden>
  <aside class="acct-side"><nav class="acct-nav" {A('aria-label', 'Account sections', 'অ্যাকাউন্টের অংশ')}>{side_html}</nav></aside>
  <div class="acct-main">
   <section id="acct-overview" class="acct-stats" {A('aria-label', 'Overview', 'সারসংক্ষেপ')}>
    {stat('data-saved-total', 'save', 'Saved recipes', 'সেভ করা রেসিপি', '0', '/saved/', 'stat-sun')}
    {stat('data-progress-total', 'flame', 'Cooking in progress', 'চলমান রান্না', '0', '#acct-continue', 'stat-doi')}
    {stat('data-plan-name', 'star', 'Plan', 'প্ল্যান', L('Free', 'ফ্রি'), '#acct-membership', 'stat-sky')}
   </section>
   <section id="acct-continue" class="panel acct-panel" data-continue-panel hidden><div class="panel-head"><h2>{L('Continue <em>cooking</em>', 'রান্না <em>চালিয়ে যান</em>')}</h2></div><ul class="continue-list" data-continue-list></ul></section>
   <section id="acct-saved" class="panel acct-panel"><div class="panel-head"><h2>{L('Recently <em>saved</em>', 'সম্প্রতি <em>সেভ করা</em>')}</h2><a class="link-arrow" href="/saved/">{L('Recipe box', 'রেসিপির বাক্স')}{icon('arrow')}</a></div><div class="recipe-grid grid-3" data-account-saved></div></section>
   <section id="acct-membership" class="panel acct-panel"><div class="panel-head"><h2>{L('Your <em>plan</em>', 'আপনার <em>প্ল্যান</em>')}</h2></div><div data-membership-panel><p>{L('Loading…', 'লোড হচ্ছে…')}</p></div></section>
   <div class="acct-two">
    <section id="acct-profile" class="panel acct-panel"><div class="panel-head"><h2>{L('Profile', 'প্রোফাইল')}</h2></div><dl class="profile"><dt>{L('Name', 'নাম')}</dt><dd data-profile-name></dd><dt>{L('Email', 'ইমেইল')}</dt><dd data-profile-email></dd></dl>
     <form method="post" action="/api/logout" data-account-form="logout"><fieldset disabled><p data-feedback role="alert" tabindex="-1" hidden></p><button class="btn btn-outline btn-sm" type="submit">{icon('logout')}<span data-label>{L('Log out', 'লগ আউট')}</span></button></fieldset></form></section>
    <section id="acct-security" class="panel acct-panel"><div class="panel-head"><h2>{L('Change <em>password</em>', '<em>পাসওয়ার্ড</em> বদলান')}</h2></div>{form('password', pw, 'Update password', 'পাসওয়ার্ড আপডেট করুন', icon)}</section>
   </div>
  </div>
 </div>
</div></section>'''
    write('account/index.html', 'account', 'My account', 'আমার অ্যাকাউন্ট', 'Your Banglar Rannaghor account.', body)


def saved_and_404():
    write('saved/index.html', 'saved', 'Saved recipes', 'সেভ করা রেসিপি', 'Your saved Banglar Rannaghor recipes.',
          page_hero('Your recipe <em>box</em>', 'আপনার রেসিপির <em>বাক্স</em>', '', '', [(None, 'Saved', 'সেভ করা')], ('Saved recipes', 'সেভ করা রেসিপি'), ('save', 'Kept<br>for later', 'পরে<br>রাঁধার জন্য'),
                    extra=f'<p class="lede"><span data-save-scope>{L("Saved on this device.", "এই ডিভাইসে সেভ করা।")}</span> <a href="/signup/" data-signup-link class="auth-out">{L("Make a free account", "ফ্রি অ্যাকাউন্ট খুলুন")}</a> <span class="auth-out">{L("to keep them everywhere.", "সব ডিভাইসে রাখতে।")}</span></p>')
          + '<section class="section section-tight"><div class="wrap"><div class="recipe-grid" id="saved-grid"></div></div></section>')
    picks = [r for r in RECIPES if r['featured'] and r['img']][:4]
    write('404.html', 'error', 'Page not found', 'পাতা পাওয়া যায়নি', 'This page could not be found.',
          page_hero('This pot is <em>empty</em>', 'এই হাঁড়ি <em>খালি</em>', 'The page you wanted isn’t here. Try a search, or start with one of these.', 'যে পাতা খুঁজছিলেন সেটি এখানে নেই। সার্চ করুন, অথবা এগুলোর একটা দিয়ে শুরু করুন।', [(None, 'Not found', 'পাওয়া যায়নি')], ('Error 404', 'ত্রুটি ৪০৪'), ('pot', 'Nothing<br>cooking', 'কিছুই<br>রান্না নেই'),
                    extra=f'<form class="search-field search-lg hero-search" action="/recipes/" role="search"><label class="sr-only" for="lost-q">{L("Search recipes", "রেসিপি খুঁজুন")}</label>{icon("search")}<input id="lost-q" type="search" name="q" {A("placeholder", "Dish or ingredient", "খাবার বা উপকরণের নাম")}><button class="btn btn-primary">{L("Search", "খুঁজুন")}</button></form>')
          + f'<section class="section section-tight"><div class="wrap"><div class="recipe-grid">{"".join(card(r) for r in picks)}</div></div></section>')


def clean_old():
    keep = {r['slug'] for r in RECIPES}
    for d in (P / 'post').iterdir() if (P / 'post').exists() else []:
        if d.is_dir() and d.name not in keep: shutil.rmtree(d)
    for f in ('styles.css', 'inner.css', 'account.css', 'cookbook.css', 'account-ui.css', 'kitchen.css', 'app.js', 'content.js', 'archive-data.js'):
        (P / f).unlink(missing_ok=True)


# ------------------------------------------------------------------ fridge finder
def fridge():
    import fridge_build
    fridge_build.build()
    data = json.loads((P / 'fridge.js').read_text(encoding='utf-8').split('=', 1)[1].rstrip().rstrip(';'))
    n = len(data['recipes'])
    piles = [('ready', 'check', 'Ready to cook', 'রান্নার জন্য তৈরি', 'You have everything. Pick one and start.', 'সব আছে। একটা বেছে নিয়ে শুরু করুন।'),
             ('swap', 'swap', 'With one easy swap', 'একটা সহজ বদলে', 'One thing short, and we tell you what to use instead.', 'একটা জিনিস কম, তার বদলে কী দেবেন তা আমরা বলে দিই।'),
             ('one', 'cart', 'Missing just one thing', 'শুধু একটা জিনিস কম', 'One item to borrow from a neighbour or pick up.', 'একটা জিনিস পাশের বাসা থেকে চেয়ে নিন বা কিনে আনুন।'),
             ('shop', 'basket', 'A quick shop away', 'একটু বাজার করলেই', 'Two to four things to buy. Good for tomorrow.', 'দুই থেকে চারটা জিনিস কিনতে হবে। কালকের জন্য ভালো।')]
    how = ''.join(f'<article class="k-{k}"><span class="fr-pile-ic">{icon(ic)}</span><h3>{L(en, bn)}</h3><p>{L(de, db)}</p></article>' for k, ic, en, bn, de, db in piles)
    ing = data['ing']
    extra = {'masoor': ('Masoor dal', 'মসুর ডাল', 18), 'moong': ('Moong dal', 'মুগ ডাল', 15)}
    def name(c):
        if c in ing: return ing[c][0], ing[c][1], ing[c][3]
        return extra.get(c, (c, c, 0))
    order = sorted(data['swaps'], key=lambda c: -name(c)[2])

    def swap_card(c):
        en, bn, fen, fbn = data['swaps'][c]
        ne, nb, _ = name(c)
        short_en = re.sub(r'\s*\(.*?\)', '', ne).split(' / ')[0]
        short_bn = re.sub(r'\s*\(.*?\)', '', nb).split(' / ')[0]
        ic = {'greenchili':'chili','cilantro':'leaf','yogurt':'milk','ghee':'milk','lemon':'leaf','flour':'wheat','milk':'milk','tomato':'leaf','rice':'rice','aromarice':'rice','beef':'steak','mutton':'steak','fish':'fish','paneer':'milk','mint':'leaf','cream':'milk','milkpowder':'milk','condensed':'milk','coconutmilk':'milk','cheese':'milk','atta':'wheat','besan':'wheat','riceflour':'wheat','cornflour':'wheat','breadcrumbs':'bread'}.get(c, 'basket')
        return (f'<article class="swap-card" data-swap-text="{E((ne + " " + nb + " " + en + " " + bn + " " + fen + " " + fbn).lower())}"><p class="swap-no">{icon(ic)}{L(f"No {E(short_en.lower())}?", f"{short_bn} নেই?")}</p>'
                f'<p class="swap-use">{L(E(en), E(bn))}</p><p class="swap-for"><b>{L("Works for", "যেখানে চলে")}:</b> {L(E(fen), E(fbn))}</p></article>')
    top, rest = order[:9], order[9:]
    faq = [(('Do I have to tick every spice?', 'সব মসলা কি টিক দিতে হবে?'), ('No. Leave “I have the usual spices” switched on and we assume turmeric, chili powder, cumin, coriander, garam masala and whole spices. Switch it off to tick spices one by one.', 'না। “সাধারণ মসলা আছে” চালু রাখলে আমরা ধরে নিই হলুদ, মরিচ, জিরা, ধনে, গরম মসলা আর গোটা মসলা আছে। আলাদা করে টিক দিতে চাইলে এটি বন্ধ করুন।')),
           (('Why are onion, garlic, ginger, chilies and rice already ticked?', 'পেঁয়াজ, রসুন, আদা, মরিচ আর চাল আগে থেকেই টিক কেন?'), ('Almost every Bangladeshi kitchen has them. Untick anything you’ve run out of and the list updates straight away.', 'প্রায় সব বাঙালি রান্নাঘরে এগুলো থাকে। যা ফুরিয়ে গেছে তার টিক তুলে দিন, তালিকা সাথে সাথে বদলে যাবে।')),
           (('What counts as a small extra?', 'কোনগুলো ছোটখাটো জিনিস ধরা হয়?'), ('Tomato, lemon, fresh coriander, mint, curry leaves and spring onion. A recipe isn’t marked as missing something just because of these.', 'টমেটো, লেবু, ধনেপাতা, পুদিনা, কারি পাতা আর পেঁয়াজকলি। শুধু এগুলোর জন্য কোনো রেসিপিকে “কম আছে” ধরা হয় না।')),
           (('Can I share my list?', 'আমার তালিকা কি শেয়ার করা যাবে?'), ('Yes. The page address keeps what you ticked, so “Share” sends your exact list. We also remember it on this device for next time.', 'হ্যাঁ। পাতার ঠিকানায় আপনার টিক দেওয়া জিনিসগুলো থাকে, তাই “শেয়ার” করলে হুবহু তালিকাটাই যায়। পরের বারের জন্য এই ডিভাইসেও মনে রাখি।'))]
    faq_html = ''.join(f'<details class="faq" name="faq"><summary>{L(*q)}<span class="faq-ic">{icon("chev")}</span></summary><p>{L(*a)}</p></details>' for q, a in faq)
    body = page_hero('What’s in your <em>fridge?</em>', 'ফ্রিজে <em>কী আছে?</em>',
                     'Tick what you have. We’ll show what you can cook tonight, what needs one easy swap, and what’s a quick shop away.',
                     'যা আছে টিক দিন। আজ রাতে কী রাঁধতে পারবেন, কোনটায় একটা সহজ বদল লাগবে, আর কোনটার জন্য একটু বাজার করতে হবে, দেখিয়ে দেব।',
                     [(None, 'Fridge finder', 'ফ্রিজ থেকে রান্না')], ('Cook with what you have', 'যা আছে তা দিয়েই রান্না'), ('fridge', f'{n} recipes', f'{num(n)}টি রেসিপি')) + f'''
<section class="section section-tight"><div class="wrap fr-tool" data-fridge>
 <aside class="fr-panel" {A('aria-label', 'Your ingredients', 'আপনার উপকরণ')}>
  <div class="fr-step"><span class="fr-num" aria-hidden="true">{L('1', '১')}</span><h2>{L('What are you cooking?', 'কোন বেলার রান্না?')}</h2></div>
  <div class="fr-meals" role="group" {A('aria-label', 'Meal', 'বেলা')} data-fr-meals></div>
  <div class="fr-step"><span class="fr-num" aria-hidden="true">{L('2', '২')}</span><h2>{L('What do you have?', 'ঘরে কী আছে?')}</h2></div>
  <p class="fr-hint">{L('Onion, garlic, ginger, green chilies and rice are ticked to start. Untick anything you’re out of.', 'পেঁয়াজ, রসুন, আদা, কাঁচা মরিচ আর চাল আগে থেকেই টিক দেওয়া। যা নেই তার টিক তুলে দিন।')}</p>
  <label class="fr-switch"><input type="checkbox" id="fr-spices" checked><span class="fr-track" aria-hidden="true"></span><span>{L('I have the usual spices', 'সাধারণ মসলা আছে')}<small>{L('Turmeric, chili, cumin, coriander, garam masala, whole spices', 'হলুদ, মরিচ, জিরা, ধনে, গরম মসলা, গোটা মসলা')}</small></span></label>
  <div class="search-field fr-search">{icon('search')}<label class="sr-only" for="fr-q">{L('Find an ingredient', 'উপকরণ খুঁজুন')}</label><input type="search" id="fr-q" {A('placeholder', 'Find an ingredient, e.g. paneer', 'উপকরণ খুঁজুন, যেমন পনির')} autocomplete="off"></div>
  <div data-fr-groups></div>
  <div class="fr-panel-foot"><span class="fr-picked" data-fr-picked></span><button type="button" data-fr-reset>{icon('refresh')}{L('Start over', 'আবার শুরু')}</button></div>
 </aside>
 <div class="fr-results" id="fr-results">
  <div class="fr-bar"><h2 id="fr-count" tabindex="-1" aria-live="polite">{L('Tick a main ingredient', 'একটা প্রধান উপকরণ টিক দিন')}</h2>
   <div class="fr-tools"><div class="fr-seg" role="group" {A('aria-label', 'Sort', 'সাজান')}><button type="button" data-fr-sort="best" aria-pressed="true">{icon('sparkle')}{L('Best match', 'সবচেয়ে মানানসই')}</button><button type="button" data-fr-sort="quick" aria-pressed="false">{icon('timer')}{L('Quickest', 'কম সময়ের')}</button></div>
   <button type="button" class="btn btn-outline btn-sm fr-share" data-fr-share {A('aria-label', 'Share my list', 'আমার তালিকা শেয়ার করুন')}>{icon('share')}<span>{L('Share', 'শেয়ার')}</span></button></div></div>
  <div class="fr-basket" data-fr-basket hidden></div>
  <div data-fr-out><noscript><p class="fr-empty">{L('The fridge finder needs JavaScript. You can still <a href="/recipes/">browse every recipe</a>.', 'ফ্রিজ থেকে রান্নার জন্য জাভাস্ক্রিপ্ট লাগবে। চাইলে <a href="/recipes/">সব রেসিপি দেখুন</a>।')}</p></noscript></div>
 </div>
 <a class="btn btn-primary fr-jump" href="#fr-results" data-fr-jump>{icon('fridge')}<span data-fr-jump-label>{L('See recipes', 'রেসিপি দেখুন')}</span></a>
</div></section>
<section class="section band band-paper2 scallop" aria-labelledby="fr-how-title"><div class="wrap">
 <div class="section-head"><div><p class="eyebrow">{L('How it sorts', 'কীভাবে সাজায়')}</p><h2 id="fr-how-title">{L('Four piles, so you know <em>what’s next</em>', 'চার ভাগে, যাতে বোঝেন <em>এরপর কী</em>')}</h2></div><p>{L(f'Every one of our {n} recipes is tagged with what it needs. Tick your kitchen and each recipe lands in one of these.', f'আমাদের {num(n)}টি রেসিপির প্রতিটিতে কী লাগে তা চিহ্নিত করা আছে। আপনার রান্নাঘরে কী আছে টিক দিলে প্রতিটি রেসিপি এর একটায় পড়ে।')}</p></div>
 <div class="fr-how">{how}</div>
</div></section>
<section class="section" aria-labelledby="swaps-title" data-swaps><div class="wrap">
 <div class="section-head swaps-head"><div class="swaps-title"><p class="eyebrow">{L('Smart swaps', 'বুদ্ধির বদল')}</p><h2 id="swaps-title">{L('Out of something? <em>Use this.</em>', 'কিছু ফুরিয়ে গেছে? <em>এটা দিন।</em>')}</h2><p>{L('Tested stand-ins from our kitchen, and where they work. The finder uses these to fill the “one easy swap” pile.', 'আমাদের রান্নাঘরে পরীক্ষা করা বিকল্প, আর কোথায় চলে। “একটা সহজ বদলে” ভাগটা এগুলো দিয়েই ভরে।')}</p></div>
  <div class="search-field swap-search" role="search">{icon('search')}<label class="sr-only" for="swap-q">{L('Search swaps', 'বিকল্প খুঁজুন')}</label><input type="search" id="swap-q" {A('placeholder', 'Search an alternative, e.g. ghee', 'বিকল্প খুঁজুন, যেমন ঘি')} autocomplete="off"><button type="button" class="swap-clear" data-swap-clear hidden {A('aria-label', 'Clear search', 'খোঁজা মুছুন')}>{icon('close')}</button></div></div>
 <div class="swaps">{''.join(swap_card(c) for c in top)}</div>
 <div class="swaps swaps-more" id="swaps-more" hidden>{''.join(swap_card(c) for c in rest)}</div>
 <p class="swaps-empty" data-swaps-empty hidden>{icon('search')}<span>{L('No swap matches that yet. Try another ingredient.', 'এই নামে কোনো বিকল্প নেই। অন্য উপকরণ লিখে দেখুন।')}</span></p>
 <div class="swaps-all"><button type="button" class="btn btn-outline" data-swaps-toggle aria-expanded="false" aria-controls="swaps-more"><span data-swaps-label>{L(f'All {len(order)} swaps', f'সব {num(len(order))}টি বদল')}</span>{icon('chev')}</button></div>
</div></section>
<section class="section band band-paper2 scallop"><div class="wrap faq-wrap"><div class="section-head stack"><h2>{L('Good <em>questions</em>', 'ভালো <em>প্রশ্ন</em>')}</h2><p>{L('Can’t find a dish you love? <a href="/recipes/">Browse every recipe</a>.', 'পছন্দের খাবার পাচ্ছেন না? <a href="/recipes/">সব রেসিপি দেখুন</a>।')}</p></div><div class="faqs">{faq_html}</div></div></section>
<script src="/fridge.js?v={V}"></script>'''
    write('fridge/index.html', 'fridge', 'What can I cook with what I have?', 'যা আছে তা দিয়ে কী রাঁধব?', f'Tick what’s in your fridge and cupboard and find which of our {n} Bangladeshi home recipes you can cook tonight.', body)


if __name__ == '__main__':
    clean_old(); write_data(); home(); recipes_index()
    for r in RECIPES: recipe_page(r)
    heritage(); guides(); about(); membership(); fridge(); contact(); legal(); accounts(); saved_and_404()
    print('built', len(PAGES), 'pages,', COUNT, 'recipes')
