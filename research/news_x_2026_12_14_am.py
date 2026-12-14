"""Dec 14 AM news run (covers Fri Dec 11 ~2:30 PM CT through Mon Dec 14 ~6:30 AM CT, plus SynthID Detector from Dec 10, missed earlier):
add 8 items, refresh X numbers for items dated since Nov 26 + 4 new X blocks. No pricing change. Today picks automatic.
Raw responses: research/x_news_measure_b1..b2_2026_12_14_am.json.txt + x_news_search*_2026_12_14_am.json.txt, local only."""
import json, glob
MEASURED = '2026-12-14T12:32:00Z'
pm = {}
for RAW in sorted(glob.glob('research/x_news_measure_*_2026_12_14_am.json.txt')):
    raw = json.load(open(RAW))
    pm.update({p['id']: p['public_metrics'] for p in raw['data']})
print('measured', len(pm))
def xb(url, author, kind, posted):
    pid = url.rsplit('/', 1)[1]; m = pm[pid]
    return {"url": url, "author": author, "kind": kind, "likes": m['like_count'], "reposts": m.get('repost_count', m.get('retweet_count')),
            "views": m['impression_count'], "posted_at": posted, "measured_at": MEASURED}
new = [
 {"id": "deepseek-v4-1-flash-1214", "date": "2026-12-14", "category": "model release", "company": "DeepSeek", "impact": "notable",
  "headline": "DeepSeek updates V4.1 Flash again: better at working a computer on its own and faster on long tasks, same price",
  "explainer": "If you use the DeepSeek app or website, you now get the new V4.1-Flash-1214 model automatically: DeepSeek says it finishes multi-step tasks faster and can operate a computer in the background when an agent app is given permission. Apps built on the DeepSeek API get it under the same model name and price, so nothing needs changing.",
  "source_url": "https://api-docs.deepseek.com/updates", "source_name": "DeepSeek API changelog",
  "x": xb("https://x.com/deepseek_ai/status/2132452693746864478", "@deepseek_ai", "official", "2026-12-14")},
 {"id": "grok-bot-finance-dashboard", "date": "2026-12-13", "category": "feature", "company": "xAI", "impact": "notable",
  "headline": "Grok Bot adds a finance dashboard: see your balances, spending and transactions in chat or in one place",
  "explainer": "If you've linked your accounts to Grok Bot, you can now ask about balances, spending and recent transactions in chat or open the new finance dashboard to see them together. It's a good moment to check which accounts you've connected and remove any you don't want your bot to see.",
  "source_url": "https://x.com/bot/status/2132211481181856252", "source_name": "Grok Bot on X",
  "more_sources": [{"label": "Grok Bot changelog", "url": "https://grok.com/product/bot/changelog"}],
  "x": xb("https://x.com/bot/status/2132211481181856252", "@bot", "official", "2026-12-13")},
 {"id": "claude-vs-code-terminal", "date": "2026-12-13", "category": "feature", "company": "Anthropic", "impact": "minor",
  "headline": "Claude in VS Code can now read your terminal, so you can ask why a build failed without pasting the output",
  "explainer": "If you use Claude in VS Code, you can now ask why a build failed without copying the terminal output into your prompt. Small, but it saves a step every time something breaks.",
  "source_url": "https://support.claude.com/en/articles/12138966-release-notes", "source_name": "Claude release notes"},
 {"id": "grok-bot-restaurant-availability", "date": "2026-12-12", "category": "feature", "company": "xAI", "impact": "notable",
  "headline": "Grok Bot can now see live restaurant availability and book a table in one click",
  "explainer": "If you use Grok Bot, ask it for a place to eat and it can now show live open tables with photos, reviews and opening hours, then book the reservation in one click. Check the time, date and party size before you confirm.",
  "source_url": "https://x.com/bot/status/2131832930519711874", "source_name": "Grok Bot on X",
  "x": xb("https://x.com/bot/status/2131832930519711874", "@bot", "official", "2026-12-12")},
 {"id": "gemini-live-talk-and-type", "date": "2026-12-12", "category": "feature", "company": "Google", "impact": "notable",
  "headline": "Gemini Live's new look lets you type a question while the voice chat keeps going",
  "explainer": "If you use Gemini Live in the Gemini app on Android or iPhone, you can now tap \"Ask Gemini\" and type while the voice chat stays open, and cut into a spoken answer with a new question. 9to5Google says it was rolling out widely as of Saturday; starting Live from the Android overlay still shows the old look.",
  "source_url": "https://9to5google.com/2026/12/12/gemini-live-redesign-type-talk/", "source_name": "9to5Google",
  "x": xb("https://x.com/9to5Google/status/2131829969223287036", "@9to5Google", "coverage", "2026-12-12")},
 {"id": "claude-duet-carplay", "date": "2026-12-12", "category": "feature", "company": "Anthropic", "impact": "notable",
  "headline": "Claude Duet's iPhone app now works with Apple CarPlay",
  "explainer": "If you use Claude Duet on an iPhone, you can now use it through CarPlay in the car, alongside the regular Claude app that added CarPlay in September. 9to5Mac says it should also appear on Apple's HomeView Home Screen with iOS 27.3.",
  "source_url": "https://9to5mac.com/2026/12/12/carplay-now-has-two-different-claude-apps/", "source_name": "9to5Mac"},
 {"id": "openai-extended-riemann-hypothesis-manuscripts", "date": "2026-12-12", "category": "industry", "company": "OpenAI", "impact": "notable",
  "headline": "OpenAI posts 12 new math papers, including a claimed proof of the extended Riemann hypothesis that passed an independent computer check",
  "explainer": "Nothing changes in ChatGPT, but OpenAI's math project published a 145-page claimed proof of the extended Riemann hypothesis with a formal proof in Lean, and University of Waterloo mathematician Michael Rubinstein reports every check of that formal proof passed. Mathematicians still need to judge the ideas, but it's another sign AI models are now doing research-level math.",
  "source_url": "https://github.com/openai/math/blob/main/history.md", "source_name": "OpenAI math repository",
  "more_sources": [{"label": "Michael Rubinstein (University of Waterloo): checking the proof", "url": "https://www.math.uwaterloo.ca/~mrubinst/openai_erh/"}]},
 {"id": "google-synthid-detector-c2pa", "date": "2026-12-10", "category": "feature", "company": "Google", "impact": "notable",
  "headline": "Google's SynthID Detector now also reads Content Credentials, so it can flag more AI-made or AI-edited images, video and audio",
  "explainer": "If you use Google's SynthID Detector to check whether a picture, video or audio clip was made or edited with AI, it now also reads C2PA Content Credentials (used by tools like Photoshop and some Canon, Nikon and Sony cameras) besides SynthID watermarks from Google, OpenAI, NVIDIA, Kakao, Apple and now HeyGen. Finding no mark doesn't prove a file is real.",
  "source_url": "https://blog.google/innovation-and-ai/technology/ai/new-updates-to-synthid-detector/", "source_name": "Google",
  "more_sources": [{"label": "The Verge", "url": "https://www.theverge.com/ai-artificial-intelligence/1055315/google-synthid-c2pa-ai-images-video"}]},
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
