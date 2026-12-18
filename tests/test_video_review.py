"""Coverage and integrity checks for the editorial video metadata, not video playback."""
import json,unittest,re
from urllib.parse import urlparse
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
D=json.loads((ROOT/'data/library.json').read_text())
class VideoReview(unittest.TestCase):
 def test_catalog(self):
  v=D['videoCatalog']
  self.assertEqual(len(v),112)
  self.assertEqual(len({r['id'] for r in v}),len(v))
  for r in v:
   self.assertRegex(r['id'],r'^[A-Za-z0-9_-]{11}$')
   self.assertEqual(r['source'],'https://www.youtube.com/watch?v='+r['id'])
   self.assertTrue(r['title'] and r['channel'] and r['focus'])
   self.assertRegex(r['published'],r'^\d{4}-\d{2}-\d{2}$')
   self.assertEqual(r['metadataChecked'],'2026-12-19')
   self.assertIn(r['publisherType'],['Salesforce channel','Independent instructor'])
 def test_lesson_video_coverage(self):
  vids={r['id'] for r in D['videoCatalog']}
  self.assertEqual(len(D['topics']),463)
  for t in D['topics']:
   v=t['videoLearning']
   self.assertIn(t['title'],v['query'])
   self.assertTrue(1<=len(v['recommendations'])<=2,t['id'])
   self.assertTrue(all(r['id'] in vids for r in v['recommendations']),t['id'])
   self.assertTrue(all(r['scope'] in ['Function-focused video','Topic-focused walkthrough','Related foundation','Platform orientation'] for r in v['recommendations']))
  self.assertEqual(len({t['videoLearning']['query'] for t in D['topics']}),463)
 def test_no_paid_dependency_or_video_sources_in_doc_monitor(self):
  s=json.loads((ROOT/'data/sources.json').read_text())
  self.assertEqual(len(s),697)
  self.assertFalse(any('youtube' in r['url'] for r in s))
  self.assertIn('not verified',D['videoReview']['method'])
