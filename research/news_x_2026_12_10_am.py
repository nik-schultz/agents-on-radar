"""Dec 10 AM news run (covers Wed Dec 9 ~2:35 PM CT through Thu Dec 10 ~6:40 AM CT):
add 6 items, refresh X numbers for items dated since Nov 25 + the 3 new X blocks.
Raw responses: research/x_news_measure_b1..b2_2026_12_10_am.json.txt + x_news_search1..4_2026_12_10_am.json.txt, local only."""
import json, glob
MEASURED = '2026-12-10T12:35:00Z'
pm = {}
for RAW in sorted(glob.glob('research/x_news_measure_*_2026_12_10_am.json.txt')):
    txt = open(RAW).read(); txt = txt[txt.index('{"data"'):]
    raw, _ = json.JSONDecoder(strict=False).raw_decode(txt)
    pm.update({p['id']: p['public_metrics'] for p in raw['data']})
print('measured', len(pm))
def xb(url, author, kind, posted):
    pid = url.rsplit('/', 1)[1]; m = pm[pid]
    return {"url": url, "author": author, "kind": kind, "likes": m['like_count'], "reposts": m.get('repost_count', m.get('retweet_count')),
            "views": m['impression_count'], "posted_at": posted, "measured_at": MEASURED}
new = [
 {"id": "meta-muse-korea-taiwan-hk-gulf", "date": "2026-12-10", "category": "agent launch", "company": "Meta", "impact": "notable",
  "headline": "Meta's Muse agent launches in South Korea, Taiwan, Hong Kong, New Zealand, six Gulf countries and Norway",
  "explainer": "If you live in South Korea, Taiwan, Hong Kong, New Zealand, the UAE, Saudi Arabia, Qatar, Kuwait, Oman, Bahrain, Norway, Iceland or Liechtenstein and are 18 or over, you can now use Meta's free Muse agent on iOS, Android, muse.ai or (in the Gulf) WhatsApp to compare prices, plan trips and handle errands, and it asks before it sends an email or pays for anything. Local shopping, food and travel apps (such as 11st and Yogiyo in Korea, momo and EVA Air in Taiwan, OpenRice and Klook in Hong Kong) are being connected in stages, so some won't show up on day one; paid plans add more usage.",
  "source_url": "https://about.fb.com/ko/news/2026/12/meta-muse-launch-in-korea/", "source_name": "Meta (Korea)",
  "more_sources": [{"label": "TokenPost (Hong Kong, Taiwan, Korea, New Zealand)", "url": "https://www.tokenpost.com/news/technology/72045"},
                   {"label": "Khaleej Times (Gulf countries)", "url": "https://www.khaleejtimes.com/business/tech/meta-muse-ai-assistant-rolled-out-gulf-countries"},
                   {"label": "@Muse on X (Norway)", "url": "https://x.com/Muse/status/2130922773182923013"},
                   {"label": "@Muse on X (Iceland and Liechtenstein)", "url": "https://x.com/Muse/status/2130924056975478895"}],
  "x": xb("https://x.com/alexandr_wang/status/2130778926691836163", "@alexandr_wang", "official", "2026-12-09")},
 {"id": "chatgpt-health-lab-results-appointments", "date": "2026-12-09", "category": "feature", "company": "OpenAI", "impact": "notable",
  "headline": "ChatGPT can now pull in your Labcorp and Quest lab results and help you find doctor and lab appointments",
  "explainer": "If you use ChatGPT in the US, you can now connect your Labcorp or Quest Diagnostics lab results to Health in ChatGPT to see how they've changed over time or prepare questions for your doctor, and ask it to find an open doctor appointment through Zocdoc or a lab visit near you, then follow the link to book. It's rolling out to Free, Go, Plus and Pro users in the US; ChatGPT finds the slots but you finish the booking on Zocdoc's or the lab's site.",
  "source_url": "https://help.openai.com/en/articles/6825453-chatgpt-release-notes", "source_name": "ChatGPT release notes"},
 {"id": "openai-chatgpt-water-electricity-report", "date": "2026-12-09", "category": "industry", "company": "OpenAI", "impact": "notable",
  "headline": "OpenAI measures how much power and water a ChatGPT question uses: a typical one is about 15 seconds of TV",
  "explainer": "If you've worried about the environmental cost of asking ChatGPT things, OpenAI's first measured estimate says a typical question uses about 0.33 watt-hours (roughly 15 seconds of TV) and a sesame-seed-sized drop of water at the data center, while long, heavy jobs like big Codex tasks use far more and pull the average up to 2.9 watt-hours. The numbers come from real ChatGPT and Codex requests in July 2026 across just over a quarter of OpenAI's capacity, and water used by power plants is counted only for US sites.",
  "source_url": "https://openai.com/index/how-much-water-and-electricity-does-ai-use/", "source_name": "OpenAI",
  "x": xb("https://x.com/OpenAI/status/2130769873542205743", "@OpenAI", "official", "2026-12-09")},
 {"id": "google-ai-ultra-third-party-coding-agents", "date": "2026-12-09", "category": "feature", "company": "Google", "impact": "notable",
  "headline": "Google AI Ultra subscribers can now use Gemini 4 inside OpenClaw, Hermes Agent, OpenCode and other agents, in a 30-day pilot",
  "explainer": "If you pay for Google AI Ultra, you can now sign in with that plan inside OpenClaw, Hermes Agent, OpenCode, Amp, Pi, omp or Vercel's fx and get a separate monthly allowance of Gemini 4 models at no extra charge from Google, instead of setting up a paid API key. It's a pilot that runs until January 9, 2027; the connection only lets the app run Gemini requests (no access to your Gmail, Drive or Gemini chats), and when the allowance runs out you can switch to an API key.",
  "source_url": "https://blog.google/innovation-and-ai/technology/developers-tools/google-ai-ultra-eligible-coding-agents/", "source_name": "Google blog",
  "more_sources": [{"label": "9to5Google", "url": "https://9to5google.com/2026/12/09/google-ai-ultra-gemini-agents/"}],
  "x": xb("https://x.com/OfficialLoganK/status/2130793015321215148", "@OfficialLoganK", "official", "2026-12-09")},
 {"id": "gemini-notebook-gemini-4", "date": "2026-12-09", "category": "feature", "company": "Google", "impact": "minor",
  "headline": "Gemini Notebook moves to Gemini 4, with Google reporting 93% fewer made-up answers and a switch to turn web search off",
  "explainer": "If you keep notes and files in Gemini Notebook, answers based on your sources should now be faster and more accurate, and it's better at adding up numbers from spreadsheets and budgets; Google says made-up answers dropped 93% in its own tests. The Gemini 4 upgrade is for Google AI subscribers, while the new toggle that fully turns off web search, so answers stick to your own files, is coming to everyone.",
  "source_url": "https://blog.google/innovation-and-ai/products/gemini-notebook/better-quality-speed-gemini-notebook/", "source_name": "Google blog",
  "more_sources": [{"label": "9to5Google", "url": "https://9to5google.com/2026/12/09/gemini-4-notebook/"}]},
 {"id": "github-copilot-app-office-files", "date": "2026-12-09", "category": "feature", "company": "Microsoft", "impact": "minor",
  "headline": "The GitHub Copilot app can now create and edit Word, Excel and PowerPoint files",
  "explainer": "If you use the GitHub Copilot app, you can now ask it to draft a Word doc, build a PowerPoint deck or analyze an Excel sheet, or give it a OneDrive or SharePoint link, and the file opens next to your chat so you or Copilot can edit it. It's a public preview that uses your Microsoft 365 account (new files save to OneDrive), on by default for individual Copilot plans and off by default for Business and Enterprise.",
  "source_url": "https://github.blog/changelog/2026-12-09-create-and-edit-word-excel-and-powerpoint-files-in-the-github-copilot-app/", "source_name": "GitHub changelog"},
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
