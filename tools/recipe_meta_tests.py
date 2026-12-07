"""Recipe timing/premium metadata regression checks. Run with system Python."""
import json
import unittest
from pathlib import Path
import sitedata
from recipe_meta import enrich, PREMIUM_PREVIEWS

ROOT = Path(__file__).resolve().parents[1]


def sample(steps, category='Chicken', time=''):
    return {'slug': 'unit-test-recipe', 'terms': '', 'time': time, 'cat': category,
            'd': {'steps': steps, 'ingredients': ['one ingredient']}}


class MetadataTests(unittest.TestCase):
    def test_all_recipes_have_estimates(self):
        recipes, _ = sitedata.load()
        self.assertEqual(len(recipes), 513)
        for r in recipes:
            self.assertTrue(r['time'])
            self.assertGreater(r['time_minutes'], 0)
            self.assertIn(r['time_basis'], ['original', 'source-estimate', 'instruction-estimate', 'category-estimate'])

    def test_explicit_original_time_is_preferred(self):
        r = enrich([sample(['Cook for 20 minutes.'], time='1 hr 15 min')])[0]
        self.assertEqual(r['time_minutes'], 75)
        self.assertEqual(r['time_basis'], 'original')

    def test_overnight_rest_is_not_ignored(self):
        r = enrich([sample(['Cook for 20 minutes.', 'Chill overnight.'], category='Sweets')])[0]
        self.assertGreaterEqual(r['time_minutes'], 480)

    def test_fallback_is_explicitly_an_estimate(self):
        r = enrich([sample(['Cook until ready.'])])[0]
        self.assertEqual(r['time_basis'], 'category-estimate')

    def test_preview_metadata_is_in_public_search_data(self):
        text = (ROOT / 'recipes.js').read_text().splitlines()[0]
        recipes = json.loads(text.split('=', 1)[1].rstrip().removesuffix(';'))
        previews = [r for r in recipes if r['premium_preview']]
        self.assertEqual({r['slug'] for r in previews}, PREMIUM_PREVIEWS)
        for r in previews:
            self.assertIn('premium', r['terms'])
        self.assertTrue(all(r['time_minutes'] > 0 and r['time'] for r in recipes))
        fridge = json.loads((ROOT / 'fridge.js').read_text().split('=', 1)[1].rstrip().removesuffix(';'))
        times = {row[0]: row[3] for row in fridge['recipes']}
        self.assertTrue(all(times[r['id']] == r['time_minutes'] for r in recipes))


if __name__ == '__main__':
    unittest.main()
