"""Dec 15 PM news run (covers Tue Dec 15 ~6:35 AM CT through ~2:35 PM CT, plus Claude Design-in-Claude and the UK CMA WhatsApp order from Dec 14, missed earlier):
add 13 items (no MAJOR), refresh X numbers for items dated since Nov 26 + 10 new X blocks. No model price change. Today picks automatic.
Raw responses: research/x_news_measure_b1..b9_2026_12_15_pm.json.txt + x_news_search1..6_2026_12_15_pm.json.txt, local only."""
import json, glob
MEASURED = '2026-12-15T20:32:00Z'
def load(f):
    t = open(f).read(); return json.JSONDecoder().raw_decode(t[t.index('{'):])[0]
pm = {}
for f in sorted(glob.glob('research/x_news_search*_2026_12_15_pm.json.txt')) + sorted(glob.glob('research/x_news_measure_*_2026_12_15_pm.json.txt')):
    for p in load(f).get('data', []):
        pm[p['id']] = p['public_metrics']
print('measured', len(pm))
def xb(url, author, kind, posted):
    pid = url.rsplit('/', 1)[1]; m = pm[pid]
    return {"url": url, "author": author, "kind": kind, "likes": m['like_count'], "reposts": m.get('repost_count', m.get('retweet_count')),
            "views": m['impression_count'], "posted_at": posted, "measured_at": MEASURED}
new = [
 {"id": "chatgpt-dots-email-others-for-you", "date": "2026-12-15", "category": "feature", "company": "OpenAI", "impact": "notable",
  "headline": "ChatGPT dots can now email other people for you, and dot email reaches ChatGPT Plus",
  "explainer": "If you use a ChatGPT dot on Plus, Pro or Business, you can now ask it to email people for you, like a few venues to see who can host a team dinner, and it sends from its own address, reads the replies and compares the answers. Your dot keeps you in CC by default, only you can give it instructions, and once you have approved what to send and to whom it can send without asking again. Plus users are also getting their own dot email address, so you can forward threads or CC the dot without connecting your inbox; on Enterprise, email is off by default during the preview.",
  "source_url": "https://help.openai.com/en/articles/6825453-chatgpt-release-notes", "source_name": "OpenAI (ChatGPT release notes)",
  "more_sources": [{"label": "9to5Mac", "url": "https://9to5mac.com/2026/12/15/chatgpt-dots-send-emails-on-your-behalf/"}],
  "x": xb("https://x.com/_samirism/status/2132638269951340691", "@_samirism", "coverage", "2026-12-15")},
 {"id": "gemini-mac-free-computer-use-apple-apps", "date": "2026-12-15", "category": "feature", "company": "Google", "impact": "notable",
  "headline": "Gemini for Mac: computer use is now free, and Gemini connects to Apple Mail, Messages, Notes, Reminders and Calendar",
  "explainer": "If you use the Gemini app on a Mac, you no longer need a paid Google AI plan to let it do chores on your computer, like filling web forms from a PDF or batch-editing photos, and it works in its own background window so your screen and cursor stay free (English, personal accounts 18+, in the US, India, Japan and Korea). In the US it can also read Apple Mail, Messages, Notes, Reminders and Calendar to pull out follow-ups and draft replies, and it asks you before anything is sent or saved. Gemini can now also turn folders, notes and CSVs into Docs, decks, spreadsheets and PDFs that open beside the chat, and the Windows app gets a mini chat (Alt+G), window sharing and connected folders.",
  "source_url": "https://gemini.google/release-notes/", "source_name": "Google (Gemini release notes)",
  "more_sources": [{"label": "9to5Google", "url": "https://9to5google.com/2026/12/15/gemini-mac-messages-mail/"},
                   {"label": "The Decoder", "url": "https://the-decoder.com/google-opens-background-computer-use-to-free-gemini-mac-users/"}],
  "x": xb("https://x.com/9to5mac/status/2132892692166095093", "@9to5mac", "coverage", "2026-12-15")},
 {"id": "meta-muse-windows-app", "date": "2026-12-15", "category": "feature", "company": "Meta", "impact": "notable",
  "headline": "Meta's Muse AI agent gets a Windows app in the Microsoft Store",
  "explainer": "If you use Meta's Muse agent and work on a Windows PC, you can now download a full Muse app from the Microsoft Store instead of using it in a browser, on both regular (x64) and Arm laptops. You can optionally give it permission to use your PC; it arrives about three months after the Mac app.",
  "source_url": "https://www.theverge.com/games/1056824/meta-muse-windows-app", "source_name": "The Verge",
  "x": xb("https://x.com/finkd/status/2132868314942824880", "@finkd", "official", "2026-12-15")},
 {"id": "google-lyria-4-music-model", "date": "2026-12-15", "category": "model release", "company": "Google", "impact": "notable",
  "headline": "Google releases Lyria 4, a music model that plans a whole song, builds around your own recordings and lets you redo one section or instrument",
  "explainer": "If you make music or soundtracks with AI, Lyria 4 lets you hum a melody or upload your own riff, drum loop or vocal take and have it build a full song around it, then rewrite just one verse or swap one instrument without regenerating everything. It plans songs from 45 seconds to five minutes and is rolling out in Google Flow Music, the Gemini app for eligible Google AI Ultra subscribers, and the Gemini API / AI Studio (instrumental uploads only on the API), with broader access promised later. Every track carries Google's invisible SynthID watermark, and naming an artist only counts as broad inspiration.",
  "source_url": "https://blog.google/innovation-and-ai/models-and-research/google-deepmind/lyria-4/", "source_name": "Google DeepMind",
  "more_sources": [{"label": "Google Labs: Lyria 4 in Flow Music", "url": "https://blog.google/innovation-and-ai/models-and-research/google-labs/introducing-lyria-4/"},
                   {"label": "The Verge", "url": "https://www.theverge.com/ai-artificial-intelligence/1056741/google-lyria-4-ai-music"}],
  "x": xb("https://x.com/GoogleDeepMind/status/2132898781733761348", "@GoogleDeepMind", "official", "2026-12-15")},
 {"id": "google-flow-agent-60-second-videos", "date": "2026-12-15", "category": "agent launch", "company": "Google", "impact": "notable",
  "headline": "Google Flow's redesigned agent plans, generates, scores and edits multi-shot videos up to 60 seconds in one chat",
  "explainer": "If you make short videos for a product, a campaign or social media and pay for Google AI Ultra, Flow's new agent can take an idea to a finished video of up to 60 seconds in one chat thread: it drafts the shot list, creates the visuals, adds voiceover and motion graphics, and syncs music to the cuts. You can fix one frame or the voiceover timing without remaking the whole thing. It is early access on desktop web at flow.google.com, with Standard and Deep Thinking modes.",
  "source_url": "https://blog.google/innovation-and-ai/models-and-research/google-labs/google-flow-agent-preview/", "source_name": "Google",
  "x": xb("https://x.com/FlowbyGoogle/status/2132902934732300570", "@FlowbyGoogle", "official", "2026-12-15")},
 {"id": "claude-science-moves-into-claude", "date": "2026-12-15", "category": "feature", "company": "Anthropic", "impact": "minor",
  "headline": "Claude Science moves from a standalone app into Claude on web and desktop; the old app closes Dec 16 for most paid plans",
  "explainer": "If you use the Claude Science app for research, you now turn it on inside Claude at claude.ai/science, and the standalone app stops working on December 16 for Pro, Max, Ultra and Team (January 8, 2027 for Enterprise). Your work isn't moved automatically because it lives on the computer where the app is installed, so go to claude.ai/move-claude-science on that computer to bring projects, chats, files and memory over, and reconnect any lab machines or clusters. Team and Enterprise users can now share their work with colleagues; it stays in beta and included in paid plans at no extra cost.",
  "source_url": "https://claude.com/resources/articles/claude-science-easier-to-use-and-share", "source_name": "Anthropic",
  "x": xb("https://x.com/claudeai/status/2132915468659052919", "@claudeai", "official", "2026-12-15")},
 {"id": "claude-salesforce-ga-ssh-sessions-mcp-events", "date": "2026-12-15", "category": "feature", "company": "Anthropic", "impact": "minor",
  "headline": "Salesforce in Claude is generally available on Team and Enterprise; Claude Desktop SSH sessions go GA and Claude Code tests MCP events",
  "explainer": "If your company uses Salesforce and Claude Team or Enterprise, you can now add the Salesforce plugin (Customize > Plugins, after your admin connects it) to research accounts, prep for calls, check your pipeline and update records, with new skills for Marketing, Revenue Cloud and B2B Commerce and only the access your Salesforce account already has. For developers, running Claude Code on a remote machine over SSH from Claude Desktop's Code tab is now generally available on all paid plans, and an opt-in beta lets Claude Code react to events from MCP servers, like a build finishing.",
  "source_url": "https://claude.com/changelog/salesforce-in-claude-is-generally-available", "source_name": "Claude changelog",
  "more_sources": [{"label": "SSH sessions GA", "url": "https://claude.com/changelog/ssh-sessions-in-claude-desktop-are-generally-available"},
                   {"label": "MCP events beta", "url": "https://claude.com/changelog/mcp-event-subscriptions-in-claude-code"}]},
 {"id": "github-copilot-cloud-computer-use-review-discount", "date": "2026-12-15", "category": "feature", "company": "Microsoft", "impact": "minor",
  "headline": "GitHub Copilot can now use a computer in its cloud sandbox to run and test apps; Copilot code review Max and Adaptive go GA with 30% off through Dec 31",
  "explainer": "If you or your developers use GitHub Copilot, its cloud sessions can now open desktop apps and a browser to run, test and debug what it built, and send you screenshots or videos of what it did, from the Copilot app, VS Code, github.com or GitHub Mobile. Copilot code review's Adaptive and Max settings are now generally available, automatic Adaptive reviews cost 30% less from December 15 to 31, 2026, and GitHub estimates an average review at about $0.25 in AI credits on Lite, $1.50 on Balanced and $10 on Max. On January 14, 2027 the default review effort changes from Balanced to Adaptive, so set Balanced in settings if you want to keep costs steady.",
  "source_url": "https://blog.github.com/changelog/2026-12-15-github-copilot-computer-use-available-on-linux-and-in-the-cloud-select-an-option/", "source_name": "GitHub changelog",
  "more_sources": [{"label": "Copilot code review GA + discount", "url": "https://blog.github.com/changelog/2026-12-15-copilot-code-review-max-adaptive-security-scans-and-holiday-discount/"},
                   {"label": "GitHub Noodles technical preview", "url": "https://blog.github.com/changelog/2026-12-15-github-noodles-in-technical-preview/"}],
  "x": xb("https://x.com/github/status/2132907338474356967", "@github", "official", "2026-12-15")},
 {"id": "chatgpt-read-aloud-new-voices", "date": "2026-12-15", "category": "feature", "company": "OpenAI", "impact": "minor",
  "headline": "ChatGPT Read Aloud gets improved voices; the old voices retire on January 5, 2027",
  "explainer": "If you have ChatGPT read answers out loud, the voices are changing to a new model. If you prefer the old ones, you can switch back on the web under Settings > Voice > Read Aloud > Model > Legacy until January 5, 2027, when the old model and the setting go away.",
  "source_url": "https://help.openai.com/en/articles/6825453-chatgpt-release-notes", "source_name": "OpenAI (ChatGPT release notes)"},
 {"id": "openai-enterprise-ai-gap-report", "date": "2026-12-15", "category": "industry", "company": "OpenAI", "impact": "minor",
  "headline": "OpenAI report: typical companies more than doubled their AI use in 2026, but the top firms pulled further ahead",
  "explainer": "If you're deciding how hard to push AI at work, OpenAI's data says the gap between typical companies and the top 10% widened from 4.9x to 8.1x between May and November 2026, and staff at leading firms were 7x as likely to regularly use agents that operate websites and software. Agent products like ChatGPT Work, Codex and dots made up 76% of enterprise output tokens by the end of November, up from 38% six months earlier. Enterprise customers can now sign in with ChatGPT to compare their organization against these benchmarks.",
  "source_url": "https://openai.com/index/enterprise-ai-in-2027", "source_name": "OpenAI",
  "more_sources": [{"label": "The Decoder", "url": "https://the-decoder.com/companies-are-using-more-ai-but-the-leaders-are-pulling-further-ahead-openai-says/"}],
  "x": xb("https://x.com/OpenAI/status/2132901997800239446", "@OpenAI", "official", "2026-12-15")},
 {"id": "anthropic-openai-meta-russia-recruitment-disrupted", "date": "2026-12-15", "category": "industry", "company": "Anthropic", "impact": "minor",
  "headline": "Anthropic, OpenAI and Meta disrupt an operation that used AI to deceptively recruit foreign nationals for Russia's war",
  "explainer": "If you or people you know see online job offers for well-paid work abroad, this report is a warning: a Moscow-based team of at least 52 people used Claude, ChatGPT and Meta's apps to run fake recruiting for 'noncombat' jobs like drivers and plumbers, promising about $15,000 up front and $2,500 a month, while recruits were meant to become frontline soldiers. Anthropic banned at least 12 accounts and published the details with Meta's findings; OpenAI published its own report.",
  "source_url": "https://www.anthropic.com/news/disrupting-deceptive-recruitment-russia", "source_name": "Anthropic",
  "x": xb("https://x.com/AnthropicAI/status/2132933588140392879", "@AnthropicAI", "official", "2026-12-15")},
 {"id": "claude-design-built-into-claude", "date": "2026-12-14", "category": "feature", "company": "Anthropic", "impact": "notable",
  "headline": "Claude Design now works inside any Claude chat on every plan, and the separate claude.ai/design site has closed",
  "explainer": "If you use Claude to make designs, you can now start one in any chat, in Claude Code or from the Artifacts page, and it opens on a full canvas, on Free, Pro, Max, Ultra, Team and Enterprise plans. The old claude.ai/design site closed on December 14, 2026; move or download any projects from it using the Help Center steps before they are deleted, because chats and comments from that site don't carry over and can no longer be read.",
  "source_url": "https://claude.com/changelog/claude-design-built-into-claude", "source_name": "Claude changelog"},
 {"id": "uk-cma-orders-whatsapp-open-to-rival-ai-agents", "date": "2026-12-14", "category": "industry", "company": "Meta", "impact": "notable",
  "headline": "UK competition regulator orders Meta to keep WhatsApp open to rival AI agents while it investigates",
  "explainer": "If you're in the UK and use an AI assistant like Instinct through WhatsApp, the CMA's interim order means Meta has to let rival AI agents keep working on WhatsApp on the same terms as before its December 9 investigation began, instead of cutting them off. The CMA is examining whether Meta is shutting out competitors to its own Muse agent; Meta says people can still get AI assistants from app stores and other places. The order covers the UK only.",
  "source_url": "https://www.gov.uk/government/news/cma-orders-meta-to-allow-rival-ai-agents-access-to-whatsapp", "source_name": "UK Competition and Markets Authority",
  "more_sources": [{"label": "TechCrunch", "url": "https://techcrunch.com/2026/12/15/uks-cma-orders-whatsapp-to-allow-other-ai-agents-after-it-blocked-instinct/"},
                   {"label": "Engadget", "url": "https://www.engadget.com/2346187/uk-orders-meta-open-whatsapp-third-party-ai-agents/"}],
  "x": xb("https://x.com/CMAgovUK/status/2132540244671029435", "@CMAgovUK", "official", "2026-12-14")},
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
