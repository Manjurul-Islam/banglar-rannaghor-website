"""Shared recipe presentation metadata.

Times are estimates, not test-kitchen measurements. Prefer original durations,
then the original fridge tool's estimates. Otherwise derive a rough total from
stated instruction durations plus preparation time, or use a category estimate.
Existing public recipes remain free; premium_preview marks design samples only.
"""
import json
import math
import re
from pathlib import Path

PREMIUM_PREVIEWS = {'kacchi-biryani', 'chicken-tikka-biryani', 'comillar-mini-rasmalai'}
DEFAULTS = {'Chicken': 50, 'Meat': 100, 'Rice': 70, 'Fish': 40,
            'Dal & Vegetables': 35, 'Eggs': 25, 'Snacks': 40, 'Bread': 55, 'Sweets': 60}
DURATION = re.compile(r'(?<![\d./])(\d+(?:\.\d+)?)\s*(?:[-–—]\s*(\d+(?:\.\d+)?))?\s*(hours?|hrs?|minutes?|mins?)\b', re.I)
WORDS = {'one': '1', 'two': '2', 'three': '3', 'four': '4', 'five': '5',
         'ten': '10', 'fifteen': '15', 'twenty': '20', 'thirty': '30', 'half an': '0.5', 'an': '1', 'a': '1'}


def stated_minutes(text):
    text = text.lower()
    for word, value in WORDS.items():
        text = re.sub(r'\b' + word + r'(?=\s+(?:hours?|hrs?|minutes?|mins?)\b)', value, text)
    values = []
    for m in DURATION.finditer(text):
        n = (float(m[1]) + float(m[2])) / 2 if m[2] else float(m[1])
        values.append(n * (60 if m[3].startswith(('h', 'hr')) else 1))
    return values


def human(minutes):
    hours, mins = divmod(int(minutes), 60)
    return ' '.join(s for s in (f'{hours} hr' if hours else '', f'{mins} min' if mins else '') if s)


def enrich(recipes):
    source_path = Path(__file__).parent / 'data' / 'fridge-source' / 'times.json'
    source = json.loads(source_path.read_text()) if source_path.exists() else {}
    for r in recipes:
        r['premium_preview'] = r['slug'] in PREMIUM_PREVIEWS
        if r['premium_preview']:
            r['terms'] += ' premium members preview প্রিমিয়াম সদস্য প্রিভিউ'
        original = sum(stated_minutes(r.get('time', '')))
        old = source.get(r['slug'], [0, 0])[0]
        if original:
            minutes, basis = original, 'original'
        elif old:
            minutes, basis = old, 'source-estimate'
        else:
            steps = r.get('d', {}).get('steps', [])
            # Alternatives within one instruction are not cumulative; use its longest duration.
            explicit = sum(max(stated_minutes(step), default=0) for step in steps)
            overnight = any(re.search(r'\bovernight\b', step, re.I) for step in steps)
            if overnight and explicit < 480:
                explicit += 480
            prep = 10 if len(r.get('d', {}).get('ingredients', [])) < 12 else 15
            if explicit:
                minutes = max(explicit + prep, DEFAULTS.get(r['cat'], 45) * .6, 20)
                basis = 'instruction-estimate'
            else:
                minutes, basis = DEFAULTS.get(r['cat'], 45), 'category-estimate'
        minutes = max(5, int(math.ceil(minutes / 5) * 5))
        r['time_minutes'] = minutes
        r['time'] = human(minutes)
        r['time_basis'] = basis
    return recipes
