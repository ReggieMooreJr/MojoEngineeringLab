import unittest
from pathlib import Path
from html.parser import HTMLParser
ROOT = Path(__file__).resolve().parents[1]
class Page(HTMLParser):
    def __init__(self):
        super().__init__(); self.assets=[]; self.ids=set(); self.anchors=[]; self.statuses=[]
    def handle_starttag(self, tag, attrs):
        a=dict(attrs)
        if 'id' in a: self.ids.add(a['id'])
        if tag=='link': self.assets.append(a['href'])
        if tag=='script': self.assets.append(a['src'])
        if tag=='a' and a.get('href','').startswith('#'): self.anchors.append(a['href'][1:])
        if tag=='article': self.statuses.append(a.get('data-status'))
class BaselineTests(unittest.TestCase):
    def test_public_inventory(self):
        self.assertEqual({p.name for p in (ROOT/'public').iterdir()}, {'index.html','styles.css','app.js'})
    def test_homepage(self):
        html=(ROOT/'public/index.html').read_text(); self.assertIn('MOJO Engineering Lab',html)
        p=Page(); p.feed(html)
        self.assertEqual(set(p.assets),{'styles.css','app.js'})
        for asset in p.assets: self.assertTrue((ROOT/'public'/asset).is_file())
        self.assertTrue(set(p.anchors)<=p.ids)
        self.assertEqual(len(p.statuses),8); self.assertEqual(p.statuses.count('baseline'),2)
    def test_no_legacy_deployment(self):
        for p in (ROOT/'.github/workflows').glob('*'):
            self.assertNotIn('moore-ross-family-christmas',p.read_text().lower())
