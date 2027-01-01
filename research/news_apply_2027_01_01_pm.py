import json,re
P='data/news.json'
d=json.load(open(P))
raw=json.load(open('research/news_x_2027_01_01_pm.json.txt'))
m=raw['measured_at']
posts={p['id']:p for r in raw['responses'] for p in r.get('data',[])}
def reps(pm): return pm['repost_count'] if 'repost_count' in pm else pm['retweet_count']
n=0
for i in d['items']:
    x=i.get('x')
    if not x or i['date']<'2026-12-18': continue
    p=posts.get(re.search(r'status/(\d+)',x['url']).group(1))
    if not p: continue
    pm=p['public_metrics']
    x.update(likes=pm['like_count'],reposts=reps(pm),views=pm['impression_count'],measured_at=m); n+=1
def xb(pid,author,kind='official'):
    p=posts[pid];pm=p['public_metrics']
    return {"url":f"https://x.com/{author}/status/{pid}","author":"@"+author,"kind":kind,"likes":pm['like_count'],"reposts":reps(pm),"views":pm['impression_count'],"posted_at":p['created_at'][:10],"measured_at":m}
new=[
 {"id":"nous-hermes-marketplace-agent-catalog","date":"2027-01-01","category":"feature","company":"Nous Research","impact":"notable",
  "headline":"Hermes Marketplace adds an Agent Catalog of ready-made agents you can install in one click",
  "explainer":"If you use Hermes Agent, you can now add a ready-made agent, such as an inbox manager or study coach, in one click instead of setting one up yourself; update Hermes Agent before trying it. Agents are labeled Official (built by the Hermes team), Verified (built by a partner company) or Community (built by Hermes users), and the selection is still small.",
  "source_url":"https://x.com/NousResearch/status/2139091116498759937","source_name":"@NousResearch on X",
  "more_sources":[{"label":"Hermes Marketplace","url":"https://hermesagent.com/marketplace?kind=agents"},{"label":"Teknium on X","url":"https://x.com/Teknium/status/2139091765319831631"}],
  "x":xb("2139091116498759937","NousResearch")},
 {"id":"google-gemini-3-8-3-6-flash-price-doubles-jan-1","date":"2027-01-01","category":"pricing","company":"Google","impact":"notable",
  "headline":"Google's paid API prices for Gemini 3.8 Flash and Gemini 3.6 Flash double as introductory pricing ends",
  "explainer":"If a bot or app you run pays to use Gemini 3.8 Flash or Gemini 3.6 Flash through Google's API, each request now costs twice as much in token charges as it did through Dec 31, 2026. Starting Jan 1, 2027, the standard paid price is $1.50 per million input tokens and $7.50 per million output tokens (previously $0.75 and $3.75); Google's free API tier still lists free input and output for Gemini 3.8 Flash.",
  "source_url":"https://aistudio.google.com/docs/pricing","source_name":"Google AI Studio pricing"},
 {"id":"microsoft-mai-cyber-2-flash-mdash","date":"2026-12-31","category":"model release","company":"Microsoft","impact":"minor",
  "headline":"Microsoft makes its MAI Cyber 2 Flash security model available in MDASH in three regions",
  "explainer":"Everyday Microsoft and Copilot apps don't change; this is a security model for organizations that use Microsoft's MDASH preview to find weaknesses in their software. It is available in Japan East, France Central and West US, and Microsoft says its internal tests found it near GPT-6 Cyber at finding vulnerabilities, at about 11% of the model inference cost.",
  "source_url":"https://www.microsoft.com/en-us/security/blog/2026/12/31/changing-the-economics-of-agentic-cybersecurity-with-mai-cyber-2-flash/","source_name":"Microsoft Security Blog",
  "x":xb("2138784562813579617","MicrosoftAI")},
 {"id":"zapier-security-incident-zap-credentials","date":"2026-12-31","category":"industry","company":"Zapier","impact":"notable",
  "headline":"Zapier says an intruder accessed customer records and automation settings; typed-in keys should be replaced",
  "explainer":"If you ever typed an API key or password directly into a Zapier automation step, including in paused or deleted Zaps, Zapier says to treat it as exposed, revoke it and replace it. An intruder used an employee's account to query customer records and Zap settings between March 30 and July 27, 2026; Zapier says it has so far found no evidence that credentials stored through its standard App Connections were affected.",
  "source_url":"https://help.zapier.com/hc/en-us/articles/51564498263181-Security-Bulletin-December-31-2026-Unauthorized-access-to-internal-analytics-tool","source_name":"Zapier Help Center",
  "x":xb("2138762458269413532","zapier")},
 {"id":"openclaw-2026-12-24-plugin-review-memory-history","date":"2026-12-31","category":"feature","company":"OpenClaw","impact":"notable",
  "headline":"OpenClaw update lets you review plugin installs in chat and restore earlier saved notes",
  "explainer":"If you use OpenClaw, you now get a review card before a plugin or skill you ask for is installed, so you can approve it first. The 2026.12.24 update also lets you restore earlier versions of saved Knowledge pages, find older chats even with partial words or typos, and keep your chats if a failed upgrade is rolled back.",
  "source_url":"https://x.com/openclaw/status/2138743129520116167","source_name":"@openclaw on X",
  "more_sources":[{"label":"OpenClaw release notes on GitHub","url":"https://github.com/openclaw/openclaw/releases/tag/v2026.12.24"}],
  "x":xb("2138743129520116167","openclaw")},
 {"id":"huggingface-agentic-resource-discovery-banyan","date":"2026-12-31","category":"feature","company":"Hugging Face","impact":"minor",
  "headline":"Hugging Face releases Agentic Resource Discovery 1.0 and Banyan, which connects AI agents to public data",
  "explainer":"If your AI assistant supports MCP (a standard way to connect outside tools), you can connect it for free, with no API key, to Banyan so it can look up live public statistics. Banyan covers more than 125,000 public data variables from publishers such as the SEC, the World Bank, Eurostat and the US Census.",
  "source_url":"https://huggingface.co/blog/agentic-resource-discovery","source_name":"Hugging Face"},
]
have={i['id'] for i in d['items']}
for it in new: assert it['id'] not in have, it['id']
d['items']=new+d['items']
d['items'].sort(key=lambda i:i['date'],reverse=True)
json.dump(d,open(P,'w'),ensure_ascii=False,indent=2); open(P,'a').write('\n')
print('refreshed',n,'added',len(new),'total',len(d['items']))
