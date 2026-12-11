"""Dec 11 PM news run (covers Fri Dec 11 ~6:40 AM CT through ~2:30 PM CT, plus Midjourney V9 from Dec 9, missed earlier):
add 5 items, refresh X numbers for items dated since Nov 26 + 3 new X blocks, pricing rows, Today picks.
Raw responses: research/x_news_measure_b1..b2_2026_12_11_pm.json.txt + x_news_search1..6_2026_12_11_pm.json.txt, local only."""
import json, glob
MEASURED = '2026-12-11T20:29:00Z'
pm = {}
for RAW in sorted(glob.glob('research/x_news_measure_*_2026_12_11_pm.json.txt')):
    txt = open(RAW).read(); txt = txt[txt.index('{"data"'):]
    raw, _ = json.JSONDecoder(strict=False).raw_decode(txt)
    pm.update({p['id']: p['public_metrics'] for p in raw['data']})
print('measured', len(pm))
def xb(url, author, kind, posted):
    pid = url.rsplit('/', 1)[1]; m = pm[pid]
    return {"url": url, "author": author, "kind": kind, "likes": m['like_count'], "reposts": m.get('repost_count', m.get('retweet_count')),
            "views": m['impression_count'], "posted_at": posted, "measured_at": MEASURED}
D = "2026-12-11"
new = [
 {"id": "gpt-6-3-astra", "date": D, "category": "model release", "company": "OpenAI", "impact": "major",
  "headline": "OpenAI releases GPT-6.3 Astra, its new flagship model, and it can now watch videos and listen to recordings you upload",
  "explainer": "If you pay for ChatGPT (Plus, Pro, Business, Edu or Enterprise), choose GPT-6.3 Astra from the model picker in Work or in Codex as it rolls out in stages: OpenAI says it's better at coding, design and long projects, and you can drop in a video or audio recording and ask what was said or what happened on screen (check important details against the original). Plus, Pro and Business users get 3x as much Astra use as with GPT-6.2 Astra, and API prices stay at $8 input / $40 output per million tokens.",
  "source_url": "https://openai.com/index/introducing-gpt-6-3-astra", "source_name": "OpenAI",
  "more_sources": [{"label": "ChatGPT release notes", "url": "https://help.openai.com/en/articles/6825453-chatgpt-release-notes"},
                   {"label": "OpenAI API changelog", "url": "https://developers.openai.com/api/docs/changelog"},
                   {"label": "The Verge", "url": "https://www.theverge.com/ai-artificial-intelligence/1054987/openai-gpt-6-3-astra"},
                   {"label": "CNBC", "url": "https://www.cnbc.com/2026/12/11/openai-announces-gpt-6point3-astra-its-latest-ai-model.html"}],
  "x": xb("https://x.com/OpenAI/status/2131466959531442389", "@OpenAI", "official", D)},
 {"id": "grok-bot-point-and-chat-mac", "date": D, "category": "feature", "company": "xAI", "impact": "notable",
  "headline": "Grok Bot on Mac can now look at whatever is on your screen: point it at a thread, a table or a calendar day and ask",
  "explainer": "If you use Grok Bot on a Mac, update to 1.11.1 and open Point and Chat from the menu bar or its keyboard shortcut to point your bot at anything on screen (a Slack thread, a table in a sheet, a day on your calendar) and ask about it or start work without switching apps. The same update lets you turn purchase auto-approve on or off just by asking in chat, adds street maps to Pages, and lets a bot edit a named Google Slides deck in place.",
  "source_url": "https://grok.com/product/bot/changelog", "source_name": "Grok release notes",
  "x": xb("https://x.com/bot/status/2131436802481467495", "@bot", "official", D)},
 {"id": "amex-offers-in-chatgpt", "date": D, "category": "feature", "company": "American Express", "impact": "notable",
  "headline": "US Amex cardholders can now find and add Amex Offers to their card inside ChatGPT",
  "explainer": "If you have an eligible US American Express card, connect the Amex plugin in ChatGPT and you can ask which offers fit something you're about to buy, read the details and add an offer to your card without leaving the chat; Amex says ChatGPT may also bring up relevant offers on its own while your account is connected. It adds to Resy restaurant booking and ChatGPT Wallet purchases with eligible Amex cards, which already work in ChatGPT.",
  "source_url": "https://9to5mac.com/2026/12/11/amex-offers-chatgpt-integration/", "source_name": "9to5Mac"},
 {"id": "gemini-4-cache-write-price-jan-12", "date": D, "category": "pricing", "company": "Google", "impact": "minor",
  "headline": "Google will start charging for cache writes on Gemini 4 from January 12 (1.25x the normal input price)",
  "explainer": "If you use an app or bot built on the Gemini 4 API, nothing changes today, but from January 12, 2027 developers pay 1.25x the normal input price for prompt text written to the cache, in exchange for at least 5 minutes of the 95% discount when that text is reused. Apps that mostly send one-off long prompts could cost a bit more unless the developer opts out of cache writes ahead of time.",
  "source_url": "https://ai.google.dev/gemini-api/docs/changelog", "source_name": "Gemini API changelog",
  "more_sources": [{"label": "Gemini API docs: context caching", "url": "https://ai.google.dev/gemini-api/docs/caching"}]},
 {"id": "midjourney-v9", "date": "2026-12-09", "category": "model release", "company": "Midjourney", "impact": "notable",
  "headline": "Midjourney releases V9, which can put readable text in images and adds a 4K upscaler and a Thinking mode for long prompts",
  "explainer": "If you make pictures with Midjourney, V9 is the new default: it follows longer, more detailed prompts (with a Thinking mode for complex ones), can draw typography, whole paragraphs and simple diagrams, keeps faces more consistent with a new edit model, and upscales to 4K, and the redesigned website previews the image as you type. Past subscribers without a current plan got 25 free V9 images, and you can switch back to V8.2 or the old interface at any time.",
  "source_url": "https://the-decoder.com/midjourney-is-back-with-a-major-v9-update-to-its-ai-image-generator/", "source_name": "The Decoder",
  "more_sources": [{"label": "Midjourney on X: 25 free V9 images for past subscribers", "url": "https://x.com/midjourney/status/2130785527070949681"}],
  "x": xb("https://x.com/midjourney/status/2130759354194518145", "@midjourney", "official", "2026-12-09")},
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

# Pricing: OpenAI's standard table now lists gpt-6.3-astra (same price) in place of gpt-6.2-astra; Gemini 4 cache-write change from Jan 12, 2027.
P = json.load(open('data/ai-pricing.json'))
for r in P['api']:
    if r['model'] == 'gpt-6.2-astra':
        r.update(model='gpt-6.3-astra', note="New Dec 11, 2026, same price as GPT-6.2 Astra (which it replaces in OpenAI's standard price table). Short context (≤272K input tokens).", checked_on=D)
    if r['model'].startswith('gemini-4-'):
        extra = " From Jan 12, 2027, cache writes cost 1.25x the input price (developers can opt out ahead of time)."
        if extra.strip() not in r['note']: r['note'] = r['note'].rstrip() + extra
        r['checked_on'] = D
P['blueprint_models'] = ['gpt-6.3-astra' if m == 'gpt-6.2-astra' else m for m in P['blueprint_models']]
json.dump(P, open('data/ai-pricing.json', 'w'), indent=1, ensure_ascii=False); open('data/ai-pricing.json','a').write('\n')

# Today picks: a MAJOR item (GPT-6.3 Astra) arrived, so it leads; keep Apple Watch (Bot Checkup) and the Dec 14 Instinct deadline.
T = json.load(open('data/today.json'))
T['days']['2026-12-11']['picks'] = ['gpt-6-3-astra', 'grok-bot-apple-watch', 'instinct-leaves-whatsapp-dec-14']
json.dump(T, open('data/today.json', 'w'), indent=2, ensure_ascii=False); open('data/today.json','a').write('\n')
