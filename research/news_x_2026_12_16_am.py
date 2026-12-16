"""Dec 16 AM news run (covers Tue Dec 15 ~2:35 PM CT through Wed Dec 16 ~6:40 AM CT, plus Dec 14-15 items missed earlier: Grok Bot 1.11.3,
Claude broadcast mode, Google Vids promo, Nemotron 3.5 Decision): add 9 items (no MAJOR; NYT-Google deal left out, skipped in the Dec 15 PM run), refresh X numbers for items dated since Nov 26 + 9 new X blocks.
No model price change. Today picks automatic.
Raw responses: research/x_news_measure_b1..b2_2026_12_16_am.json.txt + x_news_search1..6 / x_news_lookup1..2_2026_12_16_am.json.txt, local only."""
import json, glob
MEASURED = '2026-12-16T12:37:00Z'
def load(f):
    t = open(f).read(); return json.JSONDecoder(strict=False).raw_decode(t[t.index('{'):])[0]
pm = {}
files = sorted(glob.glob('research/x_news_search*_2026_12_16_am.json.txt')) + sorted(glob.glob('research/x_news_lookup*_2026_12_16_am.json.txt')) \
      + sorted(glob.glob('research/x_news_measure_*_2026_12_16_am.json.txt'))  # measure batches last = authoritative
for f in files:
    for p in load(f).get('data', []):
        pm[p['id']] = p['public_metrics']
print('measured', len(pm))
def xb(url, author, kind, posted):
    pid = url.rsplit('/', 1)[1]; m = pm[pid]
    return {"url": url, "author": author, "kind": kind, "likes": m['like_count'], "reposts": m.get('repost_count', m.get('retweet_count')),
            "views": m['impression_count'], "posted_at": posted, "measured_at": MEASURED}
new = [
 {"id": "meta-muse-india", "date": "2026-12-15", "category": "agent launch", "company": "Meta", "impact": "notable",
  "headline": "Meta's Muse AI agent launches in India on iPhone and WhatsApp, with Zomato, Swiggy, MakeMyTrip and UPI payments",
  "explainer": "If you're in India and 18 or older, you can now set up Meta's Muse agent in its iPhone app or right inside WhatsApp (Android is coming soon) and have it order food, book travel, send emails or chase a refund for you, asking before it sends or buys anything. At launch it connects to nearly 20 Indian brands such as Zomato, Swiggy, Blinkit, BookMyShow, MakeMyTrip and Urban Company, supports UPI payments, and has a free basic tier plus Power (₹1,599 a month) and Maximum (₹8,999) plans. It arrives days after WhatsApp pushed rival agents like Instinct off the app.",
  "source_url": "https://about.fb.com/news/2026/12/muse-is-now-available-in-india-the-worlds-first-personal-ai-agent-built-for-everyone/", "source_name": "Meta Newsroom",
  "more_sources": [{"label": "TechCrunch", "url": "https://techcrunch.com/2026/12/15/meta-brings-muse-to-india-after-forcing-instinct-off-whatsapp/"}],
  "x": xb("https://x.com/Muse/status/2133061674160808016", "@Muse", "official", "2026-12-16")},
 {"id": "claude-code-voice-conversations", "date": "2026-12-15", "category": "feature", "company": "Anthropic", "impact": "notable",
  "headline": "Claude Code now lets you talk through what you want to build out loud, and Claude answers by voice",
  "explainer": "If you build things with Claude Code on the web or desktop app, you can now press the sound-wave button and just say what you want to build or change; Claude talks back and passes the request to your coding session. It's in beta on Pro, Max, Ultra and Team plans.",
  "source_url": "https://claude.com/changelog/voice-conversations-in-claude-code", "source_name": "Claude changelog",
  "x": xb("https://x.com/ClaudeDevs/status/2132951643415367772", "@ClaudeDevs", "official", "2026-12-15")},
 {"id": "grok-bot-routines-code-mode-faster", "date": "2026-12-15", "category": "feature", "company": "xAI", "impact": "notable",
  "headline": "Grok Bot routines now run twice as fast and use 30% fewer tokens on complex tasks, so your plan goes further",
  "explainer": "If you use Grok Bot routines, your plan's usage should now stretch further: Grok Bot's new code mode turns a routine into a repeatable script, so routines run twice as fast and use 30% fewer tokens on complex tasks. Nothing to turn on; it applies to your routines.",
  "source_url": "https://x.com/bot/status/2132945446033133958", "source_name": "Grok Bot on X",
  "x": xb("https://x.com/bot/status/2132945446033133958", "@bot", "official", "2026-12-15")},
 {"id": "gemini-decision-2", "date": "2026-12-15", "category": "model release", "company": "Google", "impact": "notable",
  "headline": "Google releases Gemini Decision 2, a faster yes/no and pick-one model that now also judges images, audio, video and PDFs",
  "explainer": "If you build a bot that has to make lots of quick calls, like \"is this email urgent?\" or \"which folder does this go in?\", Gemini Decision 2 answers them faster and more accurately than Decision 1 and can now look at images, audio, video and PDFs up to 256K tokens, at the same $0.10 per million input tokens with no charge for output. Google says it ties for first on Artificial Analysis's Decision Index (79) and answers in about 120-170 ms; it's in Google AI Studio now and in preview in Gemini for business.",
  "source_url": "https://blog.google/innovation-and-ai/models-and-research/gemini-models/gemini-decision-2/", "source_name": "Google",
  "more_sources": [{"label": "Gemini API release notes", "url": "https://ai.google.dev/gemini-api/docs/changelog"}],
  "x": xb("https://x.com/Google/status/2132956217354133912", "@Google", "official", "2026-12-15")},
 {"id": "claude-broadcast-mode-max-profiles", "date": "2026-12-15", "category": "feature", "company": "Anthropic", "impact": "minor",
  "headline": "Claude desktop's new broadcast mode hides emails, API keys and other private details on screen; Max users can now claim a Claude profile",
  "explainer": "If you share your screen or record videos while using the Claude desktop app, you can turn on broadcast mode (Settings, Desktop app) to hide emails, IP addresses, billing details, recent logins and API keys, even ones pasted into chat; it's in beta and Anthropic warns it may not catch everything. Separately, Claude profiles and usernames for sharing your artifacts on Explore now come with Max plans, not just Ultra.",
  "source_url": "https://x.com/ClaudeDevs/status/2132911536733602047", "source_name": "Claude on X (@ClaudeDevs)",
  "more_sources": [{"label": "Claude changelog (profiles on Max)", "url": "https://claude.com/changelog/claude-profiles-on-max-plans"},
                   {"label": "9to5Mac", "url": "https://9to5mac.com/2026/12/15/anthropic-launches-explore-for-sharing-claude-tools-at-work/"}],
  "x": xb("https://x.com/ClaudeDevs/status/2132911536733602047", "@ClaudeDevs", "official", "2026-12-15")},
 {"id": "google-vids-25-ai-videos-until-jan-31", "date": "2026-12-15", "category": "feature", "company": "Google", "impact": "minor",
  "headline": "Google Vids raises everyone's AI video generations from 4 to 25 a month through January 31",
  "explainer": "If you make short videos in Google Vids, you can generate up to 25 AI videos a month instead of 4 until January 31, a holiday promotion Google says applies to everyone. After that the limit is expected to go back down, so plan bigger video projects before February.",
  "source_url": "https://x.com/GoogleWorkspace/status/2132883937605173315", "source_name": "Google Workspace on X",
  "x": xb("https://x.com/GoogleWorkspace/status/2132883937605173315", "@GoogleWorkspace", "official", "2026-12-15")},
 {"id": "antigravity-workspace-team-plans", "date": "2026-12-15", "category": "feature", "company": "Google", "impact": "minor",
  "headline": "Google's Antigravity coding agent comes to Google Workspace work accounts, with Team plans or prepaid pay-as-you-go credits",
  "explainer": "If your company uses Google Workspace, your admin can now give you the Antigravity coding agent on your normal work account without any Google Cloud setup, through a Team Standard or Team Premium plan (5x the quota), prepaid pay-as-you-go credits, or both. Third-party models stay off unless an admin turns them on, and a new AI discovery hub shows which AI tools your company has approved.",
  "source_url": "https://workspace.google.com/blog/product-announcements/google-antigravity-and-new-ai-discovery-hub-come-to-google-workspace", "source_name": "Google Workspace blog",
  "x": xb("https://x.com/GoogleWorkspace/status/2132978798555525264", "@GoogleWorkspace", "official", "2026-12-15")},
 {"id": "nvidia-nemotron-3-5-decision", "date": "2026-12-15", "category": "model release", "company": "NVIDIA", "impact": "minor",
  "headline": "NVIDIA releases Nemotron 3.5 Decision, a free open 8B model for the quick yes/no and routing choices inside AI agents",
  "explainer": "If you run your own AI agents, NVIDIA's Nemotron 3.5 Decision is a free, open 8B model on Hugging Face that picks between options you supply (route a request, check an action before it runs, prioritize a ticket) and returns probabilities in one pass, and you can retrain it on your own data. It's a developer tool, not something that shows up in chat apps; NVIDIA says CrowdStrike, Docusign, SAP and ServiceNow already use it.",
  "source_url": "https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Decision-8B-BF16", "source_name": "NVIDIA (Hugging Face)",
  "more_sources": [{"label": "TechCrunch", "url": "https://techcrunch.com/2026/12/15/nvidia-is-latest-to-challenge-jev-with-its-first-open-weight-decision-model/"}],
  "x": xb("https://x.com/NVIDIAAI/status/2132869189526512018", "@NVIDIAAI", "official", "2026-12-15")},
 {"id": "grok-bot-1-11-3-publish-apps-outlook-routines", "date": "2026-12-14", "category": "feature", "company": "xAI", "impact": "notable",
  "headline": "Grok Bot 1.11.3: Bots can build and publish web apps from your chat, routines can start when Outlook mail arrives, and OneNote connects",
  "explainer": "If you use Grok Bot, you can now ask it to build a small web app in chat and publish it, with a Publish card, an App secrets card and an Apps section in your Library, and protected public apps get a generated password. Routines can now start the moment new mail reaches a connected Outlook account, Bots can read and write your OneNote notebooks, and X Premium subscribers get a Bot computer and routines with a weekly allowance.",
  "source_url": "https://grok.com/product/bot/changelog", "source_name": "Grok Bot changelog"},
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
