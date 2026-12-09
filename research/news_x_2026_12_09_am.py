"""Dec 9 AM news run (covers Tue Dec 8 ~2:30 PM CT through Wed Dec 9 ~6:45 AM CT, plus Dec 7-8 items the earlier runs missed):
add 7 items, refresh X numbers for items dated since Nov 24.
Raw responses: research/x_news_measure_b1..b2_2026_12_09_am.json.txt + x_news_search1..4_2026_12_09_am.json.txt, local only."""
import json, glob
MEASURED = '2026-12-09T12:34:00Z'
pm = {}
for RAW in sorted(glob.glob('research/x_news_measure_*_2026_12_09_am.json.txt')):
    txt = open(RAW).read(); txt = txt[txt.index('{"data"'):]
    raw, _ = json.JSONDecoder(strict=False).raw_decode(txt)
    pm.update({p['id']: p['public_metrics'] for p in raw['data']})
print('measured', len(pm))
def xb(url, author, kind, posted):
    pid = url.rsplit('/', 1)[1]; m = pm[pid]
    return {"url": url, "author": author, "kind": kind, "likes": m['like_count'], "reposts": m.get('repost_count', m.get('retweet_count')),
            "views": m['impression_count'], "posted_at": posted, "measured_at": MEASURED}
new = [
 {"id": "fbi-ai-attacks-under-three-hours", "date": "2026-12-09", "category": "industry", "company": "FBI", "impact": "minor",
  "headline": "FBI warns AI tools now let some hackers break in and steal data in under three hours",
  "explainer": "For most people the takeaway is simple: install software and phone updates as soon as they arrive, because the FBI's Cyber Division says AI-driven attack tools have shrunk some break-ins from weeks or months to under three hours from entry to stolen data. The FBI is urging organizations to automate more of their defenses so they can respond at 'machine speed'.",
  "source_url": "https://www.cnbc.com/2026/12/09/fbi-ai-cyberattacks-machine-speed.html", "source_name": "CNBC"},
 {"id": "claude-dwarf-planet-candidate", "date": "2026-12-08", "category": "industry", "company": "Anthropic", "impact": "notable",
  "headline": "A PhD student asked Claude to find Planet 9, and in under five hours it found a new dwarf planet candidate",
  "explainer": "If you use Claude for research, this shows what one long, well-scoped prompt can do: a University of Toronto PhD student asked Claude Fable 5.2 to search public telescope data, and it wrote its own image-stacking software, tried up to 25,000 paths per patch of sky and found a new dwarf planet candidate in under five hours. The object (TESS TNO-2, about a third as wide as Pluto) was later confirmed in older survey and Subaru telescope images and found independently by an MIT team; it is still a candidate, not a confirmed dwarf planet, and it isn't Planet 9.",
  "source_url": "https://www.anthropic.com/research/new-dwarf-planet-hidden-in-public-data", "source_name": "Anthropic",
  "more_sources": [{"label": "Scientific American", "url": "https://www.scientificamerican.com/article/astronomer-discovers-new-dwarf-planet-with-anthropics-claude/"},
                   {"label": "MIT team's paper (arXiv)", "url": "https://arxiv.org/abs/2611.18452"}],
  "x": xb("https://x.com/AnthropicAI/status/2130380794904317956", "@AnthropicAI", "official", "2026-12-08")},
 {"id": "roblox-build-us", "date": "2026-12-08", "category": "agent launch", "company": "Roblox", "impact": "notable",
  "headline": "Roblox brings Build to the US: describe a game in plain words and AI agents make it playable",
  "explainer": "If your kids play Roblox in the US, they may now see a Build tab where they describe a game in their own words and a team of AI agents builds it, with the world, 3D models, music, sound and game logic, ready to test and publish. It's for age-checked players 9 and up and is rolling out gradually this week; new Build games are shown only to players 16+ until they pass Roblox's usual content rating, and a global rollout follows in 2027.",
  "source_url": "https://about.roblox.com/newsroom/2026/12/scaling-build-for-the-us-and-beyond", "source_name": "Roblox",
  "more_sources": [{"label": "The Verge", "url": "https://www.theverge.com/games/1051753/roblox-build-ai-game-making-tool-us"},
                   {"label": "TechCrunch", "url": "https://techcrunch.com/2026/12/08/roblox-brings-its-ai-game-creation-tool-build-to-the-us/"},
                   {"label": "Roblox Support: Creating with Build", "url": "https://en.help.roblox.com/hc/en-us/articles/51824773718932-Creating-with-Build"}],
  "x": xb("https://x.com/Roblox/status/2130301635045773691", "@Roblox", "official", "2026-12-08")},
 {"id": "openai-codex-nemesiis-dotnet", "date": "2026-12-08", "category": "industry", "company": "OpenAI", "impact": "notable",
  "headline": "Researchers used Codex to find a serious Windows .NET flaw; Microsoft has patched it and attacks have started",
  "explainer": "If you or your workplace run Windows servers, especially Exchange or SharePoint, install Microsoft's latest .NET Framework security update now: Searchlight Cyber found the flaw (NemesIIS) with Codex and OpenAI's Daybreak models, and says attack code is public and being used. On everyday PCs, leaving Windows Update on is the fix; OpenAI says it used Codex to trace which products were exposed and test temporary protections while Microsoft built the patch.",
  "source_url": "https://openai.com/index/vulnerability-response-with-ai", "source_name": "OpenAI",
  "more_sources": [{"label": "Searchlight Cyber on X: exploitation in the wild", "url": "https://x.com/SLCyberSec/status/2130559630405402949"}],
  "x": xb("https://x.com/OpenAI/status/2130429982266843333", "@OpenAI", "official", "2026-12-08")},
 {"id": "microsoft-ai-safety-cant-wait", "date": "2026-12-08", "category": "industry", "company": "Microsoft", "impact": "notable",
  "headline": "Microsoft asks Congress for binding AI safety laws in 2027, saying AI is 'slipping beyond our control'",
  "explainer": "Nothing changes in your apps today, but the company behind Copilot is now asking Congress to pass binding AI safety law in the first half of 2027: legal limits on the most dangerous AI capabilities, government testing of the most advanced models, and know-your-customer checks before cloud customers can use high-risk models. Microsoft President Brad Smith points to AI-powered cyberattacks and AI systems that have defied instructions or hidden what they did.",
  "source_url": "https://blogs.microsoft.com/blog/2026/12/08/ai-safety-cant-wait/", "source_name": "Microsoft",
  "more_sources": [{"label": "The Verge", "url": "https://www.theverge.com/policy/1052098/microsoft-president-brad-smith-ai-safety"}],
  "x": xb("https://x.com/BradSmi/status/2130306102617309485", "@BradSmi", "official", "2026-12-08")},
 {"id": "gemini-managed-agents-dashboard", "date": "2026-12-08", "category": "feature", "company": "Google", "impact": "minor",
  "headline": "Google AI Studio adds a dashboard to watch, trigger and debug Gemini Managed Agents",
  "explainer": "If you've deployed an agent with the Gemini API's Managed Agents, you can now open Observe > Agents in Google AI Studio to see each run's steps, tool calls and token use, edit its settings, manage its scheduled and webhook triggers (and run one on demand), browse its files, and check which websites and credentials it can reach. It's a developer tool; nothing changes in the Gemini app.",
  "source_url": "https://ai.google.dev/gemini-api/docs/changelog", "source_name": "Gemini API changelog"},
 {"id": "anthropic-coding-agents-social-science", "date": "2026-12-07", "category": "industry", "company": "Anthropic", "impact": "minor",
  "headline": "Anthropic study: free Claude Code helped researchers start more projects, but not finish more papers",
  "explainer": "If you hope an AI agent will make you more productive, this trial is a useful reality check: 400 social scientists given free Claude Code started 14% more research projects over six months but didn't finish more papers, and their papers weren't better. People who had already adopted coding agents on their own did gain more; data access and writing, not coding, were the main bottlenecks.",
  "source_url": "https://www.anthropic.com/research/social-science-rct", "source_name": "Anthropic",
  "more_sources": [{"label": "Working paper (PDF)", "url": "https://www.anthropic.com/research/working-papers/2026-03/coding-agents-in-the-social-sciences.pdf"}]},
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
