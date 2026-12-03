"""Dec 3 AM news run (covers Wed Dec 2 ~2:40 PM CT through Thu Dec 3 ~6:35 AM CT): add 5 items, refresh X numbers for items dated since Nov 14.
Raw responses: research/x_news_measure_b1..b8_2026_12_03_am.json.txt (b4 re-read as b4a/b4b after a redacted 20-id batch), local only."""
import json, glob
MEASURED = '2026-12-03T12:35:00Z'
pm = {}
for RAW in sorted(glob.glob('research/x_news_measure_*_2026_12_03_am.json.txt')):
    txt = open(RAW).read(); txt = txt[txt.index('{"data"'):]
    raw, _ = json.JSONDecoder(strict=False).raw_decode(txt)
    pm.update({p['id']: p['public_metrics'] for p in raw['data']})
print('measured', len(pm))
def xb(url, author, kind, posted):
    pid = url.rsplit('/', 1)[1]; m = pm[pid]
    return {"url": url, "author": author, "kind": kind, "likes": m['like_count'], "reposts": m.get('repost_count', m.get('retweet_count')),
            "views": m['impression_count'], "posted_at": posted, "measured_at": MEASURED}
new = [
 {"id": "openai-models-stay-in-grok-build", "date": "2026-12-02", "category": "industry", "company": "OpenAI", "impact": "notable",
  "headline": "OpenAI drops its plan to pull its models from Grok Build (formerly Cursor) after a new deal with SpaceX",
  "explainer": "If you build apps with Grok Build (the coding app that used to be Cursor), you can keep choosing OpenAI's models there, including the whole GPT-6 family such as Astra and Sol 6.2, instead of losing them as OpenAI had planned since August. OpenAI says the new agreement adds stronger protections on how its models and their outputs are used; neither side gave financial terms.",
  "source_url": "https://openai.com/index/our-decision-on-cursor-following-its-acquisition-by-spacex/", "source_name": "OpenAI",
  "more_sources": [{"label": "TechCrunch", "url": "https://techcrunch.com/2026/12/02/openai-reverses-cursor-cutoff-after-new-deal-with-spacex/"},
                   {"label": "Reuters (via Investing.com)", "url": "https://www.investing.com/news/stock-market-news/openai-reverses-plan-to-cut-spacexowned-grok-build-access-to-its-models-5063024"},
                   {"label": "@build on X", "url": "https://x.com/build/status/2128274521883054094"}],
  "x": xb("https://x.com/OpenAI/status/2128275305320399293", "@OpenAI", "official", "2026-12-02")},
 {"id": "ai-labs-post-quantum-joint-statement", "date": "2026-12-02", "category": "industry", "company": "Anthropic", "impact": "notable",
  "headline": "Amazon, Anthropic, Apple, Cloudflare, Google, Microsoft, OpenAI and Oracle jointly urge a fast switch to post-quantum encryption",
  "explainer": "There's nothing for you to do except keep your phone, computer, browser and apps updated, since that's how the new encryption reaches you. The eight companies backed U.S. government guidance telling organisations to move to NIST's post-quantum encryption standards as soon as possible, and said they're working to help make that change across the internet.",
  "source_url": "https://www.anthropic.com/news/joint-statement-post-quantum-cryptography", "source_name": "Anthropic",
  "more_sources": [{"label": "OpenAI (same statement)", "url": "https://openai.com/index/joint-statement-post-quantum-cryptography/"},
                   {"label": "@OpenAI on X", "url": "https://x.com/OpenAI/status/2128337212819357795"}],
  "x": xb("https://x.com/AnthropicAI/status/2128328091781226844", "@AnthropicAI", "official", "2026-12-02")},
 {"id": "mistral-output-marking-detection", "date": "2026-12-02", "category": "feature", "company": "Mistral", "impact": "notable",
  "headline": "Mistral now invisibly marks what Vibe writes and launches a free checker for AI-made text and files",
  "explainer": "If you use Mistral's Vibe app, longer answers now carry an invisible watermark and downloaded files such as PDFs and images carry signed 'made with AI' credentials; it's always on and can't be turned off, and it doesn't add your name or prompt. Anyone can check a file at mistral.ai/verify without an account, while checking plain text needs Mistral's detection API, and Mistral warns detection is statistical, so it can miss marked text or flag human writing.",
  "source_url": "https://mistral.ai/news/content-authenticity/", "source_name": "Mistral",
  "more_sources": [{"label": "Mistral docs: output marking and detection", "url": "https://docs.mistral.ai/resources/ai-act-output-marking"},
                   {"label": "Mistral docs: Content Credentials in Vibe", "url": "https://docs.mistral.ai/vibe/work/web/content-credentials"}],
  "x": xb("https://x.com/MistralAI/status/2128416994567348586", "@MistralAI", "official", "2026-12-03")},
 {"id": "chatgpt-salesforce-plugin-dots", "date": "2026-12-02", "category": "feature", "company": "OpenAI", "impact": "minor",
  "headline": "ChatGPT's Salesforce plugin adds marketing and quoting workflows and works with dots and voice (beta)",
  "explainer": "Only matters if your company uses Salesforce with ChatGPT Business or Enterprise: once an admin turns it on, you can review deals, draft campaigns and build quotes from Salesforce data in ChatGPT, by voice or by asking your dot to keep a meeting brief current and flag changes in Slack. Salesforce's own permissions and approval rules still apply, and you review record changes before they're made.",
  "source_url": "https://openai.com/index/expanding-our-salesforce-partnership/", "source_name": "OpenAI",
  "more_sources": [{"label": "ChatGPT release notes", "url": "https://help.openai.com/en/articles/6825453-chatgpt-release-notes"}],
  "x": xb("https://x.com/OpenAI/status/2128235894683648028", "@OpenAI", "official", "2026-12-02")},
 {"id": "zapier-agent-built-zaps-beta", "date": "2026-12-01", "category": "feature", "company": "Zapier", "impact": "notable",
  "headline": "Zapier lets the AI you already chat with build automations that keep running after the chat ends",
  "explainer": "If you use Claude, ChatGPT or another agent, you can now connect Zapier and simply describe a job (say, 'every Monday at 8, send me last week's new leads'), and your agent builds it as a Zap that runs on Zapier across 10,000+ apps and fixes itself when something breaks, asking first before risky changes. The public beta is open to free and paid Zapier accounts; free accounts get a Pro trial through Dec 31, 2026, and agent tool calls through Zapier MCP are free until Jan 5, 2027, then count as 1 task each.",
  "source_url": "https://zapier.com/blog/agent-built-zaps/", "source_name": "Zapier",
  "more_sources": [{"label": "PR Newswire", "url": "https://www.prnewswire.com/news-releases/zapier-opens-public-beta-of-zaps-built-and-maintained-by-ai-agents-302953924.html"}],
  "x": xb("https://x.com/zapier/status/2127830721934889095", "@zapier", "official", "2026-12-01")},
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
