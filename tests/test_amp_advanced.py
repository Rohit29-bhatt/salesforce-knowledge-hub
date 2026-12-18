"""Offline checks of synthetic fixtures; not an AMPscript or SOAP runtime."""
import json
import hashlib
import unittest
from pathlib import Path
from xml.etree import ElementTree as ET

D=json.loads((Path(__file__).resolve().parents[1]/'data/library.json').read_text())
T={t['id']:t for t in D['topics']}
class AdvancedAMP(unittest.TestCase):
    def test_hash_fixture(self):
        for id,algorithm in [('md5-function','md5'),('sha1-function','sha1')]:
            digest=hashlib.new(algorithm,b'abc').hexdigest()
            self.assertIn(digest,T[id]['example'])
            self.assertIn('UTF-8',T[id]['code'])
    def test_xml_fixture(self):
        xml='<courses><course code="SQL101"/><course code="HTML101"/></courses>'
        rows=ET.fromstring(xml).findall('course')
        self.assertEqual([r.get('code') for r in rows],['SQL101','HTML101'])
        self.assertIn(xml,T['buildrowsetfromxml-function']['code'])
    def test_safe_design_only(self):
        for id in ('invokecreate-function','invokeupdate-function','invokedelete-function','invokeexecute-function','invokeperform-function','upsertcontact-function','attachfile-function'):
            code=T[id]['code']
            self.assertIn('/*',code,id)
            self.assertIn('*/',code,id)
            # Verify the actual mutation call is inside a comment.
            self.assertNotIn(id.split('-')[0],code.split('*/',1)[-1].lower(),id)
    def test_inventory_supplement(self):
        rows=D['ampCatalog']
        self.assertEqual(sum(not r.get('supplemental') for r in rows),152)
        self.assertEqual([r['name'] for r in rows if r.get('supplemental')],['HTTPPostWithRetry'])
        self.assertEqual(sum(r['status']=='Detailed lesson pending' for r in rows),0)
        for r in rows:
            if r.get('topic'):
                self.assertIn(r['topic'],T)
    def test_http_placeholders(self):
        for id in ('httppost-function','httppost2-function','httppostwithretry-function'):
            self.assertIn('https://qa.invalid/event',T[id]['code'])
if __name__=='__main__':unittest.main()
