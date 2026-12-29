"""Dec 29 AM news run: add 3 items, refresh X numbers on items dated >= 2026-12-08.
Raw X response: research/x_news_measure_2026_12_29_am.json.txt (local only)."""
import json,re
p='data/news.json'; raw=open(p).read()
doc=json.loads(raw); d=doc['items']; a=json.load(open('research/news_am_2026_12_29_apply.json'))
ids={i['id'] for i in d}; n=0
for i in d:
    x=i.get('x')
    if x and '/status/' in x.get('url',''):
        pid=re.split(r'[?/]',x['url'].split('/status/')[1])[0]
        if pid in a['refresh']:
            x.update(a['refresh'][pid]); x['measured_at']=a['measured_at']; n+=1
new=[i for i in a['newItems'] if i['id'] not in ids]
d[:0]=new
d.sort(key=lambda i:i['date'],reverse=True)
m=re.match(r'\{\s*\n( *)"',raw); ind=len(m.group(1)) if m else 2
open(p,'w').write(json.dumps(doc,indent=ind,ensure_ascii=False)+'\n')
print('refreshed',n,'added',len(new),'total',len(d),'indent',ind)
