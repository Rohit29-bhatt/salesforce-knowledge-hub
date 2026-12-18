import json,unittest
from pathlib import Path
from collections import Counter
ROOT=Path(__file__).resolve().parents[1]
D=json.loads((ROOT/'data/library.json').read_text()); T={t['id']:t for t in D['topics']}
S=json.loads((ROOT/'data/sources.json').read_text())
class V21(unittest.TestCase):
 def test_audit(self):
  rows=D['auditV21']
  self.assertEqual(len(rows),411)
  self.assertEqual(len({r['id'] for r in rows}),411)
  self.assertTrue(all(r['id'] in T and 'priorStatus' in r for r in rows))
  self.assertEqual(sum(r['status'].startswith('Targeted') for r in rows),10)
  self.assertEqual(sum(r['initialDepth']<120 for r in rows),49)
  self.assertEqual(sum(r['currentDepth']<120 for r in rows),43)
 def test_sources(self):
  from urllib.parse import urlparse
  monitored={r['url'] for r in S}
  self.assertEqual(len({r['id'] for r in S}),len(S))
  for r in D['auditV21']:
   if r['status'].startswith('Targeted'):
    t=T[r['id']]; a=t['reviewDetail']
    self.assertGreater(r['currentDepth'],r['initialDepth'])
    self.assertGreaterEqual(len(a['steps']),3)
    self.assertTrue(all(a[k] for k in ['technical','fixture','limit','summary','sources']))
    self.assertTrue(all(u in t['sources'] and u in monitored for u in a['sources']))
  self.assertTrue(any(urlparse(u).hostname=='docs.mulesoft.com' for u in monitored))
 def test_new_lesson_balance(self):
  ids={r['id'] for r in D['auditV21']}; v21={r['id'] for r in D['auditV22']}; new=[t for t in T.values() if t['id'] in v21 and t['id'] not in ids]
  self.assertEqual(Counter(t['platform'] for t in new),{'Marketing Cloud Next':2,'Data 360':3,'Agentforce':2,'Engagement':2,'Integrations':1})
  self.assertTrue(all(t['deepDive'] and len(t['sources'])>=2 for t in new))
  self.assertTrue(all(u in {r['url'] for r in S} for t in new for u in t['sources']))
 def test_learning_paths_and_quizzes(self):
  self.assertEqual(len(D['learningTracks']),41)
  self.assertTrue(all(len(t['topics'])>=8 and all(id in T for id in t['topics']) for t in D['learningTracks']))
  for q in D['quiz'][254:264]:
   self.assertEqual(len(set(q['options'])),3)
   self.assertEqual(q['options'][q['correct']],q['explanation'])
