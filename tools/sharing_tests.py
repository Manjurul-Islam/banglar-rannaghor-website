"""Regression checks for generated recipe sharing and the premium design preview.
Run after site_build.py: python3 tools/sharing_tests.py
"""
import unittest
from pathlib import Path
from html.parser import HTMLParser
from urllib.parse import urlparse, parse_qs
import sitedata

ROOT = Path(__file__).resolve().parents[1]
PUBLIC = 'https://banglar-rannaghor.vercel.app'


class Page(HTMLParser):
    def __init__(self, text):
        super().__init__()
        self.nodes = []
        self.feed(text)

    def handle_starttag(self, tag, attrs):
        self.nodes.append((tag, dict(attrs)))


class SharingTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.recipes, _ = sitedata.load()

    def test_every_recipe_has_one_share_section_and_copy(self):
        for recipe in self.recipes:
            with self.subTest(slug=recipe['slug']):
                page = Page((ROOT / 'post' / recipe['slug'] / 'index.html').read_text())
                self.assertEqual(sum('data-recipe-share' in a for _, a in page.nodes), 1)
                self.assertEqual(sum('data-recipe-copy' in a for _, a in page.nodes), 1)
                self.assertEqual(sum('data-recipe-native' in a for _, a in page.nodes), 1)
                platforms = {a['data-recipe-social']: a for _, a in page.nodes if 'data-recipe-social' in a}
                self.assertEqual(set(platforms), {'facebook', 'whatsapp', 'pinterest'})
                expected = PUBLIC + '/post/' + recipe['slug'] + '/'
                self.assertEqual(parse_qs(urlparse(platforms['facebook']['href']).query)['u'], [expected])
                self.assertIn(expected, parse_qs(urlparse(platforms['whatsapp']['href']).query)['text'][0])
                self.assertEqual(parse_qs(urlparse(platforms['pinterest']['href']).query)['url'], [expected])
                for link in platforms.values():
                    self.assertIn('noopener', link['rel'])

    def test_every_recipe_has_correct_social_metadata(self):
        for recipe in self.recipes:
            with self.subTest(slug=recipe['slug']):
                page = Page((ROOT / 'post' / recipe['slug'] / 'index.html').read_text())
                meta = {a['property']: a['content'] for _, a in page.nodes if 'property' in a}
                self.assertEqual(meta['og:url'], PUBLIC + '/post/' + recipe['slug'] + '/')
                self.assertTrue(meta['og:title'])
                if recipe['img']:
                    self.assertTrue(meta['og:image'].startswith('https://'))
                ids = [a['id'] for _, a in page.nodes if 'id' in a]
                self.assertEqual(len(ids), len(set(ids)))

    def test_premium_samples_remain_public(self):
        text = (ROOT / 'membership' / 'index.html').read_text()
        page = Page(text)
        self.assertEqual(sum('premium-card' in a.get('class', '').split() for _, a in page.nodes), 3)
        free_links = [a['href'] for _, a in page.nodes if a.get('class') == 'premium-public']
        self.assertEqual(len(free_links), 3)
        for link in free_links:
            self.assertTrue((ROOT / link.strip('/') / 'index.html').is_file())
        self.assertIn('Preview only.', text)
        self.assertIn('No recipe is locked', text)
        self.assertIn('id="membership-plans"', text)


if __name__ == '__main__':
    unittest.main()
