from urllib.request import urlopen
import unittest
BASE='http://127.0.0.1:8891/'
class Website(unittest.TestCase):
 def page(self,name):
  with urlopen(BASE+name) as r:return r.read().decode('utf-8')
 def test_home_has_loader(self):self.assertIn('id="site-loader"',self.page(''))
 def test_recipes_has_local_page(self):self.assertIn('data-page="recipes"',self.page('recipes/'))
 def test_akhni_has_cooking_route(self):self.assertIn('data-slug="sylheti-akhni"',self.page('post/sylheti-akhni/'))
 def test_guides_have_local_route(self):self.assertIn('data-page="guides"',self.page('kitchen-guides/'))
if __name__=='__main__':unittest.main()
