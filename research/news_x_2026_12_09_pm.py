"""Dec 9 PM news run (covers Wed Dec 9 ~6:45 AM CT through ~2:35 PM CT):
add 7 items, refresh X numbers for items dated since Nov 24 + the 4 new X blocks.
Raw responses: research/x_news_measure_b1..b2_2026_12_09_pm.json.txt + x_news_search1..3_2026_12_09_pm.json.txt, local only."""
import json, glob
MEASURED = '2026-12-09T20:33:00Z'
pm = {}
for RAW in sorted(glob.glob('research/x_news_measure_*_2026_12_09_pm.json.txt')):
    txt = open(RAW).read(); txt = txt[txt.index('{"data"'):]
    raw, _ = json.JSONDecoder(strict=False).raw_decode(txt)
    pm.update({p['id']: p['public_metrics'] for p in raw['data']})
print('measured', len(pm))
def xb(url, author, kind, posted):
    pid = url.rsplit('/', 1)[1]; m = pm[pid]
    return {"url": url, "author": author, "kind": kind, "likes": m['like_count'], "reposts": m.get('repost_count', m.get('retweet_count')),
            "views": m['impression_count'], "posted_at": posted, "measured_at": MEASURED}
new = [
 {"id": "gemini-agent-minis-workspace-global", "date": "2026-12-09", "category": "agent launch", "company": "Google", "impact": "major",
  "headline": "Google rolls out its Gemini agent for work worldwide, inside Gmail, Docs and Chat, plus helper agents called minis",
  "explainer": "If your job runs on a Google Workspace business account, Gemini can now take a whole task off your plate: from Gmail's AI Inbox one click can have it draft a reply, pull a month of vendor emails into a Sheets budget, or set up a meeting, pausing for your approval before anything goes out. It's rolling out gradually from today to new Business Standard and Business Plus customers (Business Starter gets the standalone agent on web and mobile only), with existing Business and Enterprise customers phased in over the coming weeks; team 'minis' (helper agents with their own work email and Drive) start in preview, and personal Google accounts, Education and Enterprise Starter aren't included yet.",
  "source_url": "https://workspace.google.com/blog/product-announcements/introducing-the-gemini-agent-and-minis-in-google-workspace", "source_name": "Google Workspace blog",
  "more_sources": [{"label": "Sundar Pichai on the Google blog", "url": "https://blog.google/company-news/inside-google/message-ceo/gemini-agent-expansion/"},
                   {"label": "The Verge", "url": "https://www.theverge.com/tech/1052532/google-gemini-ai-agent-work-minis"},
                   {"label": "TechCrunch", "url": "https://techcrunch.com/2026/12/09/google-launches-gemini-minis-cute-assistants-like-dots-and-muse-meant-to-help-you-with-work/"},
                   {"label": "CNBC", "url": "https://www.cnbc.com/2026/12/09/google-gemini-minis-ai-agents.html"}],
  "x": xb("https://x.com/sundarpichai/status/2130707563381694577", "@sundarpichai", "official", "2026-12-09")},
 {"id": "claude-explore-artifacts", "date": "2026-12-09", "category": "feature", "company": "Anthropic", "impact": "notable",
  "headline": "Claude's new Explore page lets you find tools your coworkers built with Claude and make your own copy",
  "explainer": "If your company uses Claude on a Team or Enterprise plan, you can now browse dashboards, calculators and other artifacts your coworkers shared on a new Explore page, use one as is, or tap Make your own to get a private copy Claude can change for you. It's in beta on web and desktop, on by default for Team and off until an owner turns it on for Enterprise; anyone can browse a public Explore page without logging in, except in the EU and UK.",
  "source_url": "https://claude.com/changelog/explore-is-now-in-beta", "source_name": "Claude changelog",
  "more_sources": [{"label": "TechCrunch", "url": "https://techcrunch.com/2026/12/09/claudes-new-explore-page-will-let-you-find-artifacts-created-by-your-colleagues/"}],
  "x": xb("https://x.com/claudeai/status/2130738235211129256", "@claudeai", "official", "2026-12-09")},
 {"id": "chatgpt-violence-interventions", "date": "2026-12-09", "category": "feature", "company": "OpenAI", "impact": "notable",
  "headline": "ChatGPT can now warn, end a chat or pause an account for 24 hours when someone keeps fixating on violence",
  "explainer": "Asking ChatGPT about violence in the news or how to stay safe won't trigger anything, but conversations that show a persistent, concerning interest in harming others can now get an in-chat warning, be ended (and become unreadable) with a pointer to crisis support, or, if it continues across chats, lead to a 24-hour account pause. OpenAI built this with violence-prevention group Moonshot and says it is rolling out gradually; parents with a linked teen account may get a safety notice if their teen's chat is closed or account paused.",
  "source_url": "https://openai.com/index/violence-interventions-in-chatgpt/", "source_name": "OpenAI",
  "more_sources": [{"label": "CNBC", "url": "https://www.cnbc.com/2026/12/09/openai-chatgpt-violence-safeguards.html"}]},
 {"id": "meta-muse-messenger-facebook", "date": "2026-12-09", "category": "feature", "company": "Meta", "impact": "notable",
  "headline": "Meta's Muse agent arrives in Messenger and Facebook chats",
  "explainer": "If you use Messenger or chat on Facebook, you can now use Meta's Muse agent right inside those chats, the same as in Instagram DMs and WhatsApp, with no separate app to download. Meta says more than 10 million people already use Muse, mostly for shopping.",
  "source_url": "https://techcrunch.com/2026/12/09/as-google-launches-its-ai-agent-minis-metas-muse-comes-to-messenger/", "source_name": "TechCrunch",
  "x": xb("https://x.com/alexandr_wang/status/2130710268024148214", "@alexandr_wang", "official", "2026-12-09")},
 {"id": "perplexity-teammates-multiplayer", "date": "2026-12-09", "category": "feature", "company": "Perplexity", "impact": "notable",
  "headline": "Perplexity's Teammates agents can now work together in one chat with you and your coworkers",
  "explainer": "If you use Perplexity's Teammates agents, several of them can now work in the same chat, sharing context, handing tasks to each other and checking each other's work alongside coworkers you've invited to the Project. Perplexity announced it on X; it didn't give plan or pricing details in the post.",
  "source_url": "https://x.com/perplexity_ai/status/2130710782535249963", "source_name": "@perplexity_ai on X",
  "x": xb("https://x.com/perplexity_ai/status/2130710782535249963", "@perplexity_ai", "official", "2026-12-09")},
 {"id": "claude-m365-write-tools-on-by-default", "date": "2026-12-09", "category": "feature", "company": "Anthropic", "impact": "minor",
  "headline": "Claude's Microsoft 365 connector starts turning on its write tools, set to 'Always ask'",
  "explainer": "If your company connected Claude to Microsoft 365 before November 9, Claude's write tools (the ones that can change things in your Microsoft 365 apps) are gradually switching on from December 9, set to ask before each use; anything an admin blocked stays blocked. If a tool is set to Always allow, Claude may use it without asking, including in some scheduled tasks, so admins can review and block tools under Connectors.",
  "source_url": "https://claude.com/changelog/microsoft-365-write-tools-turning-on", "source_name": "Claude changelog"},
 {"id": "gemini-for-home-saved-info", "date": "2026-12-09", "category": "feature", "company": "Google", "impact": "minor",
  "headline": "Gemini for Home can now remember household details like your dog's name and where the flashlight is",
  "explainer": "If you pay for Google Home Premium in the US, you can tell Gemini on your Nest speakers and displays to remember things like a pet's name or where the emergency flashlight is, and Premium Advanced subscribers can then ask camera questions like 'Have you seen Fido?' or 'Is my car in the driveway?'. It's rolling out over the coming weeks, and the update also cuts down 'Live video unavailable' errors on Nest cams and doorbells.",
  "source_url": "https://9to5google.com/2026/12/09/google-home-update-gemini-memory-live-video-errors/", "source_name": "9to5Google"},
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
