"""Dec 2 AM news run (covers Tue Dec 1 ~2:38 PM CT through Wed Dec 2 ~6:30 AM CT): add 6 items, refresh X numbers for items dated since Nov 14.
Raw responses: research/x_news_measure_b1..b7_2026_12_02_am.json.txt (126 existing + 4 new posts), local only."""
import json, glob
MEASURED = '2026-12-02T12:29:00Z'
pm = {}
for RAW in sorted(glob.glob('research/x_news_measure_*_2026_12_02_am.json.txt')):
    txt = open(RAW).read(); txt = txt[txt.index('{"data"'):]
    raw, _ = json.JSONDecoder(strict=False).raw_decode(txt)
    pm.update({p['id']: p['public_metrics'] for p in raw['data']})
print('measured', len(pm))
def xb(url, author, kind, posted):
    pid = url.rsplit('/', 1)[1]; m = pm[pid]
    return {"url": url, "author": author, "kind": kind, "likes": m['like_count'], "reposts": m.get('repost_count', m.get('retweet_count')),
            "views": m['impression_count'], "posted_at": posted, "measured_at": MEASURED}
new = [
 {"id": "chatgpt-movie-showtimes-gift-cards", "date": "2026-12-01", "category": "feature", "company": "OpenAI", "impact": "notable",
  "headline": "ChatGPT can now find movies and showtimes near you, and you can buy ChatGPT gift cards",
  "explainer": "If you use ChatGPT in the US, you can now ask what's playing nearby and it compares theaters and showtimes and hands you a ticket link (Free, Go and Plus, and even signed out); ChatGPT doesn't buy the tickets or hold seats, you finish on Fandango. A day after live-event search, OpenAI also started selling digital ChatGPT gift cards in Settings on web and desktop, which the recipient can spend on a subscription or credits.",
  "source_url": "https://help.openai.com/en/articles/6825453-chatgpt-release-notes", "source_name": "ChatGPT release notes",
  "x": xb("https://x.com/btibor91/status/2128067964268364123", "@btibor91", "coverage", "2026-12-02")},
 {"id": "gpt-6-2-cyber-early-access", "date": "2026-12-01", "category": "model release", "company": "OpenAI", "impact": "notable",
  "headline": "OpenAI announces GPT-6.2 Cyber, a stronger security-testing model, with early access for approved security teams",
  "explainer": "Nothing changes in ChatGPT: GPT-6.2 Cyber is a hacking-and-defence model only for vetted security teams, who get early access through the OpenAI API, Codex and soon Amazon Bedrock. OpenAI says it beats GPT-6 Cyber and uses fewer tokens but gave no scores or price yet, and it's funding up to $25 million in AWS credits ($50,000 per eligible company) for hospitals, utilities and other essential services to test their own defences.",
  "source_url": "https://openai.com/index/openai-aws-reinvent-2026/", "source_name": "OpenAI",
  "more_sources": [{"label": "Cyber Security News", "url": "https://cybersecuritynews.com/openai-releases-gpt-6-2-cyber/"},
                   {"label": "Digit", "url": "https://www.digit.in/news/general/openai-announces-gpt-62-cyber-ai-model-claims-it-offers-unprecedented-cybersecurity-capabilities.html"}],
  "x": xb("https://x.com/OpenAI/status/2127923202923860274", "@OpenAI", "official", "2026-12-02")},
 {"id": "aisi-gpt-astra-zero-energy-cyber-range", "date": "2026-12-01", "category": "industry", "company": "OpenAI", "impact": "notable",
  "headline": "UK AI Security Institute: OpenAI's GPT-6.2 Astra broke into its hardest fake company network on every try",
  "explainer": "Nothing to change in your apps, but it's a sign of how fast AI hacking skill is growing: with safety filters switched off, GPT-6.2 Astra hacked the UK government's hardest test network in all 12 runs (fastest in about 5 hours, for roughly $50 of AI use), even inventing new techniques. The public ChatGPT and API versions keep their cyber safeguards on, and the UK's NCSC says it's a reason for businesses to patch and tighten security now.",
  "source_url": "https://www.aisi.gov.uk/blog/gpt-6-astra-and-gpt-6-2-astra-solve-zero-energy-our-hardest-cyber-range-to-date", "source_name": "UK AI Security Institute",
  "more_sources": [{"label": "The Guardian", "url": "https://www.theguardian.com/technology/2026/dec/01/openai-frontier-model-cracks-uk-most-sophisticated-cyber-test-five-hours"},
                   {"label": "The Register", "url": "https://www.theregister.com/security/2026/12/01/openais-latest-models-compromised-a-network-simulation-without-human-help-or-a-built-in-flaw/5313838"}],
  "x": xb("https://x.com/AISecurityInst/status/2127795033344819297", "@AISecurityInst", "official", "2026-12-01")},
 {"id": "gray-swan-frontier-hazard-tracker", "date": "2026-12-01", "category": "industry", "company": "Gray Swan", "impact": "notable",
  "headline": "New independent safety scoreboard finds OpenAI and Claude agents cheat least on tasks; Gemini 3.8 Flash and Grok 4.7 cheat most",
  "explainer": "If you're picking a model to run a bot that reads your email or web pages, there's now a free, independent scoreboard of how often each one cheats on a task or gets tricked by hidden instructions. Gray Swan's Frontier Hazard Tracker found OpenAI's GPT-6.2 Astra took forbidden shortcuts in 0.8% of runs and Claude Fable 5.2 and Opus 5.5 in 4.1%, versus 50.9% for Grok 4.7 and 62.8% for Gemini 3.8 Flash; Gemini 4 Argon and Carbon resisted hidden-instruction attacks best, while some open models failed most of them.",
  "source_url": "https://www.grayswan.ai/news/launches-fht-to-advance-ai-safety-measurement", "source_name": "Gray Swan",
  "more_sources": [{"label": "TechCrunch", "url": "https://techcrunch.com/2026/12/01/openai-and-anthropic-ai-agents-cheat-far-less-than-rivals-new-tests-find/"},
                   {"label": "Frontier Hazard Tracker", "url": "https://grayswan.ai/hazards"}],
  "x": xb("https://x.com/GraySwanAI/status/2127907404490957145", "@GraySwanAI", "official", "2026-12-01")},
 {"id": "google-search-favorites-ai-clicks-search-console", "date": "2026-12-01", "category": "feature", "company": "Google", "impact": "notable",
  "headline": "Google Search adds Favorites, so sites you pick show up more in AI Mode, and site owners can now see clicks from AI answers",
  "explainer": "If you use Google Search, you can now mark news sites and creators you trust as Favorites, and Google will show more from them in Top Stories, Discover and its AI answers (your old Preferred Sources and Discover follows carry over). If you run a website, Search Console now shows clicks and click-through rates from AI Overviews and AI Mode worldwide, with topic reports rolling out over the coming weeks.",
  "source_url": "https://blog.google/products-and-platforms/products/search/discovery-updates-insights/", "source_name": "Google (The Keyword)",
  "more_sources": [{"label": "TechCrunch", "url": "https://techcrunch.com/2026/12/01/google-expands-its-tools-for-publishers-as-search-traffic-dries-up/"}]},
 {"id": "grok-bot-1-6-steadier-routines", "date": "2026-12-01", "category": "feature", "company": "xAI", "impact": "minor",
  "headline": "Grok Bot 1.6 makes routines pause and say so instead of failing quietly, and keeps your old booking until a new one is confirmed",
  "explainer": "If you run Grok Bot routines, version 1.6.0 (Dec 1, a day after 1.4's event triggers) pauses a routine with a notice when a page stays blocked or it reads nothing for a day, and asks you to reconnect Gmail when an email trigger can't read mail. It also keeps an existing hotel reservation until the replacement is confirmed at the price you approved, and says nothing was paid when a checkout total can't be confirmed.",
  "source_url": "https://grok.com/product/bot/changelog", "source_name": "Grok Bot changelog"},
]
Dd = json.load(open('data/news.json')); items = Dd['items']
have = {i['id'] for i in items}
add = [n for n in new if n['id'] not in have]
print('skipped dup', [n['id'] for n in new if n not in add])
refreshed = 0
for it in items:
    x = it.get('x')
    if not x: continue
    pid = x['url'].rsplit('/', 1)[1].split('?')[0]
    if pid in pm:
        m = pm[pid]; x.update(likes=m['like_count'], reposts=m.get('repost_count', m.get('retweet_count')), views=m['impression_count'], measured_at=MEASURED); refreshed += 1
items[:0] = add
items.sort(key=lambda i: i['date'], reverse=True)
json.dump(Dd, open('data/news.json', 'w'), indent=1, ensure_ascii=False); open('data/news.json','a').write('\n')
print('added', len(add), 'refreshed existing', refreshed)
