"""Dec 16 PM news run (covers Wed Dec 16 ~6:35 AM CT through ~2:30 PM CT, plus the Dec 15 Gemini for Windows update missed earlier):
add 10 items (no MAJOR), refresh X numbers for items dated since Nov 26 + new X blocks.
No model price change to existing table rows. Today picks unchanged (manual AM override).
Raw responses: research/x_news_measure_b1..b2_2026_12_16_pm.json.txt + x_news_search1..8 / x_news_lookup1..3_2026_12_16_pm.json.txt, local only."""
import json, glob
MEASURED = '2026-12-16T20:33:00Z'
def load(f):
    t = open(f).read(); return json.JSONDecoder(strict=False).raw_decode(t[t.index('{'):])[0]
pm = {}
files = sorted(glob.glob('research/x_news_search*_2026_12_16_pm.json.txt')) + sorted(glob.glob('research/x_news_lookup*_2026_12_16_pm.json.txt')) \
      + sorted(glob.glob('research/x_news_measure_*_2026_12_16_pm.json.txt'))  # measure batches last = authoritative
for f in files:
    for p in load(f).get('data', []):
        pm[p['id']] = p['public_metrics']
print('measured', len(pm))
def xb(url, author, kind, posted):
    pid = url.rsplit('/', 1)[1]; m = pm[pid]
    return {"url": url, "author": author, "kind": kind, "likes": m['like_count'], "reposts": m.get('repost_count', m.get('retweet_count')),
            "views": m['impression_count'], "posted_at": posted, "measured_at": MEASURED}
new = [
 {"id": "gemini-live-1-duplex-1", "date": "2026-12-16", "category": "model release", "company": "Google", "impact": "notable",
  "headline": "Google launches Gemini Live 1 and Gemini Live Duplex 1: voice chats that sound warmer, and a model that can listen, watch and talk at the same time",
  "explainer": "If you talk to Gemini Live on your phone, it is getting an upgrade to Gemini Live 1, with warmer, more natural voices and smoother handling of multi-step tasks, and Google says it can act on what you show it, finish a job after you hang up and take on a few to-dos at once; it's rolling out now on mobile. Gemini Live Duplex 1 is Google's first full-duplex model: it keeps listening and watching your camera or screen while it speaks, adds little \"mm-hmm\" cues and can jump in to correct you, and for now you can try it in Google AI Studio.",
  "source_url": "https://deepmind.google/blog/introducing-gemini-live-duplex-1-and-gemini-live-1/", "source_name": "Google DeepMind",
  "more_sources": [{"label": "Gemini API release notes", "url": "https://ai.google.dev/gemini-api/docs/changelog"}],
  "x": xb("https://x.com/GoogleDeepMind/status/2133291643482599751", "@GoogleDeepMind", "official", "2026-12-16")},
 {"id": "hermes-mobile-app-ios-android", "date": "2026-12-16", "category": "agent launch", "company": "Nous Research", "impact": "notable",
  "headline": "Nous Research's open-source Hermes Agent gets an official iPhone and Android app, so you can give your agent tasks and approve its actions from your phone",
  "explainer": "If you use Hermes Agent, the official Hermes mobile app is now in the iOS and Android stores, so you can chat with your agents, set up routines, approve tool calls and talk to them by voice while you're away from your desk. It connects to Hermes running on your own computer or server (free to connect, per the App Store listing) or to paid Hermes Cloud plans, and chats stay in sync with Hermes Desktop.",
  "source_url": "https://hermesagent.com/mobile", "source_name": "Nous Research (Hermes)",
  "more_sources": [{"label": "App Store listing", "url": "https://apps.apple.com/us/app/hermes-agent-by-nous-research/id6807440627"}],
  "x": xb("https://x.com/NousResearch/status/2133245112713109840", "@NousResearch", "official", "2026-12-16")},
 {"id": "grok-bot-buy-event-tickets", "date": "2026-12-16", "category": "feature", "company": "xAI", "impact": "notable",
  "headline": "Grok Bot can now buy tickets in one click for movies, concerts, games and shows near you",
  "explainer": "If you use Grok Bot, you can now ask it to find movies, concerts, games and shows near you and buy the tickets in one click. Grok Bot announced it on X with a demo video; it doesn't say which ticket sellers or countries are covered.",
  "source_url": "https://x.com/bot/status/2133260512884568351", "source_name": "Grok Bot on X",
  "x": xb("https://x.com/bot/status/2133260512884568351", "@bot", "official", "2026-12-16")},
 {"id": "meta-muse-ai-glasses-beta", "date": "2026-12-16", "category": "feature", "company": "Meta", "impact": "notable",
  "headline": "Meta's Muse AI agent starts rolling out to Meta's AI glasses in the US, and you can wake it with your Muse's name",
  "explainer": "If you have Meta AI glasses in the US, Muse is starting to roll out to them in beta: you can wake it with your Muse's name instead of \"Hey Meta\", ask it about what you're looking at (find a lamp you spotted and set a sale alert, add an event from a flyer to your calendar) and pick up the same conversation on your phone. To turn it on, open the Meta AI app; some Meta AI features like Live AI, navigation and WhatsApp calling aren't on Muse yet, and you can switch back to Meta AI in settings, with only one assistant active at a time.",
  "source_url": "https://www.theverge.com/ai-artificial-intelligence/1057612/meta-ray-ban-ai-glasses-muse", "source_name": "The Verge",
  "more_sources": [{"label": "9to5Google", "url": "https://9to5google.com/2026/12/16/muse-is-finally-rolling-out-to-meta-ai-glasses-and-its-giving-meta-ai-a-big-upgrade/"}],
  "x": xb("https://x.com/Muse/status/2133260934999318640", "@Muse", "official", "2026-12-16")},
 {"id": "claude-microsoft-365-outlook-word-powerpoint-update", "date": "2026-12-16", "category": "feature", "company": "Anthropic", "impact": "notable",
  "headline": "Claude in Outlook, Word and PowerPoint: save your email style feedback, see all Word redlines in one list, and build slides in parallel",
  "explainer": "If you use Claude inside Microsoft 365 on a paid plan, Claude in Outlook can now remember when you say a draft is too formal or too long and use that for future drafts, and it handles recurring meetings. In Word, Claude's tracked changes are listed in one place so you can accept or reject each one, with a wider sidebar; in PowerPoint it follows company templates better, picks more sensible charts and builds several slides at once. Anthropic's post also repeats that Claude for Outlook is generally available on all paid plans (it left beta on Nov 17).",
  "source_url": "https://claude.com/resources/articles/claude-for-microsoft-365-enterprise", "source_name": "Claude",
  "x": xb("https://x.com/claudeai/status/2133249367868092649", "@claudeai", "official", "2026-12-16")},
 {"id": "gemini-titanium-cyber-defense", "date": "2026-12-16", "category": "model release", "company": "Google", "impact": "notable",
  "headline": "Google introduces Gemini Titanium, a cybersecurity model for defenders that is only available to vetted partners",
  "explainer": "If you use Gemini day to day, nothing changes: Gemini Titanium is a security model for finding and fixing software vulnerabilities, and only approved partners can use it, through a new, more tightly vetted Fairwind Beacon tier. Google says it found 5x more verified vulnerabilities than competing models when tested on Chromium and is rolling it out to its own security teams.",
  "source_url": "https://blog.google/innovation-and-ai/models-and-research/gemini-models/gemini-titanium-frontier-cyber-defense/", "source_name": "Google",
  "x": xb("https://x.com/GoogleDeepMind/status/2133231054593167371", "@GoogleDeepMind", "official", "2026-12-16")},
 {"id": "claude-sign-in-with-claude-plugins", "date": "2026-12-16", "category": "feature", "company": "Anthropic", "impact": "minor",
  "headline": "Sign in with Claude lets you sign up for supported plugins, apps and websites with your Claude account",
  "explainer": "If Claude suggests a plugin in chat that needs its own account, you can now sign up or sign in with your Claude account instead of making a new login. It's in beta on Free, Pro, Max, Ultra and Team plans, starting with plugins such as Airtable, WordPress.com, Wix and Zapier.",
  "source_url": "https://claude.com/changelog", "source_name": "Claude changelog",
  "more_sources": [{"label": "9to5Mac", "url": "https://9to5mac.com/2026/12/16/sign-in-with-claude-apps-websites-plugins/"}],
  "x": xb("https://x.com/ClaudeDevs/status/2133242571098869865", "@ClaudeDevs", "official", "2026-12-16")},
 {"id": "gemini-notebook-immersive-audio-overviews", "date": "2026-12-16", "category": "feature", "company": "Google", "impact": "minor",
  "headline": "Gemini Notebook adds Immersive Audio Overviews with music, sound effects and several speakers",
  "explainer": "If you turn documents into audio in Gemini Notebook, a new Immersive Audio Overview format in beta lets you add music, sound effects, several speakers, languages and accents, for example turning vocabulary notes into a language lesson. It rolls out over the coming weeks on web and mobile to eligible consumer, Workspace and Education accounts for users 18 and older; the classic Deep Dive and Brief formats stay.",
  "source_url": "https://blog.google/innovation-and-ai/products/gemini-notebook/immersive-audio-overviews-gemini-notebook/", "source_name": "Google",
  "x": xb("https://x.com/Google/status/2133262450254393371", "@Google", "official", "2026-12-16")},
 {"id": "codex-approve-for-me-default", "date": "2026-12-16", "category": "feature", "company": "OpenAI", "impact": "minor",
  "headline": "Codex in the ChatGPT desktop app now uses \"Approve for me\" by default, so a separate AI reviewer checks actions instead of asking you",
  "explainer": "If you use Codex in the ChatGPT desktop app and never picked an approval setting, Codex now uses \"Approve for me\": a separate AI reviewer checks each action that needs approval and lets Codex continue, tries a safer approach or pauses to ask you. If you or your Business or Enterprise admin already chose a setting, nothing changes, and you can switch to \"Ask for approval\" to review requests yourself.",
  "source_url": "https://learn.chatgpt.com/docs/sandboxing/auto-review", "source_name": "OpenAI (ChatGPT Learn docs)",
  "x": xb("https://x.com/OpenAIDevs/status/2133268232807358505", "@OpenAIDevs", "official", "2026-12-16")},
 {"id": "gemini-windows-mini-chat-window-sharing-folders", "date": "2026-12-15", "category": "feature", "company": "Google", "impact": "notable",
  "headline": "Gemini app for Windows adds an Alt+G mini chat over any app, window sharing for step-by-step help, and connected local folders",
  "explainer": "If you use the Gemini app on a Windows PC, you can now press Alt+G to open a small floating chat over whatever app you're in, share an open window so Gemini can walk you through it, and connect local folders in Task mode so Gemini can sort downloads or update files in a secure sandbox with automatic backups. Mini chat and window sharing are rolling out globally, including Workspace accounts; local folders need a personal Google account (18+) and aren't available in the EEA, UK, Switzerland or Nigeria.",
  "source_url": "https://gemini.google/release-notes/", "source_name": "Gemini Apps release notes",
  "x": xb("https://x.com/GeminiApp/status/2133248076739661946", "@GeminiApp", "official", "2026-12-16")},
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
print('added', len(add), 'refreshed existing', refreshed, 'total', len(items))
