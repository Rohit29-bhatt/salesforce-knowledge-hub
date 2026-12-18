import json,unittest
from pathlib import Path
from collections import Counter
ROOT=Path(__file__).resolve().parents[1]
D=json.loads((ROOT/'data/library.json').read_text());T={t['id']:t for t in D['topics']}
S=json.loads((ROOT/'data/sources.json').read_text())
class V24(unittest.TestCase):
 def test_audit(self):
  a=D['auditV24'];self.assertEqual(len(a),445)
  self.assertEqual(len({r['id'] for r in a}),445)
  self.assertTrue(all(r['id'] in T and 'priorStatus' in r for r in a))
  self.assertEqual(sum(r['status'].startswith('Targeted') for r in a),33)
  self.assertEqual(sum(r['initialDepth']<120 for r in a),31)
  self.assertEqual(sum(r['currentDepth']<120 for r in a),0)
  self.assertTrue(all(r['status'].startswith('Targeted') for r in a if r['initialDepth']<120))
 def test_sources(self):
  known={r['url'] for r in S}
  self.assertEqual(len({r['id'] for r in S}),len(S))
  for r in D['auditV24']:
   if r['status'].startswith('Targeted'):
    t=T[r['id']]; review=t['reviewDetail']
    self.assertGreater(r['currentDepth'],r['initialDepth'])
    self.assertGreaterEqual(len(review['steps']),3)
    self.assertTrue(all(u in known and u in t['sources'] for u in review['sources']))
 def test_compatibility_conflicts(self):
  self.assertEqual({r['name'] for r in D['ampCatalog'] if r.get('previousCompatibilityNote')},{'SHA256','StringToHex'})
  for r in D['ampCatalog']:
   if r.get('previousCompatibilityNote'):
    self.assertIn(r['individualSource'],T[r['topic']]['sources'])
  self.assertFalse(any('string-string-to-hex' in r['url'] for r in S))
 def test_new_lessons(self):
  new=[t for t in T.values() if t['id'] not in {r['id'] for r in D['auditV24']} and t['id'] in {r['id'] for r in D['auditV25']}]
  self.assertEqual(Counter(t['platform'] for t in new),{'Account Engagement':5,'Marketing Cloud Next':1,'Data 360':1,'Agentforce':2,'Engagement':1})
  self.assertTrue(all(t['deepDive'] and len(t['sources'])>=2 for t in new))
  self.assertTrue(all(u in {r['url'] for r in S} for t in new for u in t['sources']))
  self.assertEqual(sum('handbook' in t for t in new),5)
 def test_totals(self):
  self.assertEqual(len(D['learningTracks']),41);self.assertEqual(len(D['projects']),161)
  self.assertTrue(all(len(p['topics'])>=8 and all(id in T for id in p['topics']) for p in D['learningTracks']))
  for q in D['quiz'][288:298]:
   self.assertEqual(len(set(q['options'])),3);self.assertEqual(q['options'][q['correct']],q['explanation'])
  self.assertTrue(all(p['guidance']['fixture'] and p['accept'] and p['tests'] for p in D['projects'][149:155]))
