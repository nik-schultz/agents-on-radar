
import json,re
P='data/news.json'
d=json.load(open(P))
raw=json.load(open('research/news_x_2026_12_30_am.json.txt'))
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
    x.update(likes=pm['like_count'],reposts=pm['retweet_count'] if 'retweet_count' in pm else pm['repost_count'],views=pm['impression_count'],measured_at=m); n+=1
def xb(pid,author,kind):
    p=posts[pid];pm=p['public_metrics']
    return {"url":f"https://x.com/{author}/status/{pid}","author":"@"+author,"kind":kind,"likes":pm['like_count'],"reposts":pm.get('retweet_count',pm.get('repost_count')),"views":pm['impression_count'],"posted_at":p['created_at'][:10],"measured_at":m}
new=[
 {"id":"alibaba-qwen-image-3-5","date":"2026-12-30","category":"model release","company":"Alibaba","impact":"notable",
  "headline":"Alibaba releases Qwen-Image-3.5, an image maker that keeps edits consistent over 100+ rounds",
  "explainer":"If you use AI to make or touch up pictures, Qwen-Image-3.5 lets you keep asking for changes (100+ rounds) without the rest of the image drifting, mix up to 10 reference photos, and get see-through backgrounds for logos and stickers. It runs on Alibaba's Qwen Cloud (no open weights) and costs about 1-2 cents per image made through the API.",
  "source_url":"https://qwen.ai/blog?id=qwen-image-3.5","source_name":"Qwen Blog",
  "more_sources":[{"label":"MarkTechPost","url":"https://www.marktechpost.com/2026/12/30/alibaba-qwen-image-3-5-image-editing-model/"}],
  "x":xb("2138184689110405281","Alibaba_Qwen","official")},
 {"id":"kimi-life-science-plugin","date":"2026-12-30","category":"feature","company":"Moonshot","impact":"notable",
  "headline":"Kimi adds a Life Science plugin with 20 research skills and 10+ science databases",
  "explainer":"If you use Kimi for school or lab research, you can now turn on a Life Science plugin in Kimi Work that looks things up in 10+ scientific databases and runs 20 ready-made research skills for you. It is an early release, and developers can also use it through Kimi Hosted Agents in the Kimi API.",
  "source_url":"https://www.kimi.ai/news/open-model-for-science","source_name":"Kimi",
  "x":xb("2138113841242529881","Kimi_Moonshot","official")},
 {"id":"four-states-sue-ai-labs-halt-high-risk-models","date":"2026-12-16","category":"industry","company":"US States","impact":"notable",
  "headline":"Four US states sue OpenAI, Anthropic, Google, Meta and others to pause 'high-risk' AI models",
  "explainer":"Nothing changes in your AI apps today, but if a court grants the states' request, new top models could be delayed until independent safety checks are in place. Rhode Island, Kentucky, New Mexico and New Hampshire filed the federal suit on Dec 16 asking for a halt to training high-risk models, court-appointed safety monitors and mandatory incident reports; the companies dispute the claims.",
  "source_url":"https://www.cnn.com/2026/12/16/business/states-sue-ai-companies","source_name":"CNN Business",
  "more_sources":[{"label":"Axios","url":"https://www.axios.com/2026/12/16/state-lawsuit-openai-anthropic-ai"},{"label":"NPR","url":"https://www.npr.org/2026/12/17/nx-s1-6081325/four-states-ai-safety-lawsuit-new-mexico-attorney-general-raul-torrez"}]},
]
ids={i['id'] for i in d['items']}
assert not any(x['id'] in ids for x in new)
d['items']=new[:2]+d['items']
# insert the missed Dec 16 item in date order
idx=next(k for k,i in enumerate(d['items']) if i['date']<= '2026-12-16')
d['items'].insert(idx,new[2])
json.dump(d,open(P,'w'),indent=2,ensure_ascii=False); open(P,'a').write('\n')
print('refreshed',n,'total',len(d['items']),'qwen x',new[0]['x'],'kimi x',new[1]['x'])
