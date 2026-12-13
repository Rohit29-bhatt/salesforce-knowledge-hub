"""Synthetic SQLite checks of SQL grain only, not the SFMC query engine."""
import json
import sqlite3
import unittest
from pathlib import Path

TOPICS={t["id"]:t for t in json.loads((Path(__file__).resolve().parents[1]/"data/library.json").read_text())["topics"]}

class DeliverabilitySQL(unittest.TestCase):
    def setUp(self):
        self.db=sqlite3.connect(":memory:")
        self.db.executescript("""
        CREATE TABLE _Sent(JobID INT,ListID INT,BatchID INT,SubscriberID INT);
        CREATE TABLE _Bounce(JobID INT,ListID INT,BatchID INT,SubscriberID INT,Domain TEXT,BounceCategory TEXT,IsUnique INT);
        CREATE TABLE _Click(JobID INT,ListID INT,BatchID INT,SubscriberID INT,LinkName TEXT);
        INSERT INTO _Sent VALUES (123456,10,1,1),(123456,10,2,1),(123456,10,2,2),(123456,10,2,2);
        INSERT INTO _Bounce VALUES (123456,10,1,1,'example.test','Soft',1),(123456,10,1,1,'example.test','Soft',0),(999999,10,2,2,'example.test','Hard',1);
        INSERT INTO _Click VALUES (123456,10,1,1,'A'),(123456,10,1,1,'A'),(123456,10,1,1,'B'),(123456,10,2,1,'A'),(123456,10,2,2,NULL),(999999,10,2,2,'A');
        """)
    def tearDown(self):
        self.db.close()
    def test_send_grain(self):
        [(job,sent,bounced,rate)]=self.db.execute(TOPICS["sql-send-grain-and-bounce-rate"]["code"]).fetchall()
        self.assertEqual((job,sent,bounced),(123456,3,1))
        self.assertAlmostEqual(rate,100/3,places=6)
    def test_link_grain(self):
        rows=self.db.execute(TOPICS["sql-click-per-link-grain"]["code"]).fetchall()
        self.assertEqual(sorted(rows),[(123456,"A",2),(123456,"B",1)])
    def test_bounce_category(self):
        rows=self.db.execute(TOPICS["sql-bounce-domain-job-summary"]["code"]).fetchall()
        self.assertEqual(rows,[(123456,"example.test","Soft",1)])
if __name__=="__main__":unittest.main()
