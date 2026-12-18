import json,unittest
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
D=json.loads((ROOT/'data/library.json').read_text());T={t['id']:t for t in D['topics']}
class Audit(unittest.TestCase):
 def test_all_previous_entries_screened(self):
  rows=D['auditV19'];self.assertEqual(len(rows),394);self.assertEqual(len({r['id'] for r in rows}),394)
  self.assertTrue(all(r['id'] in T and r['initialDepth']>0 and r['currentDepth']>0 for r in rows))
  self.assertEqual(sum(r['status'].startswith('Targeted') for r in rows),20)
  self.assertEqual(sum(r['initialDepth']<120 for r in rows),70)
 def test_targeted_content_and_sources(self):
  monitored={x['url'] for x in json.loads((ROOT/'data/sources.json').read_text())}
  for r in D['auditV19']:
   if not r['status'].startswith('Targeted'):continue
   t=T[r['id']];a=t['reviewDetail']
   self.assertGreater(r['currentDepth'],r['initialDepth'])
   self.assertGreaterEqual(len(a['steps']),3)
   self.assertTrue(all(a[k] for k in ['technical','fixture','limit','summary','sources']))
   self.assertTrue(all(u in t['sources'] and u in monitored for u in a['sources']))
 def test_new_inventory_groups(self):
  for g,count in [('Core · subscribers and lists',10),('Core · triggered sends',6),('Platform · encoding and time',7)]:
   self.assertEqual(sum(r['group']==g for r in D['ssjsCatalog']),count)
