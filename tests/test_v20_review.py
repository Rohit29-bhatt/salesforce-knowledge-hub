import json,unittest
from pathlib import Path
from collections import Counter
ROOT=Path(__file__).resolve().parents[1]
D=json.loads((ROOT/'data/library.json').read_text()); T={t['id']:t for t in D['topics']}
S=json.loads((ROOT/'data/sources.json').read_text())
class V20(unittest.TestCase):
 def test_audit(self):
  rows=D['auditV20']
  self.assertEqual(len(rows),398)
  self.assertEqual(len({r['id'] for r in rows}),398)
  self.assertTrue(all(r['id'] in T and 'priorStatus' in r for r in rows))
  self.assertEqual(sum(r['status'].startswith('Targeted') for r in rows),16)
  self.assertEqual(sum(r['initialDepth']<120 for r in rows),58)
  self.assertEqual(sum(r['currentDepth']<120 for r in rows),49)
 def test_sources(self):
  monitored={r['url'] for r in S}
  self.assertEqual(len({r['id'] for r in S}),len(S))
  for r in D['auditV20']:
   if r['status'].startswith('Targeted'):
    t=T[r['id']]; a=t['reviewDetail']
    self.assertGreater(r['currentDepth'],r['initialDepth'])
    self.assertGreaterEqual(len(a['steps']),3)
    self.assertTrue(all(a[k] for k in ['technical','fixture','limit','summary','sources']))
    self.assertTrue(all(u in t['sources'] and u in monitored for u in a['sources']))
 def test_new_lesson_balance(self):
  ids={r['id'] for r in D['auditV20']}; v20={r['id'] for r in D['auditV21']}; new=[t for t in T.values() if t['id'] in v20 and t['id'] not in ids]
  self.assertEqual(Counter(t['platform'] for t in new),{'Marketing Cloud Next':3,'Data 360':3,'Agentforce':3,'Engagement':3,'Integrations':1})
  self.assertTrue(all(t['deepDive'] and len(t['sources'])>=2 for t in new))
  self.assertTrue(all(u in {r['url'] for r in S} for t in new for u in t['sources']))
 def test_learning_paths(self):
  self.assertEqual(len(D['learningTracks']),41)
  self.assertTrue(all(len(t['topics'])>=8 and all(id in T for id in t['topics']) for t in D['learningTracks']))
