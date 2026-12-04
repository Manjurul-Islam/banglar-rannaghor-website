#!/usr/bin/env python3
"""Import ten public Recipe JSON-LD records and an archive from the sitemap CSV.

Guide copy is an editorial condensation of each guide's linked page. Recheck
those pages before editing the copy. Archive titles are generated from slugs,
not scraped post titles; archive entries are external links, not local recipes.
"""

import argparse
import csv
import json
import re
from concurrent.futures import ThreadPoolExecutor
from html import unescape
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import unquote, urlsplit
from urllib.request import Request, urlopen

ROOT = Path(__file__).resolve().parents[1]
BASE = 'https://www.banglarrannaghor.com'
POST_SITEMAP = BASE + '/blog-posts-sitemap.xml'
GUIDE_POSTS = {'bangladeshi-recipes', '17-incredibly-useful-cooking-tips-and-tricks'}
# These two Recipe nodes omit a description. Summaries use the same page's
# BlogPosting description, which is cut off mid-sentence in the source JSON-LD.
DESCRIPTION_SUMMARIES = {
    'desi-style-mutton-marag-with-shada-polao': 'Tender mutton in a gently spiced broth enriched with cashews, pistachios and milk, served with shada polao.',
    'roghni-naan-recipe-soft-pakistani-sesame-naan': 'Soft Pakistani flatbread with a golden sesame topping.',
}


def guide(title, path, *sections):
    return {'title': title, 'sections': [
        {'heading': heading, 'paragraphs': list(paragraphs)}
        for heading, *paragraphs in sections
    ], 'url': BASE + path}


GUIDES = {
    'heritage': guide('Authentic Bangladeshi Recipes', '/post/bangladeshi-recipes',
        ('Around the rice table',
         'The guide describes a meal built around rice: start with something bitter or a bhorta, follow with dal and vegetables, then serve fish or meat.',
         'For everyday bhorta, the guide points to mashed vegetables, fish or lentils with green chilli, onion and a little raw oil.'),
        ('From rivers to coast',
         'Explore rui and pabda from the rivers, ilish in season, and dried fish such as shutki along the coast.'),
        ('Regional dishes',
         'Look to Old Dhaka for tehari, haleem, bakarkhani and rezala, Chattogram for mezbani beef, Sylhet for akhni, and Cumilla for rasmalai.'),
        ('What to cook',
         'Browse the original for bhorta, dal, bhaji, fish and meat; polao, biryani and khichuri; street snacks, winter pitha and mishti.')),
    'kitchen-hacks': guide('Kitchen Hacks', '/test-kitchen',
        ('Rice, polao and biryani',
         'Rinse the rice until the water clears. For biryani or polao, soak basmati for 20–30 minutes and drain it well. Let cooked rice sit covered off the heat for 5–10 minutes before fluffing.'),
        ('Ginger and garlic',
         'Scrape ginger with the edge of a teaspoon or grate it straight from the freezer. Freeze extra ginger-garlic paste in an ice cube tray for use in portions.'),
        ('Spices and phoron',
         'Toast whole spices in a dry pan until fragrant, then let them cool before grinding. For phoron, let the seeds sizzle briefly in hot oil. If a masala catches in the pan, stir in a little water instead of more oil.'),
        ('Mustard paste',
         'Soak the seeds, then grind in short bursts with green chilli and a pinch of salt. Once the paste is in the curry, keep the simmer brief and gentle.'),
        ('Adjust the seasoning',
         'If the dish is too salty, add more unsalted ingredients rather than a potato. If it is too hot, the guide suggests adding yogurt, coconut milk or a little cream, or serving it with rice and raita.'),
        ('Greens and vegetables',
         'Blanch palong shaak for a minute, then chill it in ice water before blending. Keep sliced potato, plantain and eggplant in water to delay browning before cooking.'),
        ('Dal and ruti',
         'Soak beans overnight and lentils for 30 minutes, then skim the foam as the dal boils. For softer ruti, knead with warm water and a teaspoon of oil, then rest the covered dough for at least 15 minutes.')),
    'spice-glossary': guide('Spice Glossary', '/spice-glossary',
        ('Common seeds and ground spices',
         'Turmeric — Holud; mustard seeds — Sorisha; aniseed/fennel seeds — Mouri; cumin seeds — Jeera; asafoetida — Hing; black pepper — Gol Morich; coriander powder — Dhone Gura; red chilli powder — Lal Morich.'),
        ('Whole aromatics',
         'Bay leaf — Tejpata; black cardamom — Kalo Elachi; cardamom — Elachi; cinnamon — Darchini; clove — Lobongo; nutmeg — Joyfol; mace — Joitry; saffron — zafran.'),
        ('Herbs and pantry ingredients',
         'Ginger — Aada; fresh coriander — Dhone or Dhoinna; dried fenugreek leaves — Methi Pata; fenugreek seeds — Methi; mint — Pudhina; poppy seeds — Postodana; sesame seeds — Teel; tamarind — Tetul; jaggery — Gur.')),
    'meal-planning': guide('Meal Planning', '/meal-planning',
        ('Monday', 'Palong shaak dal and rice for lunch; vegetable bhaji and rice for dinner.'),
        ('Tuesday', 'Use leftover dal and rice at lunch, with an optional fried egg. Make chicken curry for dinner and serve it with hot rice.'),
        ('Wednesday', 'Have leftover chicken curry and rice for lunch, then butter chicken with rice or roghni naan. If making naan, start the dough in the morning.'),
        ('Thursday', 'Serve leftover butter chicken with rice at lunch and kochur loti chingri with rice at dinner. Clean the loti ahead of time.'),
        ('Friday', 'Have dal and vegetable rice at lunch, then make one-pot chicken tehari for dinner.'),
        ('Saturday', 'Reheat tehari for lunch and make morog pulao for dinner.'),
        ('Sunday', 'Lunch is dal and rice. Get an early start on kosha mangsho for dinner and serve it with rice or luchi.'),
        ('Make it fit the week', 'Swap days if needed and plan to cook once and eat twice on leftover days. See the original guide for the shopping list.')),
}


class StructuredData(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=False)
        self.scripts = []
        self.parts = None

    def handle_starttag(self, tag, attrs):
        if tag == 'script' and dict(attrs).get('type') == 'application/ld+json':
            self.parts = []

    def handle_data(self, data):
        if self.parts is not None:
            self.parts.append(data)

    def handle_endtag(self, tag):
        if tag == 'script' and self.parts is not None:
            self.scripts.append(''.join(self.parts))
            self.parts = None


def jsonld_nodes(value):
    if isinstance(value, dict):
        yield value
        yield from jsonld_nodes(value.get('@graph'))
    elif isinstance(value, list):
        for entry in value:
            yield from jsonld_nodes(entry)


def text(value):
    if isinstance(value, (int, float)) and not isinstance(value, bool):
        return str(value)
    if not isinstance(value, str):
        return ''
    return ' '.join(unescape(re.sub(r'</?(?:b|em|i|strong|p|span|br)\b[^>]*>', ' ', value, flags=re.I)).split())


def instructions(value):
    if isinstance(value, list):
        for entry in value:
            yield from instructions(entry)
    elif isinstance(value, dict):
        if 'itemListElement' in value:
            yield from instructions(value['itemListElement'])
        elif cleaned := text(value.get('text')):
            yield cleaned
    elif cleaned := text(value):
        yield cleaned


def of_type(node, kind):
    kinds = node.get('@type')
    return kinds == kind or (isinstance(kinds, list) and kind in kinds)


def source_slug(url):
    parsed = urlsplit(url)
    if (parsed.scheme != 'https' or parsed.netloc != 'www.banglarrannaghor.com'
            or parsed.query or parsed.fragment or not re.fullmatch(r'/post/[^/]+', parsed.path)):
        raise ValueError(f'Not a canonical recipe post URL: {url}')
    return parsed.path.rsplit('/', 1)[-1]


def fetch_recipe(entry):
    url = entry['url']
    slug = source_slug(url)
    request = Request(url, headers={'User-Agent': 'BanglarRannaghorContentImport/1.0'})
    with urlopen(request, timeout=30) as response:
        if response.geturl().rstrip('/') != url:
            raise ValueError(f'Unexpected source redirect: {url} -> {response.geturl()}')
        parser = StructuredData()
        parser.feed(response.read().decode(response.headers.get_content_charset() or 'utf-8'))
        parser.close()
    nodes = []
    for script in parser.scripts:
        try:
            nodes.extend(jsonld_nodes(json.loads(script)))
        except json.JSONDecodeError:
            continue
    for node in nodes:
        if not of_type(node, 'Recipe'):
            continue
        raw = node.get('recipeIngredient')
        ingredients = [cleaned for v in raw if (cleaned := text(v))] if isinstance(raw, list) else []
        steps = list(instructions(node.get('recipeInstructions')))
        if not steps:
            # On the naan page, the publisher stores instructions in a separate
            # HowTo block for the same dish rather than in the Recipe node.
            for howto in nodes:
                if of_type(howto, 'HowTo') and slug == 'roghni-naan-recipe-soft-pakistani-sesame-naan':
                    steps = list(instructions(howto.get('step')))
                    if steps:
                        break
        description = text(node.get('description')) or DESCRIPTION_SUMMARIES.get(slug, '')
        raw_yield = node.get('recipeYield')
        yields = [cleaned for v in raw_yield if (cleaned := text(v))] if isinstance(raw_yield, list) else []
        if ingredients and steps and description:
            return slug, {'ingredients': ingredients, 'steps': steps, 'yield': ', '.join(yields) or text(raw_yield), 'description': description}
    raise ValueError(f'No usable recipe details in the structured data at {url}')


def build_archive(path):
    archive = {}
    post_urls = set()
    with path.open(encoding='utf-8-sig', newline='') as handle:
        for row in csv.DictReader(handle):
            if row['sitemap'] != POST_SITEMAP:
                continue
            url = row['current_url']
            slug = source_slug(url)
            post_urls.add(url)
            if slug not in GUIDE_POSTS:
                title = re.sub(r'\b(you|it|we|they|she|he|I|that|what) (ll|re|ve|s|d|m)\b', r"\1’\2", unquote(slug).replace('-', ' '), flags=re.I).title()
                title = re.sub(r'’(Ll|Re|Ve|S|D|M)\b', lambda m: m[0].lower(), title)
                archive[slug] = {'slug': slug, 'title': title, 'url': url}
    if not archive:
        raise ValueError(f'No archive posts in {path}')
    return sorted(archive.values(), key=lambda row: (row['title'].casefold(), row['slug'])), len(post_urls)


def main():
    args = argparse.ArgumentParser(description=__doc__)
    args.add_argument('--inventory', type=Path, default=ROOT.with_name('banglar-rannaghor-audit') / 'public-url-inventory.csv')
    args.add_argument('--output', type=Path, default=ROOT / 'content.js')
    cli = args.parse_args()
    archive, post_count = build_archive(cli.inventory)
    recipe_source = (ROOT / 'recipes.js').read_text(encoding='utf-8').strip()
    prefix = 'window.BR_RECIPES = '
    if not recipe_source.startswith(prefix) or not recipe_source.endswith(';'):
        raise ValueError('recipes.js is not a JSON array assignment')
    entries = json.loads(recipe_source[len(prefix):-1])
    slugs = {source_slug(entry['url']) for entry in entries}
    if len(entries) != 10 or len(slugs) != len(entries):
        raise ValueError('Expected 10 curated entries with unique canonical slugs')
    if not slugs.issubset({row['slug'] for row in archive}):
        raise ValueError('At least one curated recipe is outside the sitemap archive')
    with ThreadPoolExecutor(max_workers=4) as pool:
        recipes = dict(pool.map(fetch_recipe, entries))
    data = {'recipes': recipes, 'archive': archive, 'guides': GUIDES}
    header = '// Generated by tools/import-content.py. Archive titles are derived from URL slugs; they are not verified post titles.\n'
    serialized = json.dumps(data, ensure_ascii=False, indent=2).replace('\u2028', r'\u2028').replace('\u2029', r'\u2029')
    cli.output.write_text(header + 'window.BR_CONTENT = ' + serialized + ';\n', encoding='utf-8')
    print(f'{len(recipes)} recipes; {len(archive)}/{post_count} sitemap posts ({post_count - len(archive)} non-recipe exclusions); {len(GUIDES)} guides.')
    for slug, record in recipes.items():
        print(f'{slug}: {len(record["ingredients"])} ingredients, {len(record["steps"])} steps, yield: {record["yield"] or "not published in JSON-LD"}')


if __name__ == '__main__':
    main()
