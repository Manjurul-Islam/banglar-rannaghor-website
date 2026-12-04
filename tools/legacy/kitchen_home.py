# coding: utf-8
"""Haat & Handi homepage: markup only. Behaviour lives in site.js (ids/data-attrs kept stable)."""

DISHES = [('ভাত', 'bn'), ('Bhorta', 'en'), ('ডাল', 'bn'), ('Doi Mach', 'en'), ('মিষ্টি দই', 'bn'), ('Sylheti Akhni', 'en'),
          ('পিঠা', 'bn'), ('Khichuri', 'en'), ('হালিম', 'bn'), ('Puran Dhakar Tehari', 'en'), ('শাক', 'bn'), ('Ilish', 'en')]
BN = ' lang="bn"'

PLATES = [('All', 'All picks', 'brand', 'p-turmeric'), ('Rice', 'Rice', 'rice', 'p-doi'), ('Fish', 'Fish & seafood', 'fish', 'p-sky'),
          ('Dal & Vegetables', 'Dal & veg', 'dal', 'p-leaf'), ('Chicken', 'Chicken', 'chicken', 'p-clay'), ('Sweets', 'Sweets', 'sweet', 'p-doi')]

TRY = [('dal', 'dal'), ('chicken', 'chicken'), ('fish', 'fish'), ('egg', 'egg'), ('mishti doi', 'mishti doi'), ('khichuri', 'khichuri')]

HANDI = '''<svg class="handi-art" viewBox="0 0 220 220" aria-hidden="true">
<g class="handi-steam" fill="none" stroke="currentColor" stroke-width="5" stroke-linecap="round"><path d="M84 52c-12-10 8-18-2-32"/><path d="M110 46c-12-12 10-20 0-36"/><path d="M136 52c-12-10 8-18-2-32"/></g>
<g class="handi-pot"><ellipse cx="110" cy="80" rx="62" ry="12" fill="#2a1a12"/><path d="M58 82c-28 18-36 54-20 82 14 26 44 38 72 38s58-12 72-38c16-28 8-64-20-82z" fill="#d13b24" stroke="#2a1a12" stroke-width="5" stroke-linejoin="round"/>
<path d="M44 128c40 14 92 14 132 0" fill="none" stroke="#f4b43a" stroke-width="9" stroke-linecap="round"/><path d="M48 146c38 12 86 12 124 0" fill="none" stroke="#2a1a12" stroke-width="3" stroke-dasharray="2 9" stroke-linecap="round"/>
<path d="M50 80h120" stroke="#2a1a12" stroke-width="10" stroke-linecap="round"/><path d="M80 70c6-16 54-16 60 0" fill="#f4b43a" stroke="#2a1a12" stroke-width="5"/><circle cx="110" cy="56" r="7" fill="#2a1a12"/></g>
</svg>'''


def sticker(text, cls=''):
    return f'<span class="sticker {cls}" aria-hidden="true"><span>{text}</span></span>'


def home_html(icon):
    e_icon = icon
    marquee_items = ''.join('<li' + (BN if lang == 'bn' else '') + f'>{name}</li>' for name, lang in DISHES)
    plates = ''.join(f'<button type="button" class="plate {c}" data-cat="{cat.replace("&", "&amp;")}" aria-pressed="{str(cat == "All").lower()}"><span class="plate-disc"><svg class="dish" aria-hidden="true"><use href="#i-{i}"/></svg></span><span class="plate-name">{label.replace("&", "&amp;")}</span></button>' for cat, label, i, c in PLATES)
    tries = ''.join(f'<a href="/recipes/?q={q.replace(" ", "+")}">{label}</a>' for q, label in TRY)
    return f'''
<section class="k-hero wrap" aria-labelledby="home-title">
 <div class="k-hero-copy">
  <p class="k-kicker"><span lang="bn">বাংলার রান্নাঘর</span> · Family recipes</p>
  <h1 id="home-title">Bhaat, dal <span class="amp">&amp;</span> <em>everything</em> in&nbsp;between.</h1>
  <p class="k-lede">Bangladeshi home cooking for weeknights, iftar and Eid. Every recipe is cooked a few times in our kitchen before it reaches yours.</p>
  <form class="search k-search" id="recipe-search" method="get" action="/recipes/" role="search"><label class="sr-only" for="query">Search recipes</label>{e_icon('search')}<input id="query" name="q" type="search" placeholder="Dish or ingredient" autocomplete="off"><button class="btn primary" type="submit">Find recipes</button></form>
  <p class="k-try"><span>Try</span>{tries}</p>
 </div>
 <figure class="k-hero-figure">
  <div class="arch arch-back" aria-hidden="true"></div>
  <a class="arch arch-photo" href="/post/mishti-doi-recipe-the-perfect-bengali-sweet-yogurt/" aria-label="Open the Mishti Doi recipe"><img src="/assets/doi.webp" alt="Mishti doi setting in a terracotta pot, lid lifted" width="1080" height="1080" fetchpriority="high"></a>
  {sticker('Tested<br>at home', 's-turmeric s-hero')}
  <figcaption class="k-note"><small>On the stove this week</small><a href="/post/mishti-doi-recipe-the-perfect-bengali-sweet-yogurt/"><strong>Mishti Doi</strong> <span lang="bn">মিষ্টি দই</span></a><span class="k-note-meta">Sweet yogurt set in a clay pot</span></figcaption>
 </figure>
</section>

<div class="marquee" aria-label="Dishes we cook"><div class="gamcha" aria-hidden="true"></div><div class="marquee-track"><ul>{marquee_items}</ul><ul aria-hidden="true">{marquee_items}</ul></div><div class="gamcha" aria-hidden="true"></div></div>

<section class="k-plates" id="recipes" aria-labelledby="recipes-title"><div class="wrap">
 <div class="k-head"><h2 id="recipes-title" tabindex="-1">Pick a <em>plate</em></h2><p>Tap a plate to fill the table below.</p></div>
 <div class="plates" role="group" aria-label="Recipe categories">{plates}</div>
 <div class="recipe-bar"><h3 id="result-heading">Recipe picks</h3><button type="button" class="btn outline" id="clear" hidden>Clear</button><a id="archive-link" class="text-link" href="/recipes/">All recipes {e_icon('arrow')}</a></div>
 <p class="sr-only" id="result-status" role="status"></p>
 <div id="recipe-grid" class="recipe-grid"></div>
 <noscript><p><a href="/recipes/">Browse all recipes</a></p></noscript>
 <div class="more-row"><button type="button" id="more" class="btn outline" hidden>More recipes</button></div>
</div></section>

<section class="k-handi scallop-top" aria-labelledby="handi-title"><div class="wrap k-handi-grid">
 <div class="k-handi-copy">
  <h2 id="handi-title">Can’t choose? <em>Spin the handi.</em></h2>
  <p>We’ll pull one dish from the pot. Don’t like it? Spin again.</p>
  <button type="button" class="btn primary k-spin" data-spin>{e_icon('spark')} Spin the handi</button>
 </div>
 <button type="button" class="handi-button" data-spin aria-label="Spin the handi for a random recipe">{HANDI}</button>
 <div class="k-pick" data-pick aria-live="polite"><p class="k-pick-empty">Your dish will land here.</p></div>
</div></section>

<section class="k-table scallop-top" id="bangladeshi-kitchen" aria-labelledby="table-title"><div class="wrap k-table-grid">
 <figure class="k-table-figure"><div class="arch arch-photo"><img src="/assets/table.webp" width="1200" height="1200" loading="lazy" alt="A home meal tray: rice, bhorta and curries"></div>{sticker('Bhorta<br>day!', 's-doi s-table')}</figure>
 <div class="k-table-copy">
  <div class="k-big-bn" lang="bn" aria-hidden="true">বাংলার টেবিল</div>
  <h2 id="table-title">At the <em>Bangladeshi</em> table</h2>
  <p>Bhorta and dal on ordinary days. Sylheti akhni when the whole family turns up. Start with a dish you know, then try one from another district.</p>
  <ul class="k-chip-row"><li><a href="/post/sylheti-akhni/">Sylheti Akhni</a></li><li><a href="/post/palong-shaak-dal-recipe/">Palong Shaak Dal</a></li><li><a href="/post/mishti-doi-recipe-the-perfect-bengali-sweet-yogurt/">Mishti Doi</a></li></ul>
  <a class="btn light" href="/bangladeshi-kitchen/">Explore the kitchen {e_icon('arrow')}</a>
 </div>
</div></section>

<section class="k-notebook wrap" id="guides" aria-labelledby="guides-title">
 <div class="k-head"><h2 id="guides-title">From the <em>kitchen notebook</em></h2><p>Short, practical pages to keep open while you cook.</p></div>
 <div class="k-cards">
  <a class="index-card c-turmeric" href="/kitchen-guides/spices/"><span class="card-tab">Pantry</span><svg class="dish" aria-hidden="true"><use href="#i-dal"/></svg><strong>Spice Glossary</strong><small>Panch phoron, kalijeera, tejpata and the rest of the masala box.</small><span class="card-go">{e_icon('arrow')}</span></a>
  <a class="index-card c-doi" href="/kitchen-guides/techniques/"><span class="card-tab">Tips</span><svg class="dish" aria-hidden="true"><use href="#i-brand"/></svg><strong>Kitchen Hacks</strong><small>Fluffy rice, quicker ginger-garlic paste, smoother mustard paste.</small><span class="card-go">{e_icon('arrow')}</span></a>
  <a class="index-card c-paper" href="/kitchen-guides/meal-plan/"><span class="card-tab">Plan</span><svg class="dish" aria-hidden="true"><use href="#i-rice"/></svg><strong>Weekly Meal Plan</strong><small>Seven days of meals, with leftovers that carry over.</small><span class="card-go">{e_icon('arrow')}</span></a>
  <a class="polaroid" href="/about/"><img src="/assets/family.webp" loading="lazy" width="600" height="750" alt="Fardeen and his mother holding a bowl of food"><span>Meet the cooks {e_icon('arrow')}</span></a>
 </div>
</section>

<section class="k-members scallop-top" aria-labelledby="members-title"><div class="wrap k-members-grid">
 <div class="k-members-copy">
  <h2 id="members-title">Pull up a chair <em>in our kitchen</em></h2>
  <p>Recipes on this site are free. Membership adds full-length videos, test-kitchen notes and a say in what we cook next.</p>
  <div class="k-members-actions"><a class="btn light" href="/membership/">Compare plans {e_icon('arrow')}</a><a class="text-link" href="/signup/">Or make a free recipe account</a></div>
 </div>
 <div class="tickets">
  <a class="ticket" href="/membership/"><span class="ticket-name">Bondhu</span><span class="ticket-price">CA$4.99<small>/month</small></span><span class="ticket-perk">Full-length videos · test-kitchen notes · Ask BR</span></a>
  <a class="ticket ticket-hot" href="/membership/">{sticker('Most<br>loved', 's-turmeric s-ticket')}<span class="ticket-name">Poribar</span><span class="ticket-price">CA$49.99<small>/year</small></span><span class="ticket-perk">Everything in Bondhu · seasonal PDF collections · vote on the menu</span></a>
 </div>
</div></section>
'''


FOOTER_TOP = '<div class="footer-wordmark" lang="bn" aria-hidden="true">বাংলার রান্নাঘর</div>'