"""Synthetic fixtures for handbook code, not Salesforce execution tests."""
import json
import sqlite3
import unittest
from pathlib import Path

D=json.loads((Path(__file__).resolve().parents[1]/"data/library.json").read_text())
T={t["id"]:t for t in D["topics"]}
def sql(id):
    return next(s["code"] for s in T[id]["handbook"]["sections"] if s.get("language")=="sql")

class Handbook(unittest.TestCase):
    def test_schema(self):
        chapters=[t["handbook"] for t in D["topics"] if "handbook" in t]
        self.assertEqual(len(chapters),14)
        self.assertEqual(sorted(c["order"] for c in chapters),list(range(1,15)))
        for c in chapters:
            self.assertGreaterEqual(len(c["sections"]),4)
            self.assertTrue(all(id in T for id in c["related"]))
            for s in c["sections"]:
                self.assertGreaterEqual(len(s["body"].split()),20)
                if table:=s.get("table"):
                    self.assertTrue(all(len(r)==len(table["headers"]) for r in table["rows"]))
    def test_eligible_latest_enrollment(self):
        with sqlite3.connect(":memory:") as db:
            db.executescript("""
            CREATE TABLE Learner_QA(ContactKey TEXT,EmailAddress TEXT);
            CREATE TABLE Enrollment_QA(ContactKey TEXT,EnrollmentID TEXT,CourseName TEXT,EnrollmentDate TEXT);
            CREATE TABLE Preference_QA(ContactKey TEXT,Category TEXT,AllowEmail INT);
            INSERT INTO Learner_QA VALUES ('L001','one@example.test'),('L002','two@example.test'),('L003','three@example.test');
            INSERT INTO Enrollment_QA VALUES ('L001','E101','Intro','2026-12-10'),('L001','E103','SQL Intro','2026-12-12'),('L002','E102','HTML','2026-12-11'),('L003','E104','Data','2026-12-12');
            INSERT INTO Preference_QA VALUES ('L001','Newsletter',1),('L002','Newsletter',0);
            """)
            self.assertEqual(db.execute(sql("joins-and-cardinality")).fetchall(),[('L001','one@example.test','E103','SQL Intro')])
    def test_reporting_grain(self):
        with sqlite3.connect(":memory:") as db:
            for t in ('_Sent','_Open','_Click'):
                db.execute(f"CREATE TABLE {t}(JobID INT,ListID INT,BatchID INT,SubscriberID INT)")
            db.executemany("INSERT INTO _Sent VALUES (?,?,?,?)",[(9001,2,1,101),(9001,2,2,101),(9001,2,2,103)])
            db.executemany("INSERT INTO _Open VALUES (?,?,?,?)",[(9001,2,1,101),(9001,2,1,101),(9001,2,2,103)])
            db.executemany("INSERT INTO _Click VALUES (?,?,?,?)",[(9001,2,1,101)]*3)
            self.assertEqual(db.execute(sql("data-views-and-reporting-grain")).fetchall(),[(9001,3,2,1)])
