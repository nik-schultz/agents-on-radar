import json
P='data/news.json'; d=json.load(open(P)); it=d['items']
mv=[i for i in it if i['id'] in ('house-hearing-ai-ceos-feb-9','tencent-xiaoyuan-personal-agent-app')]
it=[i for i in it if i not in mv]
last=max(k for k,i in enumerate(it) if i['date']=='2026-12-29')
it[last+1:last+1]=mv
d['items']=it
json.dump(d,open(P,'w'),indent=2,ensure_ascii=False); open(P,'a').write('\n')
