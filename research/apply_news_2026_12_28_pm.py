import json,re
p='data/news.json'; raw=open(p).read()
d=json.loads(raw); a=json.load(open('research/news_pm_2026_12_28_apply.json'))
ids={i['id'] for i in d}
n=0
for i in d:
    x=i.get('x')
    if x and x.get('url'):
        pid=re.split(r'[?/]',x['url'].split('/status/')[1])[0]
        if pid in a['refresh']:
            x.update(a['refresh'][pid]); x['measured_at']=a['measured_at']; n+=1
new=[i for i in a['newItems'] if i['id'] not in ids]
d=new+d
d.sort(key=lambda i:i['date'],reverse=True)
m=re.match(r'\[\s*\n( *)\{',raw); ind=len(m.group(1)) if m else 2
open(p,'w').write(json.dumps(d,indent=ind if ind else 2,ensure_ascii=False)+'\n')
print('refreshed',n,'added',len(new),'total',len(d),'indent',ind)
