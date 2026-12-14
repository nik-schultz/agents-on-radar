"""Dec 14 PM news run (covers Mon Dec 14 ~6:30 AM CT through ~2:35 PM CT, plus GitHub Copilot decision models from Dec 12, missed earlier):
add 10 items (2 MAJOR: OpenAI Skydive, Google's new Gemini agent), refresh X numbers for items dated since Nov 26 + 5 new X blocks. No model price change. Today picks automatic.
Raw responses: research/x_news_measure_b1..b2_2026_12_14_pm.json.txt + x_news_search1..6_2026_12_14_pm.json.txt, local only."""
import json, glob
MEASURED = '2026-12-14T20:33:00Z'
pm = {}
for RAW in sorted(glob.glob('research/x_news_measure_*_2026_12_14_pm.json.txt')):
    raw = json.load(open(RAW))
    pm.update({p['id']: p['public_metrics'] for p in raw['data']})
print('measured', len(pm))
def xb(url, author, kind, posted):
    pid = url.rsplit('/', 1)[1]; m = pm[pid]
    return {"url": url, "author": author, "kind": kind, "likes": m['like_count'], "reposts": m.get('repost_count', m.get('retweet_count')),
            "views": m['impression_count'], "posted_at": posted, "measured_at": MEASURED}
new = [
 {"id": "openai-skydive-chatgpt-mac", "date": "2026-12-14", "category": "agent launch", "company": "OpenAI", "impact": "major",
  "headline": "OpenAI launches Skydive: tell ChatGPT on your Mac what to do, by voice or typing, and watch it click and type for you in real time",
  "explainer": "If you pay for ChatGPT Pro and use the Mac desktop app, you can now click the new Skydive icon and just say or type what you want done on your computer, and it works through your apps while you watch, more than 10 times faster than ChatGPT's old computer use, OpenAI says. It's rolling out to Pro outside the EEA, UK and Switzerland and to Business Premium seats everywhere (Windows later); it draws on your ChatGPT and Codex usage (about 5 hours a week on Pro 100), pauses for review before things like sending a message or deleting files, and you can take over by moving your mouse or stop it by pressing Esc twice.",
  "source_url": "https://openai.com/index/meet-skydive", "source_name": "OpenAI",
  "more_sources": [{"label": "ChatGPT release notes", "url": "https://help.openai.com/en/articles/6825453-chatgpt-release-notes"},
                   {"label": "The Verge", "url": "https://www.theverge.com/ai-artificial-intelligence/1055846/openai-skydive-chatgpt-computer-use"},
                   {"label": "CNBC", "url": "https://www.cnbc.com/2026/12/14/openai-rolls-out-skydive-lets-users-control-computer-by-talking-to-it.html"}],
  "x": xb("https://x.com/OpenAI/status/2132557293476823050", "@OpenAI", "official", "2026-12-14")},
 {"id": "gemini-agent-tab-proactive", "date": "2026-12-14", "category": "agent launch", "company": "Google", "impact": "major",
  "headline": "Google launches the new Gemini agent: one free, ongoing chat that briefs you each morning and runs errands across Gmail, Calendar and the web",
  "explainer": "If you use the Gemini app in the US, Canada, Australia or South Korea, a new Agent tab gives you one continuous chat where you can ask quick questions and hand off errands, and each morning it posts a rundown of your priorities, schedule clashes and important emails. It can draft Gmail replies, update your Calendar, compare prices, sign in to sites through Google Password Manager, check out with Google Pay (US) and call businesses for you; it asks for a tap or voice OK before sending messages or buying anything. It's free on Android, iPhone, web, Mac and Windows, rolling out over the coming days, with more countries early next year.",
  "source_url": "https://blog.google/innovation-and-ai/products/gemini-app/new-gemini-agent/", "source_name": "Google",
  "more_sources": [{"label": "9to5Google", "url": "https://9to5google.com/2026/12/14/gemini-app-agent/"},
                   {"label": "TechCrunch", "url": "https://techcrunch.com/2026/12/14/googles-new-gemini-agent-takes-on-muse-and-instinct/"},
                   {"label": "CNBC", "url": "https://www.cnbc.com/2026/12/14/google-gemini-ai-agent-redesign.html"}],
  "x": xb("https://x.com/GeminiApp/status/2132521556450701476", "@GeminiApp", "official", "2026-12-14")},
 {"id": "chatgpt-chat-and-work-merged-shared-allowance", "date": "2026-12-14", "category": "feature", "company": "OpenAI", "impact": "notable",
  "headline": "ChatGPT drops its separate Chat and Work tabs, and ChatGPT and Codex now share one usage allowance",
  "explainer": "If you're on ChatGPT Plus, Pro or Business, you no longer switch to a Work tab for bigger jobs: any chat can step up to higher reasoning (automatically or with the slider in the message box) and then create files or use ChatGPT's browser to act on the web. ChatGPT and Codex now draw from one allowance, so heavy Codex use leaves less for chat; text chats on Instant stay unlimited, and Settings → Usage shows what's left and when it resets.",
  "source_url": "https://help.openai.com/en/articles/6825453-chatgpt-release-notes", "source_name": "ChatGPT release notes"},
 {"id": "gemini-4-live-agentic", "date": "2026-12-14", "category": "feature", "company": "Google", "impact": "notable",
  "headline": "Gemini Live can now do several tasks while you talk, act on what your camera sees, and keep working after you hang up",
  "explainer": "If you use Gemini Live on Android or iPhone, you can now list several errands in one go (reply to an email, add a reminder, find a dinner spot) and it works on them in parallel across Gmail, Calendar, Drive, Docs, Sheets and the web, then notifies you when they're done, even after you hang up. It runs on Google's new Gemini 4 Live model, is free, and is rolling out today in 70+ languages (not yet in the UK or EEA, Google says); it asks before sending an email or changing a shared doc or invite.",
  "source_url": "https://blog.google/innovation-and-ai/products/gemini-app/new-gemini-live-agent/", "source_name": "Google",
  "more_sources": [{"label": "9to5Google", "url": "https://9to5google.com/2026/12/14/gemini-live-agentic-google-messages/"}],
  "x": xb("https://x.com/Google/status/2132523506436903388", "@Google", "official", "2026-12-14")},
 {"id": "claude-home-screen-widgets", "date": "2026-12-14", "category": "feature", "company": "Anthropic", "impact": "notable",
  "headline": "Claude can now build you a custom phone Home Screen widget from a short description",
  "explainer": "If you pay for Claude (Pro, Max or Ultra) and use the iPhone, iPad or Android app, you can now describe a widget, like your next meeting with prep notes and a Join button or a pickleball scoreboard, and Claude makes it for your Home Screen. It's a beta; widgets can pull from an app you've connected or websites you approve, refresh about every 15 to 60 minutes, and count toward your usage limits.",
  "source_url": "https://support.claude.com/en/articles/12138966-release-notes", "source_name": "Claude release notes",
  "more_sources": [{"label": "9to5Mac", "url": "https://9to5mac.com/2026/12/14/claude-custom-iphone-home-screen-widgets/"}],
  "x": xb("https://x.com/claudeai/status/2132534213522149429", "@claudeai", "official", "2026-12-14")},
 {"id": "ios-27-3-siri-ai-actions-daily-limits", "date": "2026-12-14", "category": "pricing", "company": "Apple", "impact": "notable",
  "headline": "iOS 27.3 is out: Siri AI can act in 14 Apple apps, but now has a daily limit, with more use tied to bigger iCloud+ plans",
  "explainer": "If you use Siri AI on an iPhone 15 Pro or iPhone 16 or later, updating to iOS 27.3 lets it do things in Calendar, Mail, Messages, Photos, Safari, Files, Notes and other Apple apps (like organizing your inbox or moving up to 1,000 files in one request), but advanced requests now have a daily limit; simple ones like timers still work. Apple says iCloud+ 200 GB gives up to 2x the standard limit, 2 TB 5x, 6 TB 10x and 12 TB 20x (50 GB stays at the standard limit); Siri AI still isn't available in the EU or mainland China, and the Apple Watch features Siri Recap and Live Rewind were held back to address feedback.",
  "source_url": "https://support.apple.com/127901", "source_name": "Apple Support",
  "more_sources": [{"label": "MacRumors: iOS 27.3 release notes", "url": "https://www.macrumors.com/2026/12/14/apple-releases-ios-27-3/"},
                   {"label": "The Verge", "url": "https://www.theverge.com/tech/1055610/apple-ios-27-3-update-availability"},
                   {"label": "CNBC: Apple Watch features delayed", "url": "https://www.cnbc.com/2026/12/14/apple-delays-siri-recap-live-rewind-apple-watch.html"}],
  "x": xb("https://x.com/9to5mac/status/2132549015065563554", "@9to5mac", "coverage", "2026-12-14")},
 {"id": "grok-bot-1-11-2-say-yes-approve", "date": "2026-12-14", "category": "feature", "company": "xAI", "impact": "notable",
  "headline": "Grok Bot 1.11.2: just say yes in chat to approve an action, plus Outlook attachments and screen sharing in voice chats",
  "explainer": "If you use Grok Bot, you can now reply \"yes\" in chat to approve a single open approval card instead of tapping Yes or Pay, so read what the card says before you answer. The update also lets the Bot download attachments from your Outlook email, ask you to connect a code repository when a task needs one, and see a screen you pick during a voice chat.",
  "source_url": "https://grok.com/product/bot/changelog", "source_name": "Grok Bot changelog"},
 {"id": "south-korea-ai-for-all-free-assistant", "date": "2026-12-14", "category": "industry", "company": "South Korea", "impact": "notable",
  "headline": "South Korea launches \"AI for All,\" a free government-backed assistant built only on Korean AI models",
  "explainer": "If you live in South Korea, a free assistant from the government with SK Telecom, KT and Kakao arrives Tuesday through apps and websites, with some access by phone, text, messaging apps and TV, to help with things like reservations and applying for public benefits. It runs only on homegrown models, which independent tests rate well below the top paid assistants; a public test runs Dec 15 to 30.",
  "source_url": "https://the-decoder.com/south-korea-launches-free-government-backed-ai-service-to-rival-chatgpt/", "source_name": "The Decoder (citing Reuters)"},
 {"id": "bytedance-seed3d-3", "date": "2026-12-14", "category": "model release", "company": "ByteDance", "impact": "minor",
  "headline": "ByteDance's Seed3D 3.0 turns one to six photos into detailed 3D models, from rough drafts to 3D-print-ready parts",
  "explainer": "If you make 3D models for printing, design or games, you can try ByteDance's Seed3D 3.0 on its Jimeng platform: give it one to six reference images and pick one of five detail levels, and it builds objects split into editable parts. ByteDance hasn't published prices or its own API, and says it still struggles with faces and very small text.",
  "source_url": "https://the-decoder.com/bytedances-seed3d-3-0-generates-3d-objects-with-4k-geometry-and-8k-textures/", "source_name": "The Decoder"},
 {"id": "github-copilot-decision-models", "date": "2026-12-12", "category": "feature", "company": "Microsoft", "impact": "minor",
  "headline": "GitHub Copilot adds \"decision models\" that answer quick yes/no, multiple-choice and scoring questions for scripts and agents",
  "explainer": "If you build workflows or agents on GitHub Copilot, you can now ask small decision models (such as gpt-6-luna-decisions) structured questions, like whether an issue needs escalating, and get each answer with a probability in one quick call instead of a full chat turn. It's a public preview on all Copilot plans, through the Copilot SDK or `copilot -p --decision`, and doesn't show up in the normal model picker.",
  "source_url": "https://github.blog/changelog/2026-12-12-decision-models-in-github-copilot-cli-and-sdk/", "source_name": "GitHub changelog"},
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
