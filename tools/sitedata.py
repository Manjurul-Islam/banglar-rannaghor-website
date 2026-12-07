# coding: utf-8
"""Single source of truth for the independent site: every recipe, image and guide is local."""
import json, re
from pathlib import Path

P = Path(__file__).resolve().parents[1]
DATA = P / 'tools' / 'data'


def _js(path):
    return json.loads(path.read_text(encoding='utf-8').split('=', 1)[1].strip().rstrip(';'))


CATEGORIES = [  # (key, label, icon)
    ('Rice', 'Rice & biryani', 'rice'), ('Fish', 'Fish & seafood', 'fish'), ('Chicken', 'Chicken', 'chicken'),
    ('Meat', 'Beef & mutton', 'steak'), ('Dal & Vegetables', 'Dal & vegetables', 'dal'), ('Eggs', 'Eggs', 'egg'),
    ('Snacks', 'Snacks & street food', 'snack'), ('Bread', 'Breads', 'bread'), ('Sweets', 'Sweets & drinks', 'sweet'),
]
from titlecase import titlecase
CATEGORIES = [(k, titlecase(v), i) for k, v, i in CATEGORIES]
LABEL = {k: v for k, v, _ in CATEGORIES}

RULES = [  # first match wins; checked against the title, then the ingredient list
    ('Sweets', r'\b(lassi|borhani|sharbat|shorbot|tea(?! time)|chai|coffee|juice|smoothie|lemonade|mojito|milkshake|faluda|drink)\b'),
    ('Sweets', r'\b(mishti|misti|doi|kheer|payesh|halwa|halua|pitha|pudding|custard|cake|jilapi|jalebi|rasmalai|roshogolla|rasgulla|gulab|sandesh|shemai|semai|firni|dessert|sweet(?! and sour)|ladoo|laddu|barfi|malabi|ghevar|shahi tukra|chomchom|kulfi|ice cream|cookie|biscuit|brownie|flan|donuts?|bomboloni|french toast|cheesecake|sweets|balushai|balushahi|chom chom)\b'),
    ('Rice', r'\b(biryani|biriyani|polao|pulao|pilaf|tehari|khichuri|khichdi|akhni|kacchi|kachchi|fried rice|jollof|kabsa|rice)\b'),
    ('Fish', r'\b(fish|mach|maach|macher|ilish|hilsa|rui|rohu|pabda|koi|shrimp|prawn|chingri|salmon|tilapia|pomfret|shutki|loitta|tuna|crab|squid|keski|bhetki|mrigel|seafood|basa|fillet)\b'),
    ('Eggs', r'^(?!.*\b(chicken|murgi|beef|mutton|lamb|fish|shrimp|prawn)\b).*\b(egg|eggs|dim|dimer|deem|omelette|omelet|shakshuka)\b'),  # title only
    ('Chicken', r'\b(chicken|murgi|murgir|morog|tandoori|tikka|rezala|korma)\b'),
    ('Meat', r'\b(beef|gorur|mutton|lamb|khasi|goat|meat|mangsho|kala bhuna|haleem|nihari|kebab|kabab|keema|qeema|mezbani|paya|liver|kolija)\b'),
    ('Bread', r'\b(naan|paratha|porota|roti|ruti|luchi|puri|poori|bakarkhani|bread|chapati|kulcha|gozleme|pie|wrap)\b'),
    ('Dal & Vegetables', r'\b(dal|daal|lentil|bhorta|vorta|shaak|sabji|sobji|aloor|alur)\b'),
    ('Eggs', r'\b(egg|eggs|dim|deem|omelette|omelet|shakshuka)\b'),
    ('Snacks', r'\b(chop|pakora|piyaju|singara|samosa|chaat|fuchka|puchka|jhalmuri|chotpoti|bhaji|bhajis|bhajji|roll|cutlet|nugget|fries|pakoda|snack|dumpling|momo|noodles?|chow mein|pasta|sandwich|burger|pizza|tacos|wings|patties|soup|salad|toast)\b'),
    ('Dal & Vegetables', r'\b(dal|daal|lentil|bhorta|vorta|shaak|shak|sabji|sobji|vegetables?|veg|aloo|alu|begun|eggplant|potato|cauliflower|cabbage|pumpkin|lau|gourd|okra|dherosh|spinach|beans|chana|chickpea|mushroom|tofu|paneer|jackfruit|kanchkola|plantain|labra|niramish|curry)\b'),
]


def categorize(title, ingredients):
    t = title.lower()
    for key, rx in RULES:
        if re.search(rx, t):
            return key
    blob = ' '.join(ingredients).lower()
    for key, rx in RULES[3:]:
        if not rx.startswith('^') and re.search(rx, blob):
            return key
    return 'Snacks'


STOP = set('a an and or of the to with for in into on cup cups tbsp tsp tablespoon tablespoons teaspoon teaspoons g kg ml l gram grams piece pieces pinch to taste chopped sliced finely minced fresh large small medium whole optional as needed about little some more required paste powder'.split())


def terms(title, ingredients):
    words = []
    for w in re.findall(r'[^\W\d_]{3,}', ' '.join(ingredients).lower()):
        if w not in STOP and w not in words:
            words.append(w)
    return ' '.join(words[:36])


KEEP_CAPS = {w.lower(): w for w in """Bangladeshi Bengali Bengal Bangla Thai Hyderabadi Dhaka Dhakar Chinese Mughlai Mughal Pakistani Afghani Afghanistan
 Kolkata Sylheti Sylhet Asian Indian Delhi Karachi Turkish Umm Ali Amritsari Italian Bombay Greek Mexican Lahori Nando's Dubai
 Saoji Punjabi Hakka Changezi Nawabi Nizami Ramadan Eid Korean Mamar Dak Bungalow's Kabuli Sunday Manchurian Chittagong Chattogram
 Barishal Rajshahi Khulna Noakhali Old Puran South North East Persian Arabian Arabic Lebanese Moroccan Kashmiri Goan Japanese Korean
 Vietnamese Malaysian Indonesian French Spanish Hawaiian American British Iftar""".split()}
CONTEXT = {'old': 'dhaka', 'puran': 'dhakar', 'south': 'asian', 'north': 'indian', 'east': None}


def sentence(title):
    """Sentence case for titles: first word (and the first word after a colon or dash) capitalised,
    proper nouns, cuisines, festivals and acronyms kept, everything else lower case."""
    t = re.sub(r'\s+I\s+', ' · ', title)
    tokens = re.split(r"(\s+|[:–—]\s*|\s-\s|\(|\)|/|·)", t)
    out, start = [], True
    words = [x for x in tokens]
    for i, tok in enumerate(words):
        if not tok or not re.search(r'[A-Za-z]', tok):
            out.append(tok)
            if tok and (re.search(r'[:–—·]', tok) or tok.strip() == '-'):
                start = True
            continue
        parts = tok.split('-')
        fixed = []
        for k, w in enumerate(parts):
            core = re.sub(r"[^A-Za-z'’]", '', w)
            low = core.lower().replace('’', "'")
            nxt = next((re.sub(r"[^A-Za-z']", '', x).lower() for x in words[i + 1:] if re.search(r'[A-Za-z]', x)), '')
            if core.isupper() and len(core) > 1:
                fixed.append(w)                                   # BBQ, BTS
            elif low in KEEP_CAPS and (low not in CONTEXT or CONTEXT[low] is None and k == 0 or CONTEXT.get(low) == nxt):
                fixed.append(w[:1].upper() + w[1:])
            elif start and k == 0:
                fixed.append(w[:1].upper() + w[1:].lower())
            else:
                fixed.append(w.lower())
        out.append('-'.join(fixed))
        start = False
    return re.sub(r'\s+([,!?.)])', r'\1', ''.join(out)).replace(' :', ':').strip()


def clean_title(t):
    t = re.sub(r'\s*\|\s*Banglar Rannaghor\s*$', '', t, flags=re.I)
    t = re.sub(r'\s+(?:[Bb]y|[Ww]ith) Banglar Rannaghor', '', t)
    return re.sub(r'\s{2,}', ' ', t).strip(' -|/')


def humanize(iso):
    m = re.fullmatch(r'P(?:T)?(?:(\d+)H)?(?:(\d+)M)?', iso or '')
    if not m or not any(m.groups()):
        return iso or ''
    h, mi = int(m[1] or 0), int(m[2] or 0)
    return ' '.join(x for x in (f'{h} hr' if h else '', f'{mi} min' if mi else '') if x)


def load():
    curated = _js(P / 'tools' / 'data' / 'recipes.source.js') if (DATA / 'recipes.source.js').exists() else _js(P / 'recipes.js')
    content = json.loads((DATA / 'content.source.json').read_text(encoding='utf-8'))
    imap = json.loads((P / 'tools' / 'image-map.json').read_text()) if (P / 'tools' / 'image-map.json').exists() else {}
    out, seen_slug, seen_title = [], set(), set()
    curated_cat = {'Fish': 'Fish', 'Rice': 'Rice', 'Chicken': 'Chicken', 'Sweets': 'Sweets', 'Bread': 'Bread', 'Dal & Vegetables': 'Dal & Vegetables'}
    for r in curated:
        slug = r['url'].rstrip('/').rsplit('/', 1)[-1]
        d = content['recipes'].get(slug, {})
        out.append(dict(id=r['id'], slug=slug, title=r['title'], bn=r.get('bn', ''), cat=curated_cat.get(r['cat'], r['cat']),
                        img='/' + r['img'].lstrip('/'), time=r.get('time', ''), featured=True, d=d))
        seen_slug.add(slug); seen_title.add(r['title'].lower())
    arch = json.loads((P / 'tools' / 'archive-content.json').read_text(encoding='utf-8'))
    for slug, row in sorted(arch.items()):
        if row['status'] != 'local' or slug in seen_slug:
            continue
        r, d = row['r'], row['d']
        title = clean_title(r['title'])
        if title.lower() in seen_title:
            continue
        img = imap.get(r.get('img', ''), '')
        out.append(dict(id=slug, slug=slug, title=title, bn='', cat=categorize(title, d.get('ingredients', [])), img=img,
                        time=humanize(r.get('time', '')), featured=False, d=d))
        seen_slug.add(slug); seen_title.add(title.lower())
    bt = json.loads((DATA / 'titles.bn.json').read_text(encoding='utf-8')) if (DATA / 'titles.bn.json').exists() else {}
    for x in out:
        x['bt'] = bt.get(x['id']) or x['bn'] or x['title']
        x['title'] = re.sub(r'\s+', ' ', re.sub(r'\s*[\u0980-\u09ff][\u0980-\u09ff\s]*', ' ', x['title'])).replace(' / /', ' /').strip(' /|-')
        x['title'] = titlecase(sentence(re.sub(r'(\d)\s+-\s+(?=[A-Za-z])', r'\1-', x['title'])))
        x['terms'] = terms(x['title'], x['d'].get('ingredients', [])) + ' ' + x['bt']
        y = x['d'].get('yield', '')
        x['yield'] = ', '.join(y) if isinstance(y, list) else (y or '')
    from recipe_meta import enrich
    return enrich(out), content['guides']