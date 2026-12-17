"""Dec 17 AM news run (covers Wed Dec 16 ~2:30 PM CT through Thu Dec 17 ~6:35 AM CT, plus two Dec 15 items missed earlier):
add 5 items (no MAJOR), refresh X numbers for items dated since Nov 26 + new X blocks; switch gemini-live-1-duplex-1 to the
more-engaged @Google announcing post. No model price change. Today picks: automatic unless overridden in today.json.
Raw responses: research/x_news_measure_b1..b2_2026_12_17_am.json.txt + x_news_search1..7_2026_12_17_am.json.txt, local only."""
import json, glob
MEASURED = '2026-12-17T12:33:00Z'
def load(f):
    t = open(f).read(); return json.JSONDecoder(strict=False).raw_decode(t[t.index('{'):])[0]
pm = {}
files = sorted(glob.glob('research/x_news_search*_2026_12_17_am.json.txt')) + sorted(glob.glob('research/x_news_measure_*_2026_12_17_am.json.txt'))
for f in files:
    for p in load(f).get('data', []):
        pm[p['id']] = p['public_metrics']
print('measured', len(pm))
def xb(url, author, kind, posted):
    pid = url.rsplit('/', 1)[1]; m = pm[pid]
    return {"url": url, "author": author, "kind": kind, "likes": m['like_count'], "reposts": m.get('repost_count', m.get('retweet_count')),
            "views": m['impression_count'], "posted_at": posted, "measured_at": MEASURED}
new = [
 {"id": "meta-muse-israel", "date": "2026-12-17", "category": "agent launch", "company": "Meta", "impact": "notable",
  "headline": "Meta's Muse AI agent launches in Israel in Hebrew, free on iPhone, Android, the web and WhatsApp",
  "explainer": "If you live in Israel, you can now use Meta's Muse AI agent for free (18 and over) in Hebrew on iPhone, Android, muse.ai and WhatsApp: it can send emails, book trips, fill in forms and track refunds for you, and it asks before it sends an email or makes a purchase. Meta partnered with local services such as Super-Pharm, Yad2, Ontopo, Gett and Moovit, and the launch came a day after Israel's Competition Tribunal ordered Meta not to further restrict rival AI agents on WhatsApp.",
  "source_url": "https://www.calcalistech.com/ctechnews/article/rjcfqzwb7g", "source_name": "Ctech (Calcalist)",
  "more_sources": [{"label": "Israel Hayom", "url": "https://www.israelhayom.com/2026/12/17/meta-launches-its-ai-agent-in-israel-including-on-whatsapp/"}],
  "x": xb("https://x.com/Calcalistech/status/2133470544871759985", "@Calcalistech", "coverage", "2026-12-17")},
 {"id": "meta-muse-video-2-image-2", "date": "2026-12-16", "category": "model release", "company": "Meta", "impact": "notable",
  "headline": "Meta releases Muse Video 2 and Muse Image 2, so Muse can now make and edit videos with sound and more realistic images",
  "explainer": "If you use Muse, you can now ask it to make and edit videos and pictures: Muse Video 2 makes clips up to 30 seconds with matching sound, can extend a clip or string several scenes into a longer story, and lets you change a specific moment just by describing it, while Muse Image 2 makes more realistic images. The new models are starting to roll out in Muse and also power image creation in Meta AI chats on WhatsApp, Messenger and Instagram plus new video effects in Instagram Stories and Edits; everything made carries Meta's invisible Content Seal watermark that labels it as AI-generated.",
  "source_url": "https://about.fb.com/news/2026/12/introducing-muse-image-2-muse-video-2-new-ai-features/", "source_name": "Meta Newsroom",
  "more_sources": [{"label": "TechCrunch", "url": "https://techcrunch.com/2026/12/16/metas-muse-can-now-make-images-and-videos-so-brace-for-holiday-ai-slop/"}],
  "x": xb("https://x.com/finkd/status/2133321305361613137", "@finkd", "official", "2026-12-16")},
 {"id": "gemini-agent-open-on-start", "date": "2026-12-16", "category": "feature", "company": "Google", "impact": "minor",
  "headline": "Gemini app adds an \"Open agent on start\" setting, so the new Gemini agent is the first thing you see",
  "explainer": "If you use the new Gemini agent, you can now make it open first whenever you launch the Gemini app by turning on \"Open agent on start\" in Settings. Gemini app lead Josh Woodward announced it with a screenshot after users asked for a way to make the agent their default; Google didn't say which platforms have it yet.",
  "source_url": "https://x.com/joshwoodward/status/2133435077417943283", "source_name": "Josh Woodward (Google) on X",
  "x": xb("https://x.com/joshwoodward/status/2133435077417943283", "@joshwoodward", "official", "2026-12-16")},
 {"id": "microsoft-copilot-grok-ga-default-jan-21", "date": "2026-12-15", "category": "feature", "company": "Microsoft", "impact": "notable",
  "headline": "Microsoft 365 Copilot opens xAI's Grok models to more work accounts, and the admin setting turns on by default January 21",
  "explainer": "If your job gives you Microsoft 365 Copilot, Grok may now appear in the model picker in Copilot Chat, Cowork, Word, Excel, PowerPoint and Copilot Studio (greyed out until your company turns it on). Grok is billed per use with Copilot Credits, so it only works once your IT admin sets up usage-based billing; Microsoft will switch the admin setting to \"All users\" on January 21, 2027 for companies that haven't chosen, it stays off by default for EU/EFTA customers, and Microsoft also started rolling out Mistral Large 4 in Copilot Cowork for Frontier program customers.",
  "source_url": "https://techcommunity.microsoft.com/blog/microsoft-copilot-blog/available-today-mistral-large-4-and-more-grok-availability-in-microsoft-copilot/4582112", "source_name": "Microsoft Copilot Blog",
  "more_sources": [{"label": "Message Center MC1595002 (archive)", "url": "https://mc.merill.net/message/MC1595002"}]},
 {"id": "amazon-alexa-amazon-photos", "date": "2026-12-15", "category": "feature", "company": "Amazon", "impact": "notable",
  "headline": "Alexa comes to the Amazon Photos app: describe a photo to find it, recap a trip, and make albums in seconds",
  "explainer": "If you keep your photos in Amazon Photos in the US with Prime or Alexa+, you can ask Alexa in the app to find pictures by describing them, recap a trip or your year, answer questions like \"Where did we hike last fall?\" from your own photos, and turn the results into albums, slideshows or shares with family. It's rolling out over the coming weeks on iOS and Android, works only on photos you've uploaded to Amazon Photos, and gives better results with People Grouping and Tagging turned on in settings.",
  "source_url": "https://www.aboutamazon.com/news/amazon-prime/how-to-use-amazon-photos-storage", "source_name": "Amazon",
  "more_sources": [{"label": "The Verge", "url": "https://www.theverge.com/tech/1057600/amazon-alexa-smart-assistant-photos-mobile-app-search"}],
  "x": xb("https://x.com/amazonnews/status/2132888121519800474", "@amazonnews", "official", "2026-12-15")},
]
Dd = json.load(open('data/news.json')); items = Dd['items']
have = {i['id'] for i in items}
add = [n for n in new if n['id'] not in have]
print('skipped dup', [n['id'] for n in new if n not in add])
for it in items:
    if it['id'] == 'gemini-live-1-duplex-1':
        it['x'] = xb("https://x.com/Google/status/2133291707957416059", "@Google", "official", "2026-12-16")
refreshed = 0
for it in items:
    x = it.get('x')
    if not x or x.get('measured_at') == MEASURED: continue
    pid = x['url'].rsplit('/', 1)[1].split('?')[0]
    if pid in pm:
        m = pm[pid]; x.update(likes=m['like_count'], reposts=m.get('repost_count', m.get('retweet_count')), views=m['impression_count'], measured_at=MEASURED); refreshed += 1
items[:0] = add
items.sort(key=lambda i: i['date'], reverse=True)
json.dump(Dd, open('data/news.json', 'w'), indent=1, ensure_ascii=False); open('data/news.json','a').write('\n')
print('added', len(add), 'refreshed existing', refreshed, 'total', len(items))
