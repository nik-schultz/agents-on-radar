"""Dec 11 AM news run (covers Thu Dec 10 ~2:35 PM CT through Fri Dec 11 ~6:40 AM CT):
add 5 items, refresh X numbers for items dated since Nov 26 + the 4 new X blocks.
Raw responses: research/x_news_measure_b1..b2_2026_12_11_am.json.txt + x_news_search1..5_2026_12_11_am.json.txt, local only."""
import json, glob
MEASURED = '2026-12-11T12:34:00Z'
pm = {}
for RAW in sorted(glob.glob('research/x_news_measure_*_2026_12_11_am.json.txt')):
    txt = open(RAW).read(); txt = txt[txt.index('{"data"'):]
    raw, _ = json.JSONDecoder(strict=False).raw_decode(txt)
    pm.update({p['id']: p['public_metrics'] for p in raw['data']})
print('measured', len(pm))
def xb(url, author, kind, posted):
    pid = url.rsplit('/', 1)[1]; m = pm[pid]
    return {"url": url, "author": author, "kind": kind, "likes": m['like_count'], "reposts": m.get('repost_count', m.get('retweet_count')),
            "views": m['impression_count'], "posted_at": posted, "measured_at": MEASURED}
D = "2026-12-10"
new = [
 {"id": "grok-bot-apple-watch", "date": D, "category": "feature", "company": "xAI", "impact": "notable",
  "headline": "Grok Bot comes to Apple Watch, so you can call your bot from your wrist",
  "explainer": "If you use Grok Bot on an iPhone, update the app and you can start a voice call with your bot from your Apple Watch, read its answers as text on the watch, and mute or hang up from there. 9to5Mac says it sounds like CarPlay could come next.",
  "source_url": "https://9to5mac.com/2026/12/10/apple-watch-keeps-getting-smarter-as-grok-bot-arrives/", "source_name": "9to5Mac",
  "x": xb("https://x.com/bot/status/2131129663707898296", "@bot", "official", D)},
 {"id": "google-intelligent-eyewear-on-sale", "date": D, "category": "feature", "company": "Google", "impact": "notable",
  "headline": "Google's Gemini glasses from Warby Parker and Gentle Monster go on sale in the US and South Korea",
  "explainer": "If you'd like Gemini help without pulling out your phone, you can now buy Google's intelligent eyewear (built with Samsung) online or in Warby Parker and Gentle Monster stores, from $395 (Warby Parker) or $449 (Gentle Monster): say \"Hey Gemini\" to ask about what you're looking at, add things to a list, get live translation in more than 70 languages, walking or driving directions in your ear, calls and spoken notifications. They need an 18+ Google account and work with Pixel and Samsung phones and iPhones.",
  "source_url": "https://blog.google/innovation-and-ai/technology/xr-ar/google-intelligent-eyewear-on-shelf/", "source_name": "Google blog",
  "more_sources": [{"label": "Samsung Newsroom US", "url": "https://news.samsung.com/us/samsung-announces-u-s-release-intelligent-eyewear-bringing-smart-way-world/"},
                   {"label": "Google blog: pre-order post with prices (Nov 12)", "url": "https://blog.google/innovation-and-ai/technology/xr-ar/google-intelligent-eyewear-collections-pre-order/"}],
  "x": xb("https://x.com/Google/status/2131128559779614918", "@Google", "official", D)},
 {"id": "chatgpt-images-order-gifts", "date": D, "category": "feature", "company": "OpenAI", "impact": "notable",
  "headline": "ChatGPT can now turn pictures you make into printed gifts you order right from the chat (US)",
  "explainer": "If you make pictures with ChatGPT Images in the US, a Shop button (the shopping bag on mobile) now lets you put a new design on a product, preview it and check out with Fourthwall, which prints and ships it and shows a delivery estimate. It only works for images made in that chat (upload an older one and ask ChatGPT to recreate it), not every product type is supported yet, and the release notes don't list prices.",
  "source_url": "https://help.openai.com/en/articles/6825453-chatgpt-release-notes", "source_name": "ChatGPT release notes"},
 {"id": "instinct-leaves-whatsapp-dec-14", "date": D, "category": "industry", "company": "Instinct", "impact": "notable",
  "headline": "Instinct's AI agent leaves WhatsApp on December 14 in most countries as Meta shuts out rival assistants",
  "explainer": "If you use the Instinct agent through WhatsApp outside Europe, Brazil and Turkey, it stops working there on December 14, so switch to its new Android app (an iPhone app is in early access), RCS texting in the US, Telegram, Signal or iMessage; Instinct says your memory, connected accounts and ongoing tasks move with you. Meta told Engadget that general-purpose AI assistants aren't allowed on the WhatsApp Business API, and the UK competition regulator opened an investigation into the policy this week.",
  "source_url": "https://www.engadget.com/2342919/meta-is-banning-instinct-from-whatsapp-in-the-us-and-most-other-countries-founder-says/", "source_name": "Engadget",
  "more_sources": [{"label": "TechCrunch", "url": "https://techcrunch.com/2026/12/10/ai-agent-instinct-rolls-out-its-own-app-ahead-of-whatsapp-removal/"}],
  "x": xb("https://x.com/noahrshinn/status/2131117076299579729", "@noahrshinn", "official", D)},
 {"id": "anthropic-risk-update-pretraining-delay", "date": D, "category": "industry", "company": "Anthropic", "impact": "notable",
  "headline": "Anthropic holds off training its next frontier Claude model until January and raises its AI risk ratings",
  "explainer": "If you're waiting for the next big Claude model, expect it later: Anthropic says it has delayed pretraining its next frontier model until January (and will wait longer if it isn't satisfied) while it tightens security around model weights and improves alignment, though smaller research and work on existing models continue. Its updated risk assessment, prompted by an internal model it calls \"Model 7\" that it says is substantially more capable, now rates catastrophic risk from misalignment \"low\" but higher than in August, and risk from AI automating AI research \"uncertain\" instead of \"low\".",
  "source_url": "https://www.anthropic.com/news/risk-report-updates", "source_name": "Anthropic",
  "x": xb("https://x.com/AnthropicAI/status/2131186019987063040", "@AnthropicAI", "official", "2026-12-11")},
]
Dd = json.load(open('data/news.json')); items = Dd['items']
have = {i['id'] for i in items}
add = [n for n in new if n['id'] not in have]
print('skipped dup', [n['id'] for n in new if n not in add])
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
print('added', len(add), 'refreshed existing', refreshed)
# Today picks (applied separately after checking the automatic fill, which repeated Dec 10's Claude Duet and Muse picks)
# T['days']['2026-12-11'] = {'picks': ['grok-bot-apple-watch','instinct-leaves-whatsapp-dec-14','chatgpt-images-order-gifts']}
