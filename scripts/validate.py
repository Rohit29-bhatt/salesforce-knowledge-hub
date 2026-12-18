from pathlib import Path
import json, re
from urllib.parse import urlparse
p=Path(__file__).resolve().parents[1]
d=json.loads((p/'data/library.json').read_text())
ids=[t['id'] for t in d['topics']]
assert len(ids)==len(set(ids))
for t in d['topics']:
 assert len(t['steps'])>=3 and len(t['diagram'])>=2 and len(t['explanation'])>30 and t['sources'],t['id']
 assert all(urlparse(u).scheme=='https' and urlparse(u).hostname in ('help.salesforce.com','developer.salesforce.com','trailhead.salesforce.com','docs.mulesoft.com') for u in t['sources'])
for obj in d['projects']+d['questions']:assert obj['topic'] in ids
for q in d['quiz']:assert 0<=q['correct']<len(q['options'])
r=json.loads((p/'data/updates.json').read_text())
assert len({x['id'] for x in r['events']})==len(r['events'])
assert all(urlparse(x['url']).hostname in ('help.salesforce.com','developer.salesforce.com','trailhead.salesforce.com','www.salesforce.com','docs.mulesoft.com') for x in r['events']+r['pending'])
print(f"VALID: {len(ids)} entries, {len(d['projects'])} projects, {len(d['questions'])} practice prompts, {len(d['quiz'])} MCQs")
