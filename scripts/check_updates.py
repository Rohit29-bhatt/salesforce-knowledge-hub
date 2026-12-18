"""Respectful, dependency-free documentation monitor. No AI or credentials needed."""
from __future__ import annotations
import datetime as dt, hashlib, json, re, sys, time, urllib.request, urllib.error, urllib.robotparser
from pathlib import Path
from html.parser import HTMLParser
from xml.etree import ElementTree as ET
from urllib.parse import urlparse,urljoin
ROOT=Path(__file__).resolve().parents[1]
UA="SalesforceKnowledgeHubMonitor/1.0 (personal learning; public GitHub Actions)"
HOSTS={"help.salesforce.com","developer.salesforce.com","trailhead.salesforce.com","www.salesforce.com","docs.mulesoft.com"}
MAX_BYTES=3_000_000
def stamp(): return dt.datetime.now(dt.timezone.utc).isoformat(timespec="seconds")
def digest(s): return hashlib.sha256(s.encode()).hexdigest()
def clean(s): return re.sub(r"\s+"," ",s).strip()
def valid(url):
 p=urlparse(url)
 return p.scheme=="https" and p.hostname in HOSTS and not p.username and not p.password and p.port in (None,443)
class Guard(urllib.request.HTTPRedirectHandler):
 def redirect_request(self,req,fp,code,msg,headers,newurl):
  if not valid(newurl) or urlparse(newurl).hostname!=urlparse(req.full_url).hostname:
   raise ValueError("Cross-host or non-official redirect refused")
  return super().redirect_request(req,fp,code,msg,headers,newurl)
OPENER=urllib.request.build_opener(Guard())
ROBOTS={}
ROBOTS_FAILED=set()
DOCUMENTATION_BATCH=30
RUN_BUDGET_SECONDS=1050
def request(url):
 if not valid(url): raise ValueError("Unapproved source")
 with OPENER.open(urllib.request.Request(url,headers={"User-Agent":UA,"Accept":"application/rss+xml, application/xml, text/html, text/plain"}),timeout=20) as r:
  b=r.read(MAX_BYTES+1)
  if len(b)>MAX_BYTES: raise ValueError("Source too large")
  return b.decode(r.headers.get_content_charset() or "utf-8",errors="replace")
def allowed(url):
 host=urlparse(url).hostname
 if host in ROBOTS_FAILED:raise ValueError("robots.txt unavailable earlier in this run; source skipped")
 if host not in ROBOTS:
  rp=urllib.robotparser.RobotFileParser()
  try: rp.parse(request("https://"+host+"/robots.txt").splitlines())
  except urllib.error.HTTPError as e:
   if e.code==404: rp.parse([])
   else:
    ROBOTS_FAILED.add(host)
    raise ValueError("robots.txt unavailable; source skipped") from e
  except Exception as e:
   ROBOTS_FAILED.add(host)
   raise ValueError("robots.txt unavailable; source skipped") from e
  ROBOTS[host]=rp
 return ROBOTS[host].can_fetch(UA,url)
class Extractor(HTMLParser):
 def __init__(self):
  super().__init__(convert_charrefs=True); self.skip=0;self.heading=None;self.buf=[];self.text=[];self.headings=[];self.href=None;self.links=[];self.main=0;self.main_text=[]
 def handle_starttag(self,tag,attrs):
  if tag in ("script","style","noscript","nav","footer","header"): self.skip+=1;return
  if self.skip:return
  if tag in ("main","article"): self.main+=1
  if tag in ("h1","h2","h3","h4"): self.heading=tag;self.buf=[]
  if tag=="a":
   self.href=dict(attrs).get("href");self.linktext=[]
 def handle_endtag(self,tag):
  if tag in ("script","style","noscript","nav","footer","header"):
   self.skip=max(0,self.skip-1);return
  if self.skip:return
  if tag in ("main","article"):self.main=max(0,self.main-1)
  if self.heading==tag:
   h=clean(" ".join(self.buf))
   if h:self.headings.append(h)
   self.heading=None
  if tag=="a" and self.href:
   self.links.append((clean(" ".join(self.linktext)),self.href));self.href=None
 def handle_data(self,data):
  if self.skip:return
  s=clean(data)
  if not s:return
  self.text.append(s)
  if self.main:self.main_text.append(s)
  if self.heading:self.buf.append(s)
  if self.href:self.linktext.append(s)
def extract(html,url,release):
 p=Extractor();p.feed(html)
 text=clean(" ".join(p.main_text if len(" ".join(p.main_text))>350 else p.text))
 if len(text)<300 or re.search(r"access denied|enable javascript|verify you are human|attention required",text[:500],re.I):
  raise ValueError("Content unavailable or insufficient (possible JavaScript-only page)")
 items={}
 if release:
  for label,href in p.links:
   u=urljoin(url,href)
   if valid(u) and u!=url and ("release-notes." in u.lower() or "rn_" in u.lower()) and 20<=len(label)<=220:
    if not re.search(r"release notes|previous|next|archive|change log|see also|what's new",label,re.I):
     items[digest(label.lower()+"|"+u)[:20]]=dict(title=label,url=u)
 if release and not items: raise ValueError("No recognizable release-note links; not treated as successful")
 return digest(text),items
def extract_catalog(html,url):
 """Discover official AMPscript reference links, not invented tutorial content."""
 p=Extractor();p.feed(html);items={}
 prefix="/docs/marketing/marketing-cloud-ampscript/references/"
 for label,href in p.links:
  u=urljoin(url,href);parsed=urlparse(u);path=parsed.path
  if not valid(u) or parsed.hostname!="developer.salesforce.com" or not path.startswith(prefix):continue
  if not re.fullmatch(r"[A-Za-z][A-Za-z0-9]*\s*\(\)",label.strip()):continue
  if not path.endswith(".html") or path.endswith("references-index.html"):continue
  canonical="https://developer.salesforce.com"+path
  key=digest("ampscript-catalog|"+canonical)[:20]
  items[key]=dict(title="AMPscript reference: "+label,url=canonical)
 if not items:raise ValueError("No recognizable AMPscript catalog links; not treated as successful")
 return digest(json.dumps(items,sort_keys=True)),items
def extract_feed(xml,url):
 if re.search(r"<!DOCTYPE|<!ENTITY",xml,re.I):raise ValueError("XML declarations refused")
 root=ET.fromstring(xml)
 items={}
 nodes=root.findall("./channel/item")
 if not nodes:raise ValueError("No RSS items found")
 for item in nodes:
  label=clean(item.findtext("title") or "")
  u=urljoin(url,clean(item.findtext("link") or ""))
  desc=clean(item.findtext("description") or "")
  if valid(u) and label and re.search(r"marketing cloud|agentforce|data cloud|data 360|ampscript|salesforce release",label+" "+desc,re.I):
   k=digest(label.lower()+"|"+u)[:20]
   items[k]=dict(title=label,url=u)
 return digest(json.dumps(items,sort_keys=True)),items
def read(path,default):
 return json.loads(path.read_text()) if path.exists() else default
def write(path,value):
 tmp=path.with_suffix(".tmp");tmp.write_text(json.dumps(value,indent=2,ensure_ascii=False)+"\n");tmp.replace(path)
def process(state,src,html,when,known_urls=None):
 sid=src["id"]; url=src["url"]; old=state["sources"].get(sid,{})
 fingerprint,items=extract_catalog(html,url) if src["mode"]=="catalog" else (extract_feed(html,url) if src["mode"]=="rss" else extract(html,url,src["mode"]=="release"))
 existing=set(old.get("items",[])); first=not old.get("hash")
 discovered=[v|{"id":k} for k,v in items.items() if k not in existing]
 eventlist=[]
 if not first and old["hash"]!=fingerprint:
  eventlist.append(dict(id=digest(sid+fingerprint)[:20],title=("Monthly release notes changed: " if src["mode"]=="monthly" else "Documentation changed: ")+sid,kind="Monthly release text changed" if src["mode"]=="monthly" else "Page text changed",platform=src["platform"],url=url,detected=when))
 # Initial baseline discovers linked release topics too; they are not claimed newly released.
 for entry in discovered:
  if src["mode"]=="catalog" and entry["url"] in (known_urls or set()):continue
  eventlist.append(dict(id=entry["id"],title=entry["title"],kind=("Catalog reference uncovered" if first else "Newly discovered catalog reference") if src["mode"]=="catalog" else ("Baseline discovery" if first else ("Newly discovered announcement" if src["mode"]=="rss" else "Newly discovered release-note link")),platform=src["platform"],url=entry["url"],detected=when))
 seen={e["id"] for e in state["events"]}
 for event in eventlist:
  if event["id"] not in seen:
   state["events"].insert(0,event);state["pending"].insert(0,event);seen.add(event["id"])
 state["sources"][sid]={"status":"Baseline created" if first else ("Changed" if old["hash"]!=fingerprint else "No change"),"checked":when,"hash":fingerprint,"items":sorted(existing|set(items)),"url":url}
 state["lastSuccess"]=when
def select_sources(sources,cursor=0,batch=DOCUMENTATION_BATCH):
 """Prioritize release/monthly/feed/catalog sources; rotate documentation without dropping registry entries."""
 priority=[s for s in sources if s["mode"]!="documentation"]
 docs=[s for s in sources if s["mode"]=="documentation"]
 if not docs:return priority,0,0
 start=cursor%len(docs)
 selected=[docs[(start+i)%len(docs)] for i in range(min(batch,len(docs)))]
 return priority+selected,start,len(docs)
def run():
 state=read(ROOT/"data/updates.json",dict(lastRun=None,lastSuccess=None,sources={},events=[],pending=[]))
 sources=read(ROOT/"data/sources.json",[])
 known_urls={u.split("#")[0].split("?")[0] for t in read(ROOT/"data/library.json",{}).get("topics",[]) for u in t.get("sources",[])}
 when=stamp();state["lastRun"]=when; successes=0
 for src in sources:
  if not valid(src["url"]):raise ValueError("Invalid source registry URL")
 selected,start,doc_count=select_sources(sources,state.get("documentationCursor",0))
 began=time.monotonic();attempted=0;docs_attempted=0
 for src in selected:
  if time.monotonic()-began>=RUN_BUDGET_SECONDS:break
  attempted+=1
  if src["mode"]=="documentation":docs_attempted+=1
  if not valid(src["url"]):raise ValueError("Invalid source registry URL")
  try:
   if not allowed(src["url"]):raise ValueError("Disallowed by robots.txt")
   html=request(src["url"]);process(state,src,html,when,known_urls);successes+=1
  except Exception as e:
   old=state["sources"].get(src["id"],{});state["sources"][src["id"]]=old|dict(status="Skipped or failed: "+str(e)[:180],checked=when,url=src["url"])
  time.sleep(1.5)
 state["documentationCursor"]=(start+docs_attempted)%doc_count if doc_count else 0
 state["runSummary"]={"registered":len(sources),"scheduled":len(selected),"attempted":attempted,"succeeded":successes,"documentationAttempted":docs_attempted,"documentationTotal":doc_count,"budgetStopped":attempted<len(selected)}
 # Preserve historical content and deduplicate; no edits to authored tutorials.
 write(ROOT/"data/updates.json",state)
 print(f"Successfully fetched {successes}/{attempted} attempted sources ({len(sources)} registered); {len(state['events'])} detected changes.")
 if not successes: print("::warning::No source succeeded. Review source statuses; no content was fabricated.")
if __name__=="__main__":run()
