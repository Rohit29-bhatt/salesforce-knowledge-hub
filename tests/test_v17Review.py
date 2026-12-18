import json,unittest
from pathlib import Path
D=json.loads((Path(__file__).resolve().parents[1]/'data/library.json').read_text())
T={t['id']:t for t in D['topics']}
class Review(unittest.TestCase):
 def test_project_guidance(self):
  for p in D['projects']:
   self.assertTrue(all(p['guidance'].get(k) for k in ['scenario','fixture','evidence']))
   self.assertIn(p['topic'],T)
 def test_access_handbook(self):
  t=T['roles-and-permissions']
  blob=json.dumps(t)
  for role in ['Administrator','Channel Manager','Content Editor','Security Administrator','Viewer','Not Set','Deny','Allow']:
   self.assertIn(role,blob)
  for id in ['engagement-user-create-and-bu','engagement-custom-role-configuration','engagement-user-lifecycle','engagement-permission-action-matrix']:
   self.assertGreaterEqual(len(T[id]['steps']),4)
   self.assertTrue(T[id]['sources'])
 def test_development(self):
  for id in ['ssjs-first-script','ssjs-core-platform-context','ssjs-conditions-loops-functions','ssjs-types-and-null-validation','ssjs-json-payload-processing','ssjs-script-planning-and-debugging']:
   self.assertTrue(T[id]['code'])
   self.assertTrue(T[id]['sources'])
