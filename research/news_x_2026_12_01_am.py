"""Dec 1 AM news run (covers Mon Nov 30 ~2:30 PM CT through Tue Dec 1 ~6:40 AM CT): add 7 items, refresh X numbers for items dated since Nov 14.
Raw responses: research/x_news_measure_b{1..7}_2026_12_01_am.json.txt (114 existing + 5 new posts), local only."""
import json, glob
MEASURED = '2026-12-01T12:40:00Z'
pm = {}
for RAW in sorted(glob.glob('research/x_news_measure_b*_2026_12_01_am.json.txt')):
    txt = open(RAW).read(); txt = txt[txt.index('{"data"'):]
    raw, _ = json.JSONDecoder(strict=False).raw_decode(txt)
    pm.update({p['id']: p['public_metrics'] for p in raw['data']})
print('measured', len(pm))
def xb(url, author, kind, posted):
    pid = url.rsplit('/', 1)[1]; m = pm[pid]
    return {"url": url, "author": author, "kind": kind, "likes": m['like_count'], "reposts": m.get('repost_count', m.get('retweet_count')),
            "views": m['impression_count'], "posted_at": posted, "measured_at": MEASURED}
new = [
 {"id": "nvidia-nemotron-4-announced", "date": "2026-12-01", "category": "model release", "company": "NVIDIA", "impact": "notable",
  "headline": "NVIDIA announces Nemotron 4, a free open model family for coding and work agents; the first one, Super, arrives in early 2027",
  "explainer": "Nothing new to download yet: Nemotron 4 Super, the first model in NVIDIA's next free open family, is due in early 2027, and NVIDIA says it writes 5x faster than others in its class while matching top models on coding and office-agent work. Bigger Ultra and cheaper Lightning versions follow, and a small 'decision' model (Nemotron 3.5 Decision) that helps bots pick the right tool or model faster is planned for mid-December; open models like these can run on a company's own computers, so private data doesn't leave the building.",
  "source_url": "https://nvidianews.nvidia.com/news/nvidia-open-models-advance-frontier-for-enterprises-and-industries", "source_name": "NVIDIA Newsroom",
  "more_sources": [{"label": "CNBC", "url": "https://www.cnbc.com/2026/12/01/nvidia-nemotron-4-open-models.html"}],
  "x": xb("https://x.com/nvidia/status/2127727212296380862", "@nvidia", "official", "2026-12-01")},
 {"id": "anthropic-claude-lattice-cryptography-papers", "date": "2026-11-30", "category": "industry", "company": "Anthropic", "impact": "notable",
  "headline": "An unreleased Claude model found a theoretical weakness in next-generation encryption; Anthropic says today's security is not at risk",
  "explainer": "Your logins, bank apps and messages are not affected: Anthropic published four math papers, found by an unreleased Claude model, including a quantum-computer method that in theory speeds up attacks on the 'post-quantum' encryption standards (ML-KEM and ML-DSA), but only at key sizes far larger than anyone uses, and outside cryptographers agree it is no practical threat. It's a sign of how capable unreleased AI models have become at hard research, and experts still advise moving to post-quantum encryption.",
  "source_url": "https://github.com/anthropics/formal-math/tree/main/lattices", "source_name": "Anthropic (GitHub)",
  "more_sources": [{"label": "CIRG: initial assessment by outside cryptographers", "url": "https://cirg.org/statements/1/"},
                   {"label": "NPR", "url": "https://www.npr.org/2026/11/30/nx-s1-6058206/anthropic-ai-lattice-advanced-encryption"},
                   {"label": "WIRED", "url": "https://www.wired.com/story/anthropic-lattice-post-quantum-encryption-research/"}],
  "x": xb("https://x.com/AnthropicAI/status/2127538548119339339", "@AnthropicAI", "official", "2026-11-30")},
 {"id": "claude-projects-team-enterprise-beta", "date": "2026-11-30", "category": "feature", "company": "Anthropic", "impact": "notable",
  "headline": "Claude's new Projects reach Team and Enterprise: one chat hands a big job to parallel threads that keep working",
  "explainer": "If your company uses Claude on a Team or Enterprise plan, you can give one project a big job (answering an RFP, sorting a support-ticket export, updating many code repos) and Claude splits it into threads that run at the same time and report back in one place, from the web, desktop or phone. Owners turn it on in Organization settings > Projects; on Team plans it switches on by default December 9 unless an Owner picks 'Keep disabled', new projects are private to whoever creates them, and they use plan limits faster than a single chat.",
  "source_url": "https://claude.com/resources/articles/claude-projects-beta-on-team-and-enterprise", "source_name": "Claude",
  "more_sources": [{"label": "Claude Help Center: turn on projects for your organization", "url": "https://support.claude.com/en/articles/18672918-turn-on-the-new-version-of-projects-for-your-team-or-enterprise-organization"}],
  "x": xb("https://x.com/claudeai/status/2127510153205608636", "@claudeai", "official", "2026-11-30")},
 {"id": "claude-dispatch-retiring-projects", "date": "2026-11-30", "category": "feature", "company": "Anthropic", "impact": "notable",
  "headline": "Claude Dispatch, the feature that runs tasks on your computer from your phone, starts shutting down December 7",
  "explainer": "If you message Claude from your phone to work on your desktop with Dispatch, save your memory and chats before it turns off for your account: in Claude Desktop go to Settings > Desktop app and pick 'Copy to project' (Pro, Max, Ultra) or 'Download files' (all plans), and check your scheduled tasks, because local Dispatch tasks stop running. The shutdown happens in stages from December 7 with a 7-day notice; the new Projects (beta, rolling out on Pro, Max and Ultra) or Cowork in the cloud take over, though Anthropic says they don't match Dispatch feature for feature, and Claude Code Remote Control isn't affected.",
  "source_url": "https://support.claude.com/en/articles/13947068-assign-tasks-from-anywhere-in-claude-cowork", "source_name": "Claude Help Center",
  "more_sources": [{"label": "XDA Developers", "url": "https://www.xda-developers.com/anthropic-is-getting-rid-of-claude-dispatch/"}],
  "x": xb("https://x.com/testingcatalog/status/2127505597075452414", "@testingcatalog", "coverage", "2026-11-30")},
 {"id": "codex-cloud-browser-desktop", "date": "2026-11-30", "category": "feature", "company": "OpenAI", "impact": "notable",
  "headline": "OpenAI's Codex can now open a browser and a desktop in the cloud to build, test and reproduce bugs in your app",
  "explainer": "If you have Codex build or fix an app for you, it can now run the app on its own cloud computer, click through it in a browser or desktop to check that a feature works or reproduce a bug, and give you a private preview link to try it yourself, all while your own computer is asleep. You can start in the Default environment without a code repository or connect GitHub or GitLab; developers can also connect over SSH, and the browser and desktop tools aren't available in every cloud task yet.",
  "source_url": "https://learn.chatgpt.com/docs/environments/cloud-environments", "source_name": "ChatGPT Learn (Codex)",
  "x": xb("https://x.com/OpenAIDevs/status/2127535412822659537", "@OpenAIDevs", "official", "2026-11-30")},
 {"id": "chatgpt-live-event-search", "date": "2026-11-30", "category": "feature", "company": "OpenAI", "impact": "notable",
  "headline": "ChatGPT can now find concerts, games, comedy and theater shows near you and link to where to buy tickets (US)",
  "explainer": "Ask ChatGPT something like 'comedy shows in Chicago this weekend' or 'what's on at this venue' and it now lists live events with details and a link to the ticket seller. It's rolling out gradually in the US for free and paid personal accounts (not Team, Business or Enterprise); ChatGPT doesn't hold or buy the ticket, so you still check out on the seller's site.",
  "source_url": "https://help.openai.com/en/articles/6825453-chatgpt-release-notes", "source_name": "ChatGPT release notes"},
 {"id": "claude-sonnet-4-5-retired-api", "date": "2026-11-30", "category": "feature", "company": "Anthropic", "impact": "minor",
  "headline": "Claude Sonnet 4.5 is retired on Anthropic's API, so bots still calling it get errors",
  "explainer": "If a bot, script or app you set up still asks for Claude Sonnet 4.5 (model id claude-sonnet-4-5-20250929), it stopped working on Anthropic's own platform on November 30 and needs to be switched to a newer Claude model; Anthropic announced the date in September. The Claude apps aren't affected, and the model is still available as a deprecated model on Amazon Bedrock.",
  "source_url": "https://platform.claude.com/docs/en/about-claude/model-deprecations", "source_name": "Claude Docs: model deprecations"},
]
Dd = json.load(open('data/news.json')); items = Dd['items']
have = {i['id'] for i in items}; links = {i['source_url'] for i in items}
add = [n for n in new if n['id'] not in have]  # ChatGPT release-notes URL is shared by several items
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
