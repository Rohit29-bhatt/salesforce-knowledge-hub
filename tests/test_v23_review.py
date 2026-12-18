import json,unittest
from pathlib import Path
from collections import Counter
ROOT=Path(__file__).resolve().parents[1]
D=json.loads((ROOT/'data/library.json').read_text()); T={t['id']:t for t in D['topics']}
S=json.loads((ROOT/'data/sources.json').read_text())
class V23(unittest.TestCase):
 def test_audit(self):
  rows=D['auditV23']
  self.assertEqual(len(rows),433)
  self.assertEqual(len({r['id'] for r in rows}),433)
  self.assertTrue(all(r['id'] in T and 'priorStatus' in r for r in rows))
  self.assertEqual(sum(r['status'].startswith('Targeted') for r in rows),13)
  self.assertEqual(sum(r['initialDepth']<120 for r in rows),34)
  self.assertEqual(sum(r['currentDepth']<120 for r in rows),31)
 def test_sources(self):
  monitored={r['url'] for r in S}
  self.assertEqual(len({r['id'] for r in S}),len(S))
  for r in D['auditV23']:
   if r['status'].startswith('Targeted'):
    t=T[r['id']]; a=t['reviewDetail']
    self.assertGreater(r['currentDepth'],r['initialDepth'])
    self.assertGreaterEqual(len(a['steps']),3)
    self.assertTrue(all(a[k] for k in ['technical','fixture','limit','summary','sources']))
    self.assertTrue(all(u in t['sources'] and u in monitored for u in a['sources']))
 def test_new_lessons(self):
  ids={r['id'] for r in D['auditV23']}; new=[t for t in T.values() if t['id'] not in ids and t['id'] in {r['id'] for r in D['auditV24']}]
  self.assertEqual(Counter(t['platform'] for t in new),{'Personalization':2,'Intelligence':2,'Account Engagement':4,'Data 360':1,'Agentforce':1,'Engagement':1,'Marketing Cloud Next':1})
  self.assertTrue(all(len(t['deepDive'])==6 and len(t['sources'])>=2 for t in new))
  self.assertTrue(all(u in {r['url'] for r in S} for t in new for u in t['sources']))
  self.assertEqual(sum('handbook' in t for t in new),5)
 def test_learning_paths_quizzes_and_projects(self):
  self.assertEqual(len(D['learningTracks']),41)
  self.assertTrue(all(len(t['topics'])>=8 and all(id in T for id in t['topics']) for t in D['learningTracks']))
  for q in D['quiz'][276:288]:
   self.assertEqual(len(set(q['options'])),3)
   self.assertEqual(q['options'][q['correct']],q['explanation'])
  self.assertEqual(len(D['projects']),161)
  self.assertTrue(all(p['guidance']['fixture'] and p['accept'] and p['tests'] for p in D['projects'][143:149]))
