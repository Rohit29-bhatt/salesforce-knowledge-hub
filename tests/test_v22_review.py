import json,unittest
from pathlib import Path
from collections import Counter
ROOT=Path(__file__).resolve().parents[1]
D=json.loads((ROOT/'data/library.json').read_text()); T={t['id']:t for t in D['topics']}
S=json.loads((ROOT/'data/sources.json').read_text())
class V22(unittest.TestCase):
 def test_audit(self):
  rows=D['auditV22']
  self.assertEqual(len(rows),421)
  self.assertEqual(len({r['id'] for r in rows}),421)
  self.assertTrue(all(r['id'] in T and 'priorStatus' in r for r in rows))
  self.assertEqual(sum(r['status'].startswith('Targeted') for r in rows),15)
  self.assertEqual(sum(r['initialDepth']<120 for r in rows),43)
  self.assertEqual(sum(r['currentDepth']<120 for r in rows),34)
 def test_sources(self):
  monitored={r['url'] for r in S}
  self.assertEqual(len({r['id'] for r in S}),len(S))
  for r in D['auditV22']:
   if r['status'].startswith('Targeted'):
    t=T[r['id']]; a=t['reviewDetail']
    self.assertGreater(r['currentDepth'],r['initialDepth'])
    self.assertGreaterEqual(len(a['steps']),3)
    self.assertTrue(all(a[k] for k in ['technical','fixture','limit','summary','sources']))
    self.assertTrue(all(u in t['sources'] and u in monitored for u in a['sources']))
 def test_new_lesson_balance(self):
  ids={r['id'] for r in D['auditV22']}; new=[t for t in T.values() if t['id'] not in ids and t['id'] in {r['id'] for r in D['auditV23']}]
  self.assertEqual(Counter(t['platform'] for t in new),{'Personalization':2,'Intelligence':2,'Account Engagement':4,'Data 360':1,'Agentforce':2,'Engagement':1})
  self.assertTrue(all(t['deepDive'] and len(t['sources'])>=2 for t in new))
  self.assertTrue(all(u in {r['url'] for r in S} for t in new for u in t['sources']))
 def test_learning_paths_and_quizzes(self):
  self.assertEqual(len(D['learningTracks']),41)
  self.assertTrue(all(len(t['topics'])>=8 and all(id in T for id in t['topics']) for t in D['learningTracks']))
  for q in D['quiz'][264:276]:
   self.assertEqual(len(set(q['options'])),3)
   self.assertEqual(q['options'][q['correct']],q['explanation'])
 def test_ssjs_query_definition(self):
  refs=[r for r in D['ssjsCatalog'] if r['group']=='Core · query definitions' and r['topic']=='ssjs-querydefinition-lifecycle']
  self.assertEqual(len(refs),4)
  self.assertTrue(all(r['topic']=='ssjs-querydefinition-lifecycle' for r in refs))
  self.assertTrue(all('// ' in r['code'] for r in refs if r['name'] in ('QueryDefinition.Perform','QueryDefinition.Add')))
