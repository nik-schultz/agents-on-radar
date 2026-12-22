"""Dec 22 AM news run (covers Mon Dec 21 ~2:30 PM CT through Tue Dec 22 ~6:30 AM CT, plus Shopify Shell dated Dec 21 which earlier runs missed):
add 3 items (no MAJOR), refresh X numbers on items dated >= 2026-12-07.
Raw responses: research/x_news_measure_b1..b2_2026_12_22_am.json.txt, local only."""
import json, glob, re
MEASURED = '2026-12-22T12:35:29Z'
def load(f):
    t = open(f).read(); return json.JSONDecoder(strict=False).raw_decode(t[t.index('{'):])[0]
pm = {}
for f in sorted(glob.glob('research/x_news_measure_b*_2026_12_22_am.json.txt')):
    for p in load(f).get('data', []):
        pm[p['id']] = p['public_metrics']
def xb(url, author, kind, posted):
    pid = url.rsplit('/', 1)[1]; m = pm[pid]
    return {"url": url, "author": author, "kind": kind, "likes": m['like_count'], "reposts": m['repost_count'],
            "views": m['impression_count'], "posted_at": posted, "measured_at": MEASURED}

new = [
 {"id": "kimi-k3-2-flash", "date": "2026-12-22", "category": "model release", "company": "Moonshot", "impact": "notable",
  "headline": "Moonshot releases Kimi K3.2 Flash, a faster, cheaper Kimi model for everyday work that reads images and video",
  "explainer": "If you use Kimi (Kimi.ai, the Kimi app, Kimi Work or Kimi Code), a new faster model, Kimi K3.2 Flash, is rolling out to you for everyday tasks, and it can take in images and video and up to 1 million tokens of context. Moonshot says it is built for speed and cost efficiency, while its flagship K3.1 Pro is still stronger on harder tasks; API access and open weights are promised in the coming weeks, with a planned API price of $0.30 per million input tokens and $1.20 per million output tokens.",
  "source_url": "https://www.kimi.ai/blog/kimi-k3-2-flash", "source_name": "Kimi blog",
  "more_sources": [{"label": "The Verge", "url": "https://www.theverge.com/ai-artificial-intelligence/1060860/chinas-moonshot-ai-releases-an-affordable-kimi-k3-model"},
                   {"label": "TechNode", "url": "https://technode.com/2026/12/22/moonshot-ai-launches-kimi-k3-2-flash-with-support-for-huawei-and-alibaba-chips/"}],
  "x": xb("https://x.com/Kimi_Moonshot/status/2135195945151471724", "@Kimi_Moonshot", "official", "2026-12-22")},
 {"id": "gemini-connected-apps-india", "date": "2026-12-22", "category": "feature", "company": "Google", "impact": "notable",
  "headline": "Google brings Connected Apps to AI Mode in Search and the Gemini app in India, starting with 8 apps including bigbasket, Zepto and Swiggy Instamart",
  "explainer": "If you use Google's AI Mode in Search or the Gemini app in India, you can now link apps like bigbasket, Swiggy Instamart and Zepto and ask, for example, \"@bigbasket add everything I'll need for a Christmas party\" to build a grocery cart with live rupee prices right in the chat. The rollout starts in English with 8 apps: those three grocery services, Urban Company, Canva, Adobe, YouTube Music and Calm (Calm is in AI Mode only for now); connecting is optional, and you check out and pay in the partner's own app or website.",
  "source_url": "https://blog.google/intl/en-in/products/bringing-connected-apps-to-ai-mode-in-search-and-the-gemini-app-in-india/", "source_name": "Google India blog",
  "x": xb("https://x.com/ishanagarwal24/status/2135285024601874610", "@ishanagarwal24", "coverage", "2026-12-22")},
 {"id": "shopify-shell", "date": "2026-12-21", "category": "agent launch", "company": "Shopify", "impact": "notable",
  "headline": "Shopify launches Shell, an experimental app where a team of AI agents builds custom software for a business",
  "explainer": "If you run a Shopify store, you can now use Shell, included with every Shopify plan on Mac and the web, to describe what your business needs and have a team of AI agents build custom apps, store pages and automations on top of your live store data. You can start from a new idea or an existing store, with starting blueprints for services, memberships, digital products and courses; changes are saved as drafts for you to review before they go live, and Shopify says it is an early product, so expect fast updates and rough edges.",
  "source_url": "https://www.shopify.com/news/introducing-shell", "source_name": "Shopify news",
  "more_sources": [{"label": "The Next Web", "url": "https://thenextweb.com/news/shopify-shell-ai-agents-custom-software-labs"}],
  "x": xb("https://x.com/tobi/status/2135028385739080110", "@tobi", "official", "2026-12-21")},
]
d = json.load(open('data/news.json'))
ids = {n['id'] for n in d['items']}
for n in new:
    assert n['id'] not in ids, n['id']
refreshed = 0; missing = []
for it in d['items']:
    x = it.get('x')
    if not x or it['date'] < '2026-12-07':
        continue
    pid = re.search(r'/status/(\d+)', x['url']).group(1)
    if pid not in pm:
        missing.append(it['id']); continue
    m = pm[pid]
    x['likes'], x['reposts'], x['views'], x['measured_at'] = m['like_count'], m['repost_count'], m['impression_count'], MEASURED
    refreshed += 1
d['items'] = new + d['items']
json.dump(d, open('data/news.json', 'w'), indent=1, ensure_ascii=False)
open('data/news.json','a').write('\n')
print('added', len(new), 'refreshed', refreshed, 'missing', missing, 'total', len(d['items']))
for n in new: print(n['id'], json.dumps(n.get('x')))
