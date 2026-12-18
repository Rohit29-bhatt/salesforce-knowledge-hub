"""V25.1: validate learning materials and run selected SQL examples in SQLite fixtures."""
import json,sqlite3,unittest
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
D=json.loads((ROOT/'data/library.json').read_text())
P=D['projects'];T={t['id']:t for t in D['topics']}
S=json.loads((ROOT/'data/sources.json').read_text())
class ProjectReview(unittest.TestCase):
 def test_project_walkthroughs(self):
  self.assertEqual(len(P),161)
  self.assertEqual(len({p['walkthrough']['id'] for p in P}),161)
  self.assertEqual(len({p['walkthrough']['setup'] for p in P}),161)
  known={s['url'] for s in S}
  for p in P:
   w=p['walkthrough']
   self.assertTrue(all(len(w[k].split())>=7 for k in ['setup','process','result']),p['title'])
   self.assertTrue(all(u in known and u in T[p['topic']]['sources'] for u in w['references']),p['title'])
   if 'data' in w:
    for table in [w['data'],w['data']['expected']]:
     self.assertTrue(table['rows'] and all(len(r)==len(table['headers']) for r in table['rows']))
  self.assertEqual(sum('data' in p['walkthrough'] for p in P),16)
  self.assertEqual(sum('detailedSteps' in p['walkthrough'] for p in P),12)
  self.assertEqual(len(S),697)
 def test_latest_order(self):
  with sqlite3.connect(':memory:') as con:
   con.execute('CREATE TABLE Orders(ContactKey TEXT, OrderID TEXT, OrderDate TEXT)')
   con.executemany('INSERT INTO Orders VALUES (?,?,?)',P[1]['walkthrough']['data']['rows'])
   self.assertEqual(sorted(con.execute(P[1]['code']).fetchall()),[('C101','O2'),('C102','O3')])
   con.execute("INSERT INTO Orders VALUES ('C101','O4','2026-12-02')")
   self.assertEqual(sorted(con.execute(P[1]['code']).fetchall()),[('C101','O4'),('C102','O3')])
 def test_exclusions(self):
  with sqlite3.connect(':memory:') as con:
   con.executescript('CREATE TABLE Audience(ContactKey TEXT, EmailAddress TEXT, Consent INT);CREATE TABLE _Subscribers(SubscriberKey TEXT,Status TEXT);CREATE TABLE _Bounce(SubscriberKey TEXT,BounceCategory TEXT);')
   for k,email,consent,status,bounce in P[2]['walkthrough']['data']['rows']:
    con.execute('INSERT INTO Audience VALUES (?,?,?)',(k,email,int(consent)))
    if status!='Unknown':con.execute('INSERT INTO _Subscribers VALUES (?,?)',(k,status))
    if bounce=='1':con.execute('INSERT INTO _Bounce VALUES (?,?)',(k,'Hard bounce'))
   self.assertEqual(con.execute(P[2]['code']).fetchall(),[('C103','qa3@example.test')])
   con.execute('DELETE FROM _Bounce')
   self.assertEqual(sorted(con.execute(P[2]['code']).fetchall()),[('C102','qa2@example.test'),('C103','qa3@example.test')])
 def test_having_threshold(self):
  with sqlite3.connect(':memory:') as con:
   con.execute('CREATE TABLE Orders(ContactKey TEXT,OrderID TEXT)')
   con.executemany('INSERT INTO Orders VALUES (?,?)',P[23]['walkthrough']['data']['rows'])
   self.assertEqual(con.execute(P[23]['code']).fetchall(),[('C101',3)])
 def test_nonopener_staging(self):
  with sqlite3.connect(':memory:') as con:
   con.executescript('CREATE TABLE _Sent(SubscriberKey TEXT,JobID INT,ListID INT,BatchID INT,SubscriberID INT);CREATE TABLE _Open(JobID INT,ListID INT,BatchID INT,SubscriberID INT);')
   for i,k in enumerate(['C101','C102','C103'],1):con.execute('INSERT INTO _Sent VALUES (?,?,?,?,?)',(k,12345,1,1,i))
   con.executemany('INSERT INTO _Open VALUES (?,?,?,?)',[(12345,1,1,1),(12345,1,1,1),(99999,1,1,2)])
   self.assertEqual(sorted(con.execute(P[4]['code']).fetchall()),[('C102',),('C103',)])
   self.assertEqual([k for k, in con.execute(P[4]['code']).fetchall() if k!='C103'],['C102'])
 def test_sections(self):
  self.assertEqual(len(D['projectReview']['sections']),8)
  self.assertTrue(all(q['topic'] in T and q['answer'].strip() for q in D['questions']))
  self.assertTrue(all(not q.get('relatedTopic') or q['relatedTopic'] in T for q in D['quiz']))
  self.assertTrue(all(t['caution'] and t['check'] and t['steps'] for t in T.values()))
