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
if __name__=="__main__":unittest.main()
