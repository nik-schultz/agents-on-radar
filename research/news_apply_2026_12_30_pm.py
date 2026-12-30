import json,re
P='data/news.json'
d=json.load(open(P))
raw=json.load(open('research/news_x_2026_12_30_pm.json.txt'))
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
    x.update(likes=pm['like_count'],reposts=pm.get('retweet_count',pm.get('repost_count')),views=pm['impression_count'],measured_at=m); n+=1
def xb(pid,author,kind):
    p=posts[pid];pm=p['public_metrics']
    return {"url":f"https://x.com/{author}/status/{pid}","author":"@"+author,"kind":kind,"likes":pm['like_count'],"reposts":pm.get('retweet_count',pm.get('repost_count')),"views":pm['impression_count'],"posted_at":p['created_at'][:10],"measured_at":m}
new=[
 {"id":"tencent-xiaoyuan-personal-agent-app","date":"2026-12-29","category":"agent launch","company":"Tencent","impact":"notable",
  "headline":"Tencent launches Xiaoyuan, a personal AI assistant app that orders food, books tables and calls a car",
  "explainer":"Another big tech company now sells an assistant that does errands instead of just chatting: in China, Tencent's Xiaoyuan can book restaurants, order delivery, hail a ride, plan trips, manage meetings and remind you later, and it asks you to confirm before it orders or places a call. It is free on iPhone (since Dec 25) and Android (Dec 29) in China, but you still need an invite code to get in.",
  "source_url":"https://tech.ifeng.com/c/8zFxtYze0Os","source_name":"IT Home (via ifeng)",
  "more_sources":[{"label":"Xiaoyuan (Tencent)","url":"https://xy.tencent.com/"},{"label":"Agent Log","url":"https://theagentlog.com/updates/2026-12-29-tencent-xiaoyuan/"}],
  "x":xb("2137864501915738350","poezhao0605","coverage")},
 {"id":"house-hearing-ai-ceos-feb-9","date":"2026-12-29","category":"industry","company":"US Congress","impact":"notable",
  "headline":"US House committee calls Altman, Amodei, Pichai, Zuckerberg and Musk to an AI hearing on Feb 9",
  "explainer":"Nothing changes in your AI apps yet, but this is where US rules for assistants and agents may start to take shape: the heads of OpenAI, Anthropic, Google, Meta and SpaceX (xAI's parent) are named as witnesses before the House Energy and Commerce Committee on Feb 9, 2027. Incoming chairman Frank Pallone says the goal is 'strong, enforceable guardrails' for AI.",
  "source_url":"https://democrats-energycommerce.house.gov/media/press-releases/pallone-announces-february-9-hearing-ai-ceos","source_name":"House Energy and Commerce Democrats",
  "more_sources":[{"label":"Politico","url":"https://www.politico.com/news/2026/12/29/house-democrats-ai-ceos-hearing-01229229"},{"label":"USA Today","url":"https://www.usatoday.com/story/news/politics/2026/12/30/elon-musk-sam-altman-congress-ai-hearing/93422085007/"}],
  "x":xb("2137936556459508129","FrankPallone","official")},
 {"id":"stepfun-step-code-desktop","date":"2026-12-28","category":"agent launch","company":"StepFun","impact":"notable",
  "headline":"StepFun launches Step Code Desktop, a coding agent that works for hours and publishes a site in one command",
  "explainer":"If you build small websites or tools by describing them, Step Code is a new desktop app (Mac and Windows, plus a terminal version) that keeps working on a task for hours, splits changes across helper agents, and can publish a finished static site to a shareable link with one command. It runs on StepFun's Step 5 model through a Step Plan subscription or your own API key, and StepFun is handing out free credits through Dec 31.",
  "source_url":"https://platform.stepfun.ai/step-code","source_name":"StepFun",
  "more_sources":[{"label":"Step Code docs","url":"https://platform.stepfun.ai/docs/en/step-code/overview"},{"label":"Agent Log","url":"https://theagentlog.com/"}],
  "x":xb("2137562420566806965","StepFun_ai","official")},
]
ids={i['id'] for i in d['items']}
assert not any(x['id'] in ids for x in new)
for it in new:
    idx=next(k for k,i in enumerate(d['items']) if i['date']<=it['date'])
    if it['date']=='2026-12-29':
        # after existing Dec 30 items, ahead of older Dec 29 ones
        pass
    d['items'].insert(idx,it)
json.dump(d,open(P,'w'),indent=2,ensure_ascii=False); open(P,'a').write('\n')
B='scripts/build.py'; s=open(B).read()
for name,val in [("StepFun",'("SF", "#7a6cff")'),("US Congress",'("UC", "#3c5aa6")')]:
    if f'"{name}":' not in s.split('NEWS_CO = {',1)[1].split('}',1)[0] if False else f'"{name}": (' not in s:
        s=s.replace('NEWS_CO = {','NEWS_CO = {'+f'"{name}": {val}, ',1)
open(B,'w').write(s)
print('refreshed',n,'total',len(d['items']))
