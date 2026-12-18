import json,unittest
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
D=json.loads((ROOT/'data/library.json').read_text())
T={t['id']:t for t in D['topics']}
class SSJS(unittest.TestCase):
 def test_inventory(self):
  rows=D['ssjsCatalog']
  self.assertEqual(len(rows),76)
  self.assertEqual(len({r['name'] for r in rows}),len(rows))
  for r in rows:
   self.assertIn(r['topic'],T)
   self.assertIn(r['source'],T[r['topic']]['sources'])
   for k in ['simple','technical','signature','context','returns','code','expected','limits','qa']:
    self.assertTrue(len(r[k])>(3 if k=='signature' else 10),(r['name'],k))
   for a in r['parameters']:
    self.assertTrue(all(a.get(k) for k in ['name','type','meaning']))
 def test_context(self):
  r={x['name']:x for x in D['ssjsCatalog']}
  self.assertIn('2,000',r['Platform.Function.LookupRows']['returns'])
  self.assertIn('2,500',r['Rows.Retrieve']['returns'])
  self.assertIn('non-email',r['Platform.Function.UpsertData']['context'])
  self.assertIn('email/sendable',r['Platform.Function.UpsertDE']['context'])
  self.assertIn('RequestID',r['WSProxy.getNextBatch']['parameters'][1]['meaning'])
 def test_sources_monitored(self):
  sources={s['url'] for s in json.loads((ROOT/'data/sources.json').read_text())}
  self.assertTrue(all(r['source'] in sources for r in D['ssjsCatalog']))
