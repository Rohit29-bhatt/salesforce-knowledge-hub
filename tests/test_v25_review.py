"""Source inventory and structural tests; not live Salesforce execution."""
import json,unittest
from pathlib import Path
from collections import Counter
ROOT=Path(__file__).resolve().parents[1]
D=json.loads((ROOT/'data/library.json').read_text())
T={t['id']:t for t in D['topics']}
S=json.loads((ROOT/'data/sources.json').read_text())
class V25(unittest.TestCase):
 def test_reference_outcomes(self):
  a=D['auditV25']; self.assertEqual(len(a),455); self.assertEqual(len({r['id'] for r in a}),455)
  records=[T[r['id']]['sourceCheckV25'] for r in a]
  self.assertEqual(Counter(r['status'] for r in records),{'Official reference text retrieved':299,'Function index and individual reference checked':136,'Official search excerpt retrieved':20})
  self.assertEqual(Counter(r['claimReview'] for r in records),{'V25 source check only; full factual review pending':332,'Earlier targeted review preserved; V25 source check only':99,'Targeted V25 content review':24})
  self.assertTrue(all(r['currentDepth']>=120 for r in a))
  self.assertTrue(all(v['date']=='2026-12-13' and v['url'].startswith('https://') and v['scope'] for v in records))
 def test_catalog(self):
  a=D['ampCatalog'];self.assertEqual(len(a),153)
  self.assertEqual(sum(not r.get('supplemental') for r in a),152)
  for r in a:
   v=r['referenceCheck'];self.assertIn(v['url'],T[r['topic']]['sources'])
   if not r.get('supplemental'):self.assertEqual(v['indexNext'],v['individualNext'])
  self.assertEqual({r['name'] for r in a if r.get('previousCompatibilityNote')},{'SHA256','StringToHex'})
  self.assertFalse(any(r.get('compatibilityNote') for r in a))
  s=D['ssjsCatalog'];self.assertEqual(len(s),76);self.assertEqual(len({r['source'] for r in s}),70)
  self.assertTrue(all(r['referenceCheck']['url']==r['source'] for r in s))
 def test_source_registry(self):
  known={r['url'] for r in S};self.assertGreaterEqual(len(S),693)
  self.assertEqual(len(known),len(S));self.assertEqual(len({r['id'] for r in S}),len(S))
  self.assertTrue(all(u in known for t in T.values() for u in t['sources']))
 def test_materials(self):
  self.assertEqual(len(T),463)
  new=[t for t in T.values() if t['id'] not in {r['id'] for r in D['auditV25']}]
  self.assertEqual(len(new),8)
  self.assertTrue(all(len(t['deepDive'])==6 and len(t['sources'])>=2 and t['sourceCheckV25']['status']=='New lesson source consulted' for t in new))
  for p in D['projects']:
   self.assertTrue(p['guidance']['fixture'] and p['steps'] and p['accept'] and p['tests'])
  for q in D['quiz']:
   self.assertTrue(0<=q['correct']<len(q['options']))
   self.assertEqual(len(q['options']),len(set(q['options'])))
  self.assertEqual(len(D['quiz']),306);self.assertEqual(len(D['questions']),1752)
  self.assertEqual(len(D['learningTracks']),41)
  self.assertTrue(all(all(t in T for t in p['topics']) for p in D['learningTracks']))
