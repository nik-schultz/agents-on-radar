"""Dec 17 PM news run (covers Thu Dec 17 ~6:35 AM CT through ~2:30 PM CT, plus two Dec 16 items missed earlier):
add 11 items (no MAJOR), refresh X numbers for items dated since Nov 26 + new X blocks. No existing model price change.
Today picks for 2026-12-17 unchanged (set in the AM run). New company: Lovable (NEWS_CO entry added in build.py).
Raw responses: research/x_news_measure_b1..b2_2026_12_17_pm.json.txt + x_news_search1..4_2026_12_17_pm.json.txt, local only."""
import json, glob
MEASURED = '2026-12-17T20:29:00Z'
def load(f):
    t = open(f).read(); return json.JSONDecoder(strict=False).raw_decode(t[t.index('{'):])[0]
pm = {}
files = sorted(glob.glob('research/x_news_search*_2026_12_17_pm.json.txt')) + sorted(glob.glob('research/x_news_measure_*_2026_12_17_pm.json.txt'))
for f in files:
    for p in load(f).get('data', []):
        pm[p['id']] = p['public_metrics']
print('measured', len(pm))
def xb(url, author, kind, posted):
    pid = url.rsplit('/', 1)[1]; m = pm[pid]
    return {"url": url, "author": author, "kind": kind, "likes": m['like_count'], "reposts": m.get('repost_count', m.get('retweet_count')),
            "views": m['impression_count'], "posted_at": posted, "measured_at": MEASURED}
new = [
 {"id": "claude-quick-write-live-translation", "date": "2026-12-17", "category": "feature", "company": "Anthropic", "impact": "notable",
  "headline": "Claude adds quick write: hold a shortcut and talk instead of type in almost any app, plus live translation and tasks by voice",
  "explainer": "If you use the Claude desktop app on Mac, Windows or Linux, you can now turn on quick write (beta, Free, Pro, Max and Ultra) and dictate straight into almost any app or website, or ask Claude to draft or rewrite a reply right where your cursor is; it only listens while you hold the shortcut, doesn't take screenshots, and asks before reading text on screen. Anthropic also added live translation out loud on iPhone and Android (Pro and up), dictation in 60 languages and voice mode in 50, and you can now give Claude tasks in voice mode, like making slides, and keep talking while it works (Pro, Max, Ultra and Team).",
  "source_url": "https://claude.com/resources/articles/talk-instead-of-type", "source_name": "Claude (Anthropic)",
  "more_sources": [{"label": "Claude changelog", "url": "https://claude.com/changelog/dictate-with-quick-write"},
                   {"label": "TechCrunch", "url": "https://techcrunch.com/2026/12/17/claude-will-now-let-you-trigger-tasks-and-write-emails-by-voice/"},
                   {"label": "The Verge", "url": "https://www.theverge.com/ai-artificial-intelligence/1058421/anthropic-claude-quick-write-dictation"}],
  "x": xb("https://x.com/claudeai/status/2133624240683589660", "@claudeai", "official", "2026-12-17")},
 {"id": "perplexity-for-engineering", "date": "2026-12-17", "category": "agent launch", "company": "Perplexity", "impact": "notable",
  "headline": "Perplexity launches Perplexity for Engineering, a coding agent in its Mac app and CLI that keeps working after you close the laptop",
  "explainer": "If you pay for Perplexity (Pro, Max or Enterprise), you now get a coding agent in the Mac app and the Perplexity CLI that can switch between AI models from different companies in the middle of a task without losing its history, run work on your laptop, a workstation or a remote server, and hand long jobs to persistent Teammates that keep going after you close the lid. You can check on running tasks and review changes from the web, Slack, iOS or Android, Teammates ask before consequential actions, and CLI sessions use Perplexity Computer credits.",
  "source_url": "https://www.perplexity.ai/hub/blog/introducing-perplexity-for-engineering", "source_name": "Perplexity",
  "more_sources": [{"label": "9to5Mac", "url": "https://9to5mac.com/2026/12/17/perplexity-for-engineering-mac-ai-coding-agent/"},
                   {"label": "Perplexity Help Center (CLI credits)", "url": "https://www.perplexity.ai/help-center/en/articles/2026121106-perplexity-cli-credits-billing-and-plans"}],
  "x": xb("https://x.com/perplexity_ai/status/2133618005741645871", "@perplexity_ai", "official", "2026-12-17")},
 {"id": "mistral-5-nano-flash", "date": "2026-12-17", "category": "model release", "company": "Mistral", "impact": "notable",
  "headline": "Mistral releases Mistral 5 Nano and Flash previews, two open models built with NVIDIA that are cheap to run",
  "explainer": "If you pay for Mistral Vibe, you can now try the new Mistral 5 Flash and Nano models there; for everyone else they're open models anyone can download from Hugging Face or use through Mistral's API, so expect cheaper apps and tools built on them. Mistral says Flash (422B parameters, 24B active) matches recent DeepSeek, GLM and Qwen models at a smaller size, and lists preview API prices of $0.21 input / $0.60 output per million tokens for Flash and $0.105 / $0.30 for Nano, under a modified MIT open-weight license.",
  "source_url": "https://mistral.ai/news/mistral-5/", "source_name": "Mistral",
  "more_sources": [{"label": "TechCrunch", "url": "https://techcrunch.com/2026/12/17/mistral-takes-aim-at-chinas-open-ai-dominance-with-two-new-models/"}],
  "x": xb("https://x.com/MistralAI/status/2133629913743663493", "@MistralAI", "official", "2026-12-17")},
 {"id": "meta-muse-realtime-voice-api", "date": "2026-12-17", "category": "model release", "company": "Meta", "impact": "notable",
  "headline": "Meta opens Muse Realtime Voice, the voice model behind Muse, to app makers through its Model API",
  "explainer": "If you talk to Muse, nothing changes for you (this model already powers Muse's voice), but other apps can now build the same fast, natural voice into their own assistants through Meta's Model API, so you may start hearing it elsewhere. It keeps the conversation going while a text model does the work in the background, developers can tune its personality, voice and how quickly it replies, and Meta's chart puts its cost at about $1.41 per hour of input audio.",
  "source_url": "https://research.meta.ai/blog/muse-realtime-voice", "source_name": "Meta AI",
  "more_sources": [{"label": "TechCrunch", "url": "https://techcrunch.com/2026/12/17/metas-muse-wants-to-be-the-voice-of-your-app/"}],
  "x": xb("https://x.com/AIatMeta/status/2133626130967965841", "@AIatMeta", "official", "2026-12-17")},
 {"id": "lovable-native-mobile-apps", "date": "2026-12-17", "category": "feature", "company": "Lovable", "impact": "notable",
  "headline": "Lovable now builds native iPhone and Android apps from a chat and walks you through App Store and Google Play submission",
  "explainer": "If you use Lovable, you can now describe an app and get a real iPhone and Android app (or turn your existing Lovable web app into one with the same login and data), and Lovable prepares the store listing, checks it against app store rules and helps you through review. It's on all Lovable subscription plans; TechCrunch notes app store reviews could slow down as more first-time builders submit apps.",
  "source_url": "https://lovable.dev/mobile-apps", "source_name": "Lovable",
  "more_sources": [{"label": "TechCrunch", "url": "https://techcrunch.com/2026/12/17/lovable-now-lets-you-vibe-code-native-ios-and-android-apps/"}],
  "x": xb("https://x.com/antonosika/status/2133563301040963760", "@antonosika", "official", "2026-12-17")},
 {"id": "claude-conjectures-biology", "date": "2026-12-17", "category": "industry", "company": "Anthropic", "impact": "notable",
  "headline": "Anthropic publishes Claude Conjectures, hundreds of biology discoveries proposed by Claude agents, with up to $100M in grants to test them",
  "explainer": "For people using Claude day to day nothing changes, but it's a sign of where AI agents are heading: Anthropic says teams of Claude agents combed public genomics data and produced tens of thousands of candidate discoveries, and it is publishing several hundred of the best as an open catalog. They aren't confirmed by experiments yet; scientists can apply for up to $100 million in grants to test them.",
  "source_url": "https://www.anthropic.com/conjectures", "source_name": "Anthropic",
  "more_sources": [{"label": "The Decoder", "url": "https://the-decoder.com/anthropic-publishes-hundreds-of-ai-generated-biology-hypotheses/"}],
  "x": xb("https://x.com/AnthropicAI/status/2133613460378243115", "@AnthropicAI", "official", "2026-12-17")},
 {"id": "meta-muse-uber-eats", "date": "2026-12-17", "category": "feature", "company": "Meta", "impact": "minor",
  "headline": "Uber Eats is now on Muse, so you can ask Meta's agent to find food and place the order",
  "explainer": "If you use Muse, you can now connect Uber Eats and ask Muse to find what you're craving and place the order for you; by default Muse asks for your OK before important actions like a purchase. Meta and Uber didn't say which countries it covers.",
  "source_url": "https://x.com/Muse/status/2133595341396013107", "source_name": "Muse (Meta) on X",
  "more_sources": [{"label": "Uber Eats on X", "url": "https://x.com/UberEats/status/2133615033204764720"},
                   {"label": "Meta Help Center: Muse Connectors", "url": "https://www.meta.com/help/superintelligence/1687253048996149/"}],
  "x": xb("https://x.com/Muse/status/2133595341396013107", "@Muse", "official", "2026-12-17")},
 {"id": "claude-code-desktop-replies-while-working", "date": "2026-12-17", "category": "feature", "company": "Anthropic", "impact": "minor",
  "headline": "Claude Code on desktop now answers your messages while it's still working on a task",
  "explainer": "If you use Claude Code in the Claude desktop app, you can now ask how a task is going or add a request mid-task, and Claude replies quickly without stopping the work. It's rolling out now; update the app to get it.",
  "source_url": "https://x.com/ClaudeDevs/status/2133656801111679125", "source_name": "Claude Devs on X",
  "x": xb("https://x.com/ClaudeDevs/status/2133656801111679125", "@ClaudeDevs", "official", "2026-12-17")},
 {"id": "gemini-live-voice-speed", "date": "2026-12-17", "category": "feature", "company": "Google", "impact": "minor",
  "headline": "Gemini Live gets a voice speed slider on Android and iPhone",
  "explainer": "If you talk to Gemini Live, you can now make its voice faster or slower in Gemini Settings > Voice > Gemini's voice, with a Speed slider from 0.75x to 2x. 9to5Google saw it rolling out to stable users on Android and iOS, a day after Google's new Gemini Live 1 voice model.",
  "source_url": "https://9to5google.com/2026/12/17/gemini-live-voice-speed/", "source_name": "9to5Google",
  "x": xb("https://x.com/9to5Google/status/2133648859205083413", "@9to5Google", "coverage", "2026-12-17")},
 {"id": "claude-connect-multiple-google-accounts", "date": "2026-12-16", "category": "feature", "company": "Anthropic", "impact": "minor",
  "headline": "Claude can now connect more than one Gmail, Google Calendar or Google Drive account",
  "explainer": "If you have separate work and personal Google accounts, you can now connect both to Claude and search all your inboxes or find a time across your calendars in one chat. Add one in Customize > Gmail, Google Calendar or Google Drive > Add another account; it's in beta on Free, Pro and Max on claude.ai, desktop, iOS and Android.",
  "source_url": "https://claude.com/changelog/connect-multiple-google-accounts", "source_name": "Claude changelog"},
 {"id": "grok-bot-1-12-1-team-phone-switch-pr-cards", "date": "2026-12-16", "category": "feature", "company": "xAI", "impact": "minor",
  "headline": "Grok Bot 1.12.1: team admins can switch off Bot phone calls, pull request cards in chat, and 3D cross-sections",
  "explainer": "If you use Grok Bot on a team, admins now get a Phone calls switch (on by default) that stops members' Bots from placing calls or answering the texting line, and after an order your Bot can confirm a store's fraud-check email itself instead of stopping to ask. Pull request links now show a card with status and changes, long code blocks can wrap, and the 3D viewer can cut a model open along any axis.",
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
print('added', len(add), 'refreshed existing', refreshed, 'total', len(items))
