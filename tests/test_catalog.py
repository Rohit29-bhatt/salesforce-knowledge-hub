import unittest,sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'scripts'))
from check_updates import extract_catalog,process
ROOT='https://developer.salesforce.com/docs/marketing/marketing-cloud-ampscript/references/'
URL=ROOT+'mc-ampscript-references/mc-ampscript-references-index.html'
A=ROOT+'mc-ampscript-string/mc-ampscript-reference-string-concat.html'
B=ROOT+'mc-ampscript-string/mc-ampscript-reference-string-replace.html'
S=dict(id='amp-catalog',url=URL,platform='Engagement',mode='catalog')
def page(*links):return '<main>'+''.join('<a href="'+u+'">'+l+'</a>' for l,u in links)+'</main>'
class Catalog(unittest.TestCase):
 def test_only_official_catalog_links(self):
  _,items=extract_catalog(page(('Concat()',A),('Fake()','https://evil.test/foo.html'),('Navigation',B)),URL)
  self.assertEqual([v['url'] for v in items.values()],[A])
 def test_baseline_skips_authored_and_adds_missing(self):
  state=dict(sources={},pending=[],events=[])
  html=page(('Concat()',A),('Replace()',B))
  process(state,S,html,'t1',{A})
  self.assertEqual(len(state['pending']),1)
  self.assertEqual(state['pending'][0]['url'],B)
  self.assertEqual(state['pending'][0]['kind'],'Catalog reference uncovered')
  process(state,S,html,'t2',{A})
  self.assertEqual(len(state['pending']),1)
 def test_discovery_and_blocked_page(self):
  state=dict(sources={},pending=[],events=[])
  process(state,S,page(('Concat()',A)),'t1',{A})
  process(state,S,page(('Concat()',A),('Replace()',B)),'t2',{A})
  self.assertTrue(any(v['kind']=='Newly discovered catalog reference' for v in state['pending']))
  with self.assertRaises(ValueError):extract_catalog('<h1>Access denied</h1>',URL)
