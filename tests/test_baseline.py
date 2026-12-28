import unittest
from pathlib import Path
from html.parser import HTMLParser

ROOT = Path(__file__).resolve().parents[1]
class Links(HTMLParser):
    def __init__(self):
        super().__init__(); self.links=[]
    def handle_starttag(self, tag, attrs):
        if tag == 'link': self.links.append(dict(attrs).get('href'))

class BaselineTests(unittest.TestCase):
    def test_public_inventory(self):
        self.assertEqual({p.name for p in (ROOT/'public').iterdir()}, {'index.html','styles.css'})
    def test_homepage(self):
        html=(ROOT/'public/index.html').read_text(); self.assertIn('MOJO Engineering Lab',html)
        parser=Links(); parser.feed(html); self.assertTrue(parser.links)
        for link in parser.links: self.assertTrue((ROOT/'public'/link).is_file())
    def test_no_legacy_deployment(self):
        for p in (ROOT/'.github/workflows').glob('*'):
            self.assertNotIn('moore-ross-family-christmas',p.read_text().lower())
