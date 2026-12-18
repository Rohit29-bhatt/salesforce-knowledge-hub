"""Offline tests for catalog links and the illustrative MobileConnect fixture."""
import json
import unittest
from pathlib import Path
D=json.loads((Path(__file__).resolve().parents[1]/"data/library.json").read_text())
T={t["id"]:t for t in D["topics"]}
C={x["name"]:x for x in D["ampCatalog"]}
class CompletedCatalog(unittest.TestCase):
    def test_all_catalog_entries_link(self):
        self.assertEqual(len(C),153)
        self.assertEqual(sum(r["status"]=="Lesson available" for r in C.values()),151)
        self.assertEqual(sum(r["status"].startswith("Historical") for r in C.values()),2)
        self.assertTrue(all(x.get("topic") in T for x in C.values()))
        for name in ("ContentArea","ContentAreaByName"):
            self.assertEqual(C[name]["status"],"Historical / retired content areas")
            self.assertIn("retired functions",T[C[name]["topic"]]["example"])
    def test_mobile_fixture(self):
        words="COURSE SQL EVENING".split()
        self.assertEqual((words[0]," ".join(words[1:]),words[1],words[2]),("COURSE","SQL EVENING","SQL","EVENING"))
        for name in ("Msg","Noun","Nouns","Verb"):
            self.assertEqual(C[name]["topic"],"msg-function")
        chapter=T["mobileconnect-keywords-codes"]["handbook"]
        self.assertEqual(len(chapter["sections"]),6)
        self.assertTrue(any("STOP" in row[1] for s in chapter["sections"] if "table" in s for row in s["table"]["rows"]))
    def test_mutations_disabled(self):
        for name in ("CreateSmsConversation","EndSmsConversation","SetSmsConversationNextKeyword","CreateMscrmRecord","UpdateMscrmRecords","UpsertMscrmRecord","AddMscrmListMember","SetStateMscrmRecord"):
            code=T[C[name]["topic"]]["code"]
            self.assertIn("/*",code)
            self.assertIn(name.lower()+"(",code.split("*/",1)[0].lower())
            self.assertNotIn(name.lower()+"(",code.split("*/",1)[-1].lower())
    def test_mapping_and_specific_sources(self):
        for name in ("GetSocialPublishUrlByName","AuthenticatedMemberName","AuthenticatedEmployeeNotificationAddress","Noun","ContentAreaByName"):
            self.assertGreaterEqual(len(T[C[name]["topic"]]["sources"]),3)
if __name__=="__main__":unittest.main()
