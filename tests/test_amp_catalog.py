"""Check the source-index inventory, tutorial links and synthetic example contracts."""
import json
import unittest
from pathlib import Path

D=json.loads((Path(__file__).resolve().parents[1]/'data/library.json').read_text())
T={t['id']:t for t in D['topics']}
CAT={r['name']:r for r in D['ampCatalog']}
class AmpCatalog(unittest.TestCase):
    def test_catalog_links(self):
        self.assertEqual(len(CAT),153)
        self.assertEqual(sum(bool(r.get('topic')) for r in CAT.values()),153)
        for r in CAT.values():
            self.assertIsInstance(r['next'],bool)
            if 'topic' in r:
                self.assertIn(r['topic'],T)
    def test_case_sensitive_fixture(self):
        rows=[('SQL-A',1,'E1'),('SQL-A',2,'E2'),('sql-a',3,'E3')]
        ordered=sorted([r for r in rows if r[0]=='SQL-A'],key=lambda r:(r[1],r[2]),reverse=True)
        self.assertEqual(ordered[0][2],'E2')
        self.assertFalse(CAT['LookupOrderedRowsCS']['next'])
        self.assertTrue(CAT['LookupOrderedRows']['next'])
    def test_allocation_documentation(self):
        for name in ['ClaimRow','ClaimRowValue']:
            t=T[CAT[name]['topic']]
            self.assertIn('DISPOSABLE' if name=='ClaimRow' else 'disposable',t['code'])
            self.assertIn('Vouchers_QA',t['code'])
        self.assertIn('NONE_AVAILABLE',T[CAT['ClaimRowValue']['topic']]['code'])
        self.assertIn('raises an exception',T[CAT['ClaimRow']['topic']]['deepDive'][5]['body'])
if __name__=='__main__':unittest.main()
