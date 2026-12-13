import sys,unittest
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"scripts"))
from check_updates import process,extract,valid,extract_feed
S={"id":"sample","mode":"release","platform":"Engagement","url":"https://help.salesforce.com/s/articleView?id=release-notes.rn_marketing_engagement.htm"}
def page(title,extra=""):
 return '<main><h1>Marketing release</h1><p>'+("A sample description for the monitoring test. "*12)+'</p><a href="/s/articleView?id=release-notes.rn_sample.htm">'+title+'</a>'+extra+'</main>'
class Monitor(unittest.TestCase):
 def setUp(self):self.state={"sources":{},"events":[],"pending":[]}
 def test_baseline_and_idempotency(self):
  process(self.state,S,page("Improve marketing campaign tracking"),"t1")
  self.assertEqual(len(self.state["pending"]),1)
  process(self.state,S,page("Improve marketing campaign tracking"),"t2")
  self.assertEqual(len(self.state["pending"]),1)
  self.assertEqual(self.state["sources"]["sample"]["status"],"No change")
 def test_changed_and_added(self):
  process(self.state,S,page("Improve marketing campaign tracking"),"t1")
  process(self.state,S,page("Improve marketing campaign tracking",'<a href="/s/articleView?id=release-notes.rn_added.htm">New audience automation functionality</a>'),"t2")
  self.assertEqual(len(self.state["events"]),3)
 def test_shell(self):
  with self.assertRaises(ValueError):extract("<h1>Access denied</h1>",S["url"],True)
 def test_rss(self):
  xml='<rss><channel><item><title>New Agentforce feature</title><link>https://developer.salesforce.com/blogs/test</link></item><item><title>Unrelated</title><link>https://developer.salesforce.com/blogs/other</link></item></channel></rss>'
  _,items=extract_feed(xml,"https://developer.salesforce.com/blogs/feed")
  self.assertEqual(len(items),1)
 def test_host(self):
  self.assertFalse(valid("https://help.salesforce.com.evil.test/x"))
  self.assertFalse(valid("http://help.salesforce.com/x"))
  self.assertTrue(valid("https://docs.mulesoft.com/salesforce-connector/latest/salesforce-connector-reference"))
  self.assertFalse(valid("https://docs.mulesoft.com.evil.test/x"))
if __name__=="__main__":unittest.main()
class Rotation(unittest.TestCase):
 def test_rotation_coverage_and_priority(self):
  from check_updates import select_sources
  all_sources=[dict(id='release',mode='release')]+[dict(id=f'doc{i}',mode='documentation') for i in range(73)]
  cursor=0;seen=set()
  for _ in range(3):
   batch,start,total=select_sources(all_sources,cursor,30)
   self.assertEqual(batch[0]['id'],'release')
   self.assertEqual(total,73)
   self.assertEqual(len(batch),31)
   seen.update(x['id'] for x in batch[1:])
   cursor=(start+len(batch)-1)%total
  self.assertEqual(len(seen),73)
 def test_partial_budget_resume(self):
  from check_updates import select_sources
  inputs=[dict(id=f'doc{i}',mode='documentation') for i in range(5)]
  _,start,total=select_sources(inputs,4,3)
  nxt,_,_=select_sources(inputs,(start+1)%total,3)
  self.assertEqual([x['id'] for x in nxt],['doc0','doc1','doc2'])
class Monthly(unittest.TestCase):
 def test_priority_and_page_change(self):
  from check_updates import select_sources
  src={"id":"monthly","mode":"monthly","platform":"Intelligence","url":"https://help.salesforce.com/s/articleView?id=mktg.dato_getstarted_monthly_release.htm&language=en_US&type=5"}
  selected,_,_=select_sources([dict(id="doc",mode="documentation"),src],0,1)
  self.assertEqual(selected[0]["id"],"monthly")
  state={"sources":{},"events":[],"pending":[]}
  html="<main><h1>Monthly updates</h1><p>"+("Example documentation release text. "*14)+"</p></main>"
  process(state,src,html,"t1")
  self.assertEqual(len(state["events"]),0)
  process(state,src,html.replace("Example","Improved"),"t2")
  self.assertEqual(len(state["pending"]),1)
  self.assertEqual(state["pending"][0]["kind"],"Monthly release text changed")
  process(state,src,html.replace("Example","Improved"),"t3")
  self.assertEqual(len(state["events"]),1)
