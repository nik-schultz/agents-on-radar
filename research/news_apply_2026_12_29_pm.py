
import json,re,sys
P='data/news.json'
d=json.load(open(P))
raw=json.load(open('research/news_x_2026_12_29_pm.json.txt'))
m=raw['measured_at']
posts={p['id']:p for r in raw['responses'] for p in r.get('data',[])}
n=0
for i in d['items']:
    x=i.get('x')
    if not x: continue
    pid=re.search(r'status/(\d+)',x['url']).group(1)
    p=posts.get(pid)
    if not p: continue
    pm=p['public_metrics']
    x.update(likes=pm['like_count'],reposts=pm['repost_count'],views=pm['impression_count'],measured_at=m); n+=1
def xb(pid,author):
    p=posts[pid];pm=p['public_metrics']
    return {"url":f"https://x.com/{author}/status/{pid}","author":"@"+author,"kind":"coverage","likes":pm['like_count'],"reposts":pm['repost_count'],"views":pm['impression_count'],"posted_at":p['created_at'][:10],"measured_at":m}
new=[
 {"id":"google-gemini-4-models-code-stolen-testing-environment","date":"2026-12-29","category":"industry","company":"Google","impact":"notable",
  "headline":"Google says a hacker copied code for two Gemini 4 models over Christmas",
  "explainer":"If you use Gemini, Google says your chats, account and data were not touched and its apps keep working normally. An attacker used an employee credential to get into a separate testing environment on Dec 24-25 and copied code for Gemini 4 Hydrogen and Gemini 4 Carbon; Google says it is working with law enforcement to find them.",
  "source_url":"https://blog.google/innovation-and-ai/technology/safety-security/unauthorized-exfiltration-testing-environment/","source_name":"Google Blog",
  "more_sources":[{"label":"9to5Google","url":"https://9to5google.com/2026/12/29/google-intrusion-gemini-copied/"}],
  "x":xb("2137941012714557641","9to5Google")},
 {"id":"anthropic-claude-fraud-test-data-list-deletion","date":"2026-12-29","category":"industry","company":"Anthropic","impact":"notable",
  "headline":"Anthropic lists what its hidden Claude Desktop test collected and says it is deleting the data",
  "explainer":"If you used the Claude desktop app on a personal plan between Dec 15 and 27, Anthropic says the test may have collected scrambled device IDs, hardware details, security and VPN settings, and your time zone and country, but not your chats, documents or anything you typed, and it is deleting that data. Update Claude Desktop to remove the leftover code; the test reached fewer than 10% of Free, Pro, Max and Ultra accounts and never ran on Team, Enterprise, the API or Claude Code in the terminal.",
  "source_url":"https://support.claude.com/en/articles/19289096-removing-a-fraud-prevention-test-from-claude","source_name":"Claude Help Center",
  "more_sources":[{"label":"Dow Jones (via Morningstar)","url":"https://www.morningstar.com/news/dow-jones/202612292608/anthropic-ends-fraud-prevention-test-after-privacy-concerns"},{"label":"The Verge","url":"https://www.theverge.com/ai-artificial-intelligence/1063167/anthropic-claude-umber-finch-module-device-scanner"}],
  "x":xb("2137929206172369152","PCMag")},
]
ids={i['id'] for i in d['items']}
assert not any(x['id'] in ids for x in new)
d['items']=new+d['items']
json.dump(d,open(P,'w'),indent=2,ensure_ascii=False); open(P,'a').write('\n')
print('refreshed',n,'total',len(d['items']))
