"""Dec 7 AM news run (covers Fri Dec 4 ~2:35 PM CT through Mon Dec 7 ~6:40 AM CT): add 8 items, refresh X numbers for items dated since Nov 16.
Raw responses: research/x_news_measure_b1..b5_2026_12_07_am.json.txt + x_news_search*_2026_12_07_am.json.txt, local only."""
import json, glob
MEASURED = '2026-12-07T12:35:00Z'
pm = {}
for RAW in sorted(glob.glob('research/x_news_measure_*_2026_12_07_am.json.txt')):
    txt = open(RAW).read(); txt = txt[txt.index('{"data"'):]
    raw, _ = json.JSONDecoder(strict=False).raw_decode(txt)
    pm.update({p['id']: p['public_metrics'] for p in raw['data']})
print('measured', len(pm))
def xb(url, author, kind, posted):
    pid = url.rsplit('/', 1)[1]; m = pm[pid]
    return {"url": url, "author": author, "kind": kind, "likes": m['like_count'], "reposts": m.get('repost_count', m.get('retweet_count')),
            "views": m['impression_count'], "posted_at": posted, "measured_at": MEASURED}
new = [
 {"id": "meta-muse-eu", "date": "2026-12-07", "category": "agent launch", "company": "Meta", "impact": "notable",
  "headline": "Meta's Muse personal agent arrives in the EU",
  "explainer": "If you live in the EU, you can now download Meta's Muse app and hand it chores like comparing prices, chasing a refund or keeping a family calendar, and it asks before it sends an email or buys anything. MacRumors and TestingCatalog spotted it in EU app stores on Dec 7, a week after the European Commission said Meta had told it about the launch; the $299 Muse Charm gadget is still US-only.",
  "source_url": "https://www.macrumors.com/2026/12/07/meta-muse-ai-agent-ios-app-eu/", "source_name": "MacRumors",
  "more_sources": [{"label": "Meta: how Muse keeps you in control (EMEA newsroom, updated Dec 7)", "url": "https://about.fb.com/news/2026/11/muse-is-rolling-out-to-more-people-around-the-world-muse-does-the-work-you-stay-in-control/"}],
  "x": xb("https://x.com/testingcatalog/status/2129849096051601865", "@testingcatalog", "coverage", "2026-12-07")},
 {"id": "anything-app-builder-shutdown", "date": "2026-12-06", "category": "industry", "company": "Anything", "impact": "notable",
  "headline": "AI app builder Anything is shutting down: the editor goes off Dec 11 and hosted apps go offline Jan 4",
  "explainer": "If you built an app with Anything, export it now: the editor turns off December 11, hosting ends January 4, 2027 (taking live apps offline), and unexported code, databases and assets are deleted after March 4. Anything suggests moving to Replit or downloading everything as one ZIP and moving your domain; its Skydive agent platform also winds down January 4, with unused prepaid credits refunded.",
  "source_url": "https://techcrunch.com/2026/12/06/vibe-coding-startup-anything-shuts-down-its-ai-app-builder-a-year-after-reaching-100m-valuation/", "source_name": "TechCrunch",
  "x": xb("https://x.com/TechCrunch/status/2129693141112377670", "@TechCrunch", "coverage", "2026-12-06")},
 {"id": "openai-anthropic-cryptography-weaknesses", "date": "2026-12-05", "category": "industry", "company": "Anthropic", "impact": "notable",
  "headline": "OpenAI and Anthropic say their unreleased models found weaknesses in some of the encryption that protects the internet",
  "explainer": "There's nothing you need to do today beyond keeping your devices and apps updated: both labs say the flaws aren't an immediate threat to the public and don't affect the newer post-quantum standards, but expect browsers, banks and apps to speed up their move to post-quantum encryption. The two companies reported the weaknesses to the US government (they're behind the NSA's Dec 2 warning), are moving their own systems over by the first half of 2027, aren't publishing their methods, and are adding safeguards so their models won't help build new attacks.",
  "source_url": "https://www.anthropic.com/news/joint-statement-cryptography", "source_name": "Anthropic",
  "more_sources": [{"label": "OpenAI (same statement)", "url": "https://openai.com/index/joint-statement-recent-advances-cryptography/"},
                   {"label": "The Verge", "url": "https://www.theverge.com/ai-artificial-intelligence/1050928/openai-anthropic-weaknesses-internet-cryptography"},
                   {"label": "AP", "url": "https://apnews.com/article/ai-artificial-intelligence-encryption-security-anthropic-openai-bd8ee8d5cfe695f147b2acd85f62b592"}],
  "x": xb("https://x.com/AnthropicAI/status/2129264898932899987", "@AnthropicAI", "official", "2026-12-05")},
 {"id": "grok-bot-apple-health", "date": "2026-12-04", "category": "feature", "company": "xAI", "impact": "notable",
  "headline": "Grok Bot on iPhone can now read your Apple Health data to answer questions about sleep, steps and workouts",
  "explainer": "If you use Grok Bot on an iPhone, you can connect Apple Health (Connect apps, then the iPhone tab, then Health) and ask about your heart rate, activity, sleep or workouts; it reads only the categories you allow, asks in chat when a question needs them, and never changes your Health data. What you share is sent to Grok to answer you, so allow only what you're comfortable with; ChatGPT already offers a similar link through ChatGPT Health.",
  "source_url": "https://9to5mac.com/2026/12/04/grok-bot-adding-apple-health-integration-in-latest-update/", "source_name": "9to5Mac",
  "x": xb("https://x.com/bot/status/2128962106926243931", "@bot", "official", "2026-12-04")},
 {"id": "copilot-code-windows-insiders", "date": "2026-12-04", "category": "agent launch", "company": "Microsoft", "impact": "notable",
  "headline": "Microsoft's Copilot Code builds small apps on your Windows PC from a plain-English description, in preview",
  "explainer": "If you're a Windows Insider in the US or Canada with Microsoft 365 Premium or Pro, the Copilot app can now build a reading tracker, a spending dashboard, an event website or a script that sorts your Downloads folder from a description, with a live preview and the code a click away. It works in a folder you pick, asks before it goes online, runs a command or deletes files, uses your AI usage allowance, and lets you choose an Anthropic or OpenAI model; Microsoft says to test what it builds before you rely on it.",
  "source_url": "https://blogs.windows.com/windows-insider/2026/12/04/copilot-code-preview-now-available-to-windows-insiders-build-the-tool-youve-been-wishing-for/", "source_name": "Windows Insider Blog",
  "more_sources": [{"label": "Microsoft Support: get started with Copilot Code", "url": "https://support.microsoft.com/en-us/microsoft-365-copilot/get-started-with-copilot-code"},
                   {"label": "The Verge", "url": "https://www.theverge.com/tech/1050859/microsofts-ai-app-creation-copilot-tool-is-available-to-more-testers"}]},
 {"id": "google-antigravity-cloud-agents-catch-up", "date": "2026-12-04", "category": "feature", "company": "Google", "impact": "notable",
  "headline": "Google Antigravity's cloud agents get a terminal, Git, browser use and scheduled runs, plus a free quota reset",
  "explainer": "If you use Google Antigravity to build software, agents running in the cloud can now do nearly everything local ones can: open a terminal, review diffs and push to GitHub, test your app in a built-in browser, use 80+ new plugins and your own skills, split work across a /swarm of parallel agents, and run scheduled jobs hourly, daily or weekly with your laptop closed. Google also reset everyone's Gemini usage quota on Dec 5 to mark 5 million weekly users of Antigravity.",
  "source_url": "https://9to5google.com/2026/12/05/google-antigravity-5-million-users/", "source_name": "9to5Google",
  "x": xb("https://x.com/antigravity/status/2129018695574077667", "@antigravity", "official", "2026-12-04")},
 {"id": "youtube-fully-ai-music-payouts", "date": "2026-12-04", "category": "industry", "company": "Google", "impact": "notable",
  "headline": "YouTube stops sharing subscription money with fully AI-made songs and starts scanning for AI copies of singers' voices",
  "explainer": "If you pay for YouTube Music or Premium, more of your subscription now goes to human artists: YouTube is rolling out a change that leaves fully AI-generated tracks out of subscription payouts, and it labels songs where AI played a significant part. Participating artists also get a tool that finds AI imitations of their singing voice so they can ask for removal; AI tracks aren't banned.",
  "source_url": "https://blog.youtube/news-and-events/youtube-ai-music-artist-protections/", "source_name": "YouTube Blog",
  "more_sources": [{"label": "TechCrunch", "url": "https://techcrunch.com/2026/12/05/youtube-says-its-cutting-off-fully-ai-tracks-from-subscription-payouts/"},
                   {"label": "Axios", "url": "https://www.axios.com/2026/12/04/youtube-ai-music-artist-protections"}]},
 {"id": "grok-build-post-quantum-project", "date": "2026-12-04", "category": "feature", "company": "xAI", "impact": "minor",
  "headline": "Grok Build adds a post-quantum upgrade project that audits your code and opens fix PRs, with $1,000 in credits for teams",
  "explainer": "If your company builds software with Grok Build on a paid Teams or Enterprise plan, a new project template has agents inventory your encryption, plan the move to post-quantum cryptography and open pull requests for your team to review; starting one by January 31, 2027 earns a one-time $1,000 Grok credit that expires after 30 days. Its Security Review agent now also flags pull requests that weaken post-quantum protection.",
  "source_url": "https://grok.com/news/post-quantum-migration-with-grok-build", "source_name": "Grok (SpaceXSI)",
  "x": xb("https://x.com/build/status/2129007832523792545", "@build", "official", "2026-12-04")},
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
