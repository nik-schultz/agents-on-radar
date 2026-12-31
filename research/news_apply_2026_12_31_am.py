import json,re
P='data/news.json'
d=json.load(open(P))
raw=json.load(open('research/news_x_2026_12_31_am.json.txt'))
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
 {"id":"xai-grok-5-limited-beta","date":"2026-12-31","category":"model release","company":"xAI","impact":"notable",
  "headline":"Elon Musk says Grok 5 is now in beta for a small group of users",
  "explainer":"Most Grok users still don't have access to Grok 5: Elon Musk says only a select number of users are testing the beta to give feedback on rough edges. He claims the model beats all publicly released frontier models on some internal Tesla and SpaceX engineering benchmarks; his post gives no date for a wider release.",
  "source_url":"https://x.com/elonmusk/status/2138440381725319215","source_name":"Elon Musk on X",
  "x":xb("2138440381725319215","elonmusk")},
 {"id":"grok-bot-merchant-product-catalogs","date":"2026-12-30","category":"feature","company":"xAI","impact":"notable",
  "headline":"Grok Bot lets online stores add their product catalogs so it can recommend them to shoppers",
  "explainer":"If you ask Grok Bot to find or buy something, it may now show you products from stores that have added their catalogs, and people who run an online store can connect theirs through a merchant portal. Store owners claim their site with a work email and can allow Grok Bot to browse it; the bot's requests are signed so websites can recognize them.",
  "source_url":"https://x.com/bot/status/2138395103580532913","source_name":"Grok Bot on X",
  "more_sources":[{"label":"Grok Bot merchant page","url":"https://grok.com/bot-shopping-partner"}],
  "x":xb("2138395103580532913","bot")},
 {"id":"alibaba-qwen-audio-4","date":"2026-12-30","category":"model release","company":"Alibaba","impact":"notable",
  "headline":"Alibaba releases Qwen-Audio-4 voice models that can listen while talking and working on tasks",
  "explainer":"Voice assistants built with Alibaba's new Qwen-Audio-4 can let you interrupt, add details or cancel a task while they are still working, because the live model listens and speaks at the same time. The three models cover live conversation, transcription in 153 languages and speech generation in 138 languages, and are offered through Alibaba's QwenCloud API.",
  "source_url":"https://technode.com/2026/12/30/alibaba-launches-qwen-audio-4-models-trained-partly-on-its-own-ai-chips/","source_name":"TechNode",
  "more_sources":[{"label":"QwenCloud","url":"https://www.qwencloud.com/models/qwen-audio-4-live"},{"label":"MarkTechPost","url":"https://www.marktechpost.com/2026/12/31/qwen-audio-4-live-asr-tts/"}],
  "x":xb("2138470285439598687","Alibaba_Qwen")},
]
ids={i['id'] for i in d['items']}
assert not any(x['id'] in ids for x in new)
for it in reversed(new):
    idx=next((k for k,i in enumerate(d['items']) if i['date']<=it['date']),len(d['items']))
    d['items'].insert(idx,it)
dates=[i['date'] for i in d['items']]
assert dates==sorted(dates,reverse=True)
with open(P,'w') as f:
 json.dump(d,f,indent=2,ensure_ascii=False);f.write('\n')
print('refreshed',n,'total',len(d['items']))
print([i['id'] for i in d['items'][:6]])
