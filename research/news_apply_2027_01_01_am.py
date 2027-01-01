import json,re
P='data/news.json'
d=json.load(open(P))
raw=json.load(open('research/news_x_2027_01_01_am.json.txt'))
m=raw['measured_at']
posts={p['id']:p for r in raw['responses'] for p in r.get('data',[])}
n=0
for i in d['items']:
    x=i.get('x')
    if not x or i['date']<'2026-12-17': continue
    p=posts.get(re.search(r'status/(\d+)',x['url']).group(1))
    if not p: continue
    pm=p['public_metrics']
    x.update(likes=pm['like_count'],reposts=pm['repost_count'],views=pm['impression_count'],measured_at=m); n+=1
def xb(pid,author,kind='official'):
    p=posts[pid];pm=p['public_metrics']
    return {"url":f"https://x.com/{author}/status/{pid}","author":"@"+author,"kind":kind,"likes":pm['like_count'],"reposts":pm['repost_count'],"views":pm['impression_count'],"posted_at":p['created_at'][:10],"measured_at":m}
g=[i for i in d['items'] if i['id']=='xai-grok-5-limited-beta'][0]
g.update(impact='major',
 headline="SpaceXSI launches Grok 5 in beta, its new flagship model, at $2/$6 per million API tokens (half off during the beta)",
 explainer="Most people can't use Grok 5 yet: it's a beta you apply to join at grok.com, and on the API it's limited to selected enterprise teams for now, so the Grok you use today doesn't change until it opens more widely. SpaceXSI says it beats every public model on its own SpaceX and Tesla engineering tests; on the independent Artificial Analysis index it scores 60, behind Claude Opus 5.6 (65) and GPT-6.3 Astra (61). API list price is $2 per million input tokens and $6 per million output tokens, 50% off during the beta.",
 source_url="https://x.ai/news/grok-5",source_name="SpaceXSI",
 more_sources=[{"label":"SpaceXSI API models & pricing","url":"https://docs.x.ai/docs/models"},{"label":"SiliconANGLE","url":"https://siliconangle.com/2026/12/31/spacexsi-opens-grok-5-beta-claiming-top-results-on-spacex-and-tesla-engineering-tests/"},{"label":"Elon Musk on X","url":"https://x.com/elonmusk/status/2138440381725319215"}],
 x=xb("2138737888007487986","SpaceXSI"))
new=[
 {"id":"anthropic-claude-chat-titles-shared-with-sift","date":"2026-12-31","category":"industry","company":"Anthropic","impact":"notable",
  "headline":"Anthropic says Claude sent chat titles, and in some cases phone location, to its fraud-prevention vendor Sift",
  "explainer":"If you use Claude on the web, in Claude Desktop or on your phone, your chat, project and artifact titles (which can quote your prompts word for word) were sent to Anthropic's fraud-detection vendor Sift going back to June 2024; update the Claude mobile app to version 1.260709 or later and restart Claude Desktop. Anthropic says full conversations weren't shared and Sift is deleting the data; its engineering head apologized on X for this and a second privacy incident and promised privacy principles and a vendor audit.",
  "source_url":"https://support.claude.com/en/articles/19350237-chat-titles-and-location-data-erroneously-shared-with-our-fraud-prevention-provider","source_name":"Claude Help Center",
  "more_sources":[{"label":"Anthropic on X","url":"https://x.com/AnthropicAI/status/2138823724597948788"}],
  "x":xb("2138823724597948788","AnthropicAI")},
 {"id":"openai-codex-app-git-diffs-analytics-off-bug","date":"2026-12-31","category":"industry","company":"OpenAI","impact":"notable",
  "headline":"OpenAI says a Codex app bug sent users' code changes to its servers even with analytics turned off",
  "explainer":"If you use the Codex app with analytics switched off, a bug since June still sent your local code changes (Git diffs) to OpenAI's servers after each turn; OpenAI says it has turned that off and now discards those events, so there's nothing you need to do. It says the data went unused, your training opt-out was still respected, and it will audit Codex and publish the list of analytics it collects when the setting is on.",
  "source_url":"https://x.com/thsottiaux/status/2138705110570336332","source_name":"@thsottiaux (OpenAI Codex) on X",
  "x":xb("2138705110570336332","thsottiaux")},
 {"id":"river-ai-river-1-base-open-model","date":"2026-12-31","category":"model release","company":"River AI","impact":"minor",
  "headline":"Startup River AI open-sources River-1-Base, a 2.66-trillion-parameter model it says it trained in 60 days",
  "explainer":"Nothing changes in the apps you use today: River-1-Base is a raw base model for developers to fine-tune, not a chatbot. River says it beats DeepSeek-V4-Pro-Base on 18 benchmarks and cost about $7.5 million in GPU time to train, which could mean more capable free and open models for bot builders later.",
  "source_url":"https://siliconangle.com/2026/12/31/river-ai-releases-cutting-edge-river-1-base-model-developed-in-60-days/","source_name":"SiliconANGLE"},
]
have={i['id'] for i in d['items']}
for it in new: assert it['id'] not in have, it['id']
d['items']=new+d['items']
d['items'].sort(key=lambda i:i['date'],reverse=True)
json.dump(d,open(P,'w'),ensure_ascii=False,indent=2); open(P,'a').write('\n')
# pricing
PP='data/ai-pricing.json'; pr=json.load(open(PP))
api=pr['api']; k=[j for j,x in enumerate(api) if x.get('model')=='grok-4.7'][0]
if not any(x.get('model')=='grok-5-beta' for x in api):
    row=dict(api[k]); row.pop('cached_input',None)
    row.update(model='grok-5-beta',tier='flagship',input=2,output=6,note="List price; 50% off during the beta ($1.00 / $3.00). API access is limited to selected enterprise teams during the beta; 576K context.",source_url="https://docs.x.ai/docs/models",checked_on="2027-01-01")
    api.insert(k,row)
json.dump(pr,open(PP,'w'),ensure_ascii=False,indent=2); open(PP,'a').write('\n')
# NEWS_CO
B='scripts/build.py'; s=open(B).read()
if '"River AI"' not in s: s=s.replace('NEWS_CO = {','NEWS_CO = {"River AI": ("RA", "#5fd3c6"), ',1); open(B,'w').write(s)
print('refreshed',n,'added',len(new),'total',len(d['items']))
