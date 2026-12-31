import json,re
P='data/news.json'
d=json.load(open(P))
raw=json.load(open('research/news_x_2026_12_31_pm.json.txt'))
m=raw['measured_at']
posts={p['id']:p for r in raw['responses'] for p in r.get('data',[])}
n=0
for i in d['items']:
    x=i.get('x')
    if not x or i['date']<'2026-12-17': continue
    pid=re.search(r'status/(\d+)',x['url']).group(1)
    p=posts.get(pid)
    if not p: continue
    pm=p['public_metrics']
    x.update(likes=pm['like_count'],reposts=pm.get('retweet_count',pm.get('repost_count')),views=pm['impression_count'],measured_at=m); n+=1
def xb(pid,author,kind='official'):
    p=posts[pid];pm=p['public_metrics']
    return {"url":f"https://x.com/{author}/status/{pid}","author":"@"+author,"kind":kind,"likes":pm['like_count'],"reposts":pm.get('retweet_count',pm.get('repost_count')),"views":pm['impression_count'],"posted_at":p['created_at'][:10],"measured_at":m}
new=[
 {"id":"claude-umber-finch-class-action","date":"2026-12-30","category":"industry","company":"Anthropic","impact":"notable",
  "headline":"Two Claude subscribers sue Anthropic over the hidden Umber Finch device check in Claude Desktop",
  "explainer":"If you used Claude Desktop on a Free, Pro, Max or Ultra plan between Dec 15 and 27, you may fall within a proposed class action filed Dec 30 that accuses Anthropic of secretly inspecting users' computers; it's only a proposed case so far, so there is nothing to sign up for or claim yet. Anthropic says the hidden code was a fraud-prevention test on fewer than 10% of accounts, while admitting the code was broader than the test needed.",
  "source_url":"https://www.tomshardware.com/tech-industry/artificial-intelligence/claude-users-sue-anthropic-over-hidden-umber-finch-scanning-software-that-functioned-as-spyware-proposed-classes-cover-free-pro-max-and-ultra-accounts-checked-between-december-15-and-27","source_name":"Tom's Hardware"},
 {"id":"spacex-claude-distillation-grok-report","date":"2026-12-30","category":"industry","company":"xAI","impact":"notable",
  "headline":"Report says SpaceX engineers used Anthropic's Claude to help train Grok; Musk disputes the story",
  "explainer":"Nothing changes in Grok, Grok Bot or Claude for you today, but the New York Times reports SpaceX engineers used Claude's answers to help train Grok's coding skills, and that SpaceX and Tesla staff were cut off from Claude in November after Anthropic complained. Elon Musk called the Times report half-truths; the Times says some staff have their Claude access back, but people who train Grok are cut off permanently.",
  "source_url":"https://www.forbes.com/sites/maryroeloffs/2026/12/30/spacex-engineers-caught-secretly-training-grok-on-anthropics-claude-report-says/","source_name":"Forbes",
  "more_sources":[{"label":"Elon Musk on X","url":"https://x.com/elonmusk/status/2138338069463912780"}],
  "x":xb("2138338069463912780","elonmusk")},
 {"id":"south-korea-ai-caller-hang-up-guidelines","date":"2026-12-30","category":"industry","company":"South Korea","impact":"notable",
  "headline":"South Korea lets public call center staff hang up on AI agents that won't identify themselves or keep calling",
  "explainer":"If your bot makes phone calls for you, have it say up front that it's an AI calling on your behalf and why: South Korea's new guidelines let public call center staff end calls from AI assistants that don't identify themselves, call three or more times about the same thing, run too long or use abusive language. People using these assistants are also asked to state their purpose clearly and come on the line themselves when staff need to check their identity.",
  "source_url":"https://en.yna.co.kr/view/AEN20261230004800315","source_name":"Yonhap News Agency"},
]
have={i['id'] for i in d['items']}
for it in new: assert it['id'] not in have, it['id']
d['items']=new+d['items']
d['items'].sort(key=lambda i:i['date'],reverse=True)
json.dump(d,open(P,'w'),ensure_ascii=False,indent=2); open(P,'a').write('\n')
print('refreshed',n,'added',len(new),'total',len(d['items']))
