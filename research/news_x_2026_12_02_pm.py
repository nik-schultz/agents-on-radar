"""Dec 2 PM news run (covers Wed Dec 2 ~6:30 AM CT through ~2:40 PM CT): add 7 items, refresh X numbers for items dated since Nov 14.
Raw responses: research/x_news_measure_b1..b7_2026_12_02_pm.json.txt (130 existing + 7 new posts), local only."""
import json, glob
MEASURED = '2026-12-02T20:35:00Z'
pm = {}
for RAW in sorted(glob.glob('research/x_news_measure_*_2026_12_02_pm.json.txt')):
    txt = open(RAW).read(); txt = txt[txt.index('{"data"'):]
    raw, _ = json.JSONDecoder(strict=False).raw_decode(txt)
    pm.update({p['id']: p['public_metrics'] for p in raw['data']})
print('measured', len(pm))
def xb(url, author, kind, posted):
    pid = url.rsplit('/', 1)[1]; m = pm[pid]
    return {"url": url, "author": author, "kind": kind, "likes": m['like_count'], "reposts": m.get('repost_count', m.get('retweet_count')),
            "views": m['impression_count'], "posted_at": posted, "measured_at": MEASURED}
new = [
 {"id": "chatgpt-dots-plus-worldwide", "date": "2026-12-02", "category": "agent launch", "company": "OpenAI", "impact": "major",
  "headline": "OpenAI brings dots, ChatGPT's always-on agent, to the $20 Plus plan worldwide, including Europe and the UK",
  "explainer": "If you pay for ChatGPT Plus, you now get your own dot (the proactive agent that keeps working between chats) without moving up to Pro, which starts at $100 a month; it's rolling out gradually to adults 18+ and now also reaches the EEA, the UK and Switzerland. OpenAI also added an Activity view of what your dot is doing and watching, sign-ins from your 1Password vault or ChatGPT Password Manager after you approve, and a redesigned mobile app, with a dot email address coming soon; in the US, ChatGPT Wallet lets it check out after you approve each purchase.",
  "source_url": "https://openai.com/index/bringing-dots-to-more-people-in-chatgpt/", "source_name": "OpenAI",
  "more_sources": [{"label": "ChatGPT release notes", "url": "https://help.openai.com/en/articles/6825453-chatgpt-release-notes"},
                   {"label": "The Verge", "url": "https://www.theverge.com/ai-artificial-intelligence/1048500/openai-chatgpt-dots-plus-mobile-redesign"},
                   {"label": "9to5Google", "url": "https://9to5google.com/2026/12/02/openai-expands-chatgpt-dots-to-europe-as-new-capabilities-arrive/"}],
  "x": xb("https://x.com/OpenAI/status/2128136924430991456", "@OpenAI", "official", "2026-12-02")},
 {"id": "gemini-tasks-free-190-countries", "date": "2026-12-02", "category": "feature", "company": "Google", "impact": "notable",
  "headline": "Gemini's free Tasks agent expands to 190 countries and territories, but not Europe yet",
  "explainer": "If you use the Gemini app outside the six countries that got it in November, you can now (as it rolls out) pick Task next to Chat and have Gemini work in the background for free, for example clearing newsletters out of your inbox or watching flight and hotel prices within your budget. You can run up to 15 Tasks at once and pause them from the Scheduled tab; this launch doesn't include Europe.",
  "source_url": "https://9to5google.com/2026/12/02/gemini-tasks-free-world/", "source_name": "9to5Google",
  "more_sources": [{"label": "Gemini release notes (Nov 17 launch)", "url": "https://gemini.google/release-notes/"}],
  "x": xb("https://x.com/GeminiApp/status/2128202754875441383", "@GeminiApp", "official", "2026-12-02")},
 {"id": "gemini-4-live-translate", "date": "2026-12-02", "category": "model release", "company": "Google", "impact": "notable",
  "headline": "Google releases Gemini 4 Live, a voice model that starts answering over 3x faster, and a quicker live translator for 70+ languages",
  "explainer": "If you talk to Gemini Live, replies should start much sooner (Google says about 0.39 seconds, over 3x faster than Gemini 3.8 Live) and it copes better with multi-step requests; it's already in the Gemini app and rolling out in Search. Gemini 4 Live Translate cuts the wait before live translation starts to under two seconds and is rolling out in Google Translate and Google Meet; developers get both in AI Studio at the same prices as the models they replace.",
  "source_url": "https://blog.google/innovation-and-ai/models-and-research/gemini-models/gemini-4-live-gemini-4-live-translate/", "source_name": "Google (The Keyword)",
  "more_sources": [{"label": "Gemini API release notes", "url": "https://ai.google.dev/gemini-api/docs/changelog"},
                   {"label": "The Verge", "url": "https://www.theverge.com/tech/1048977/google-gemini-4-live-launch"},
                   {"label": "9to5Google", "url": "https://9to5google.com/2026/12/02/gemini-4-live/"},
                   {"label": "@GoogleDeepMind on X", "url": "https://x.com/GoogleDeepMind/status/2128176059686248660"}],
  "x": xb("https://x.com/sundarpichai/status/2128176058906399018", "@sundarpichai", "official", "2026-12-02")},
 {"id": "anthropic-wellbeing-ai-use-study", "date": "2026-12-02", "category": "industry", "company": "Anthropic", "impact": "notable",
  "headline": "Anthropic study of 2,000 Claude users: how deliberately you use AI matters more for wellbeing than how much",
  "explainer": "If you use an AI assistant a lot, the amount itself wasn't linked to how people felt about their lives: those who reached for it on purpose for specific tasks, and saw it as extending their skills, reported higher wellbeing than those who used it out of habit or felt resigned to it. Over six months, participants' confidence in their own skills dipped slightly (most among 18-24-year-olds), though Anthropic found no sign their Claude use explained it, and an observational study can't prove cause either way.",
  "source_url": "https://www.anthropic.com/research/wellbeing-ai-use", "source_name": "Anthropic",
  "x": xb("https://x.com/AnthropicAI/status/2128191064435802542", "@AnthropicAI", "official", "2026-12-02")},
 {"id": "instagram-unlabeled-ai-content-recommendations", "date": "2026-12-02", "category": "feature", "company": "Meta", "impact": "notable",
  "headline": "Instagram stops recommending realistic AI images and videos that aren't labeled as AI",
  "explainer": "If you scroll Instagram, you should see fewer unlabeled AI fakes in recommendations: creators now have to label photorealistic AI images (as well as video and audio), and unlabeled realistic AI content can no longer be recommended. Cartoons and minor AI edits don't need a label, creators are told before posting if Instagram detects AI signals, and on Facebook the 'AI creator' label becomes 'AI-generated Page'.",
  "source_url": "https://www.theverge.com/tech/1048699/instagram-unlabeled-ai-content-recommendations-blocked", "source_name": "The Verge"},
 {"id": "ai2-molmoweb-2-open-web-agents", "date": "2026-12-02", "category": "model release", "company": "Ai2", "impact": "notable",
  "headline": "Ai2 releases MolmoWeb 2, free open web agents that click, type and scroll through websites",
  "explainer": "Nothing to install for most people, but it's a free, open starting point for browser-using bots: Ai2 released MolmoWeb 2 web agents in 4B, 9B and 27B sizes with their weights and training data, able to do things like compare restaurants with open tables on Resy. Ai2 says the 27B version fully completes 46.0% of complex browsing tasks on the Odysseys test (ahead of Claude Opus 4.6's reported 44.5%) and refuses 95.5% of harmful requests.",
  "source_url": "https://allenai.org/blog/molmoweb2", "source_name": "Ai2",
  "x": xb("https://x.com/allen_ai/status/2128163475713106245", "@allen_ai", "official", "2026-12-02")},
 {"id": "aws-ai-factories-claude-openai-on-premises", "date": "2026-12-02", "category": "industry", "company": "Amazon", "impact": "minor",
  "headline": "Big organisations can now run Claude and OpenAI models inside their own data centers through AWS AI Factories",
  "explainer": "Nothing changes for personal users: this is for banks, governments and other regulated organisations, which can now have AWS install and run Claude or OpenAI models on hardware in their own buildings, with prompts and answers staying inside their own security perimeter. Developers reach the models through the same Amazon Bedrock APIs.",
  "source_url": "https://siliconangle.com/2026/12/02/aws-and-anthropic-bring-frontier-ai-to-customers-on-premises-environments/", "source_name": "SiliconANGLE",
  "more_sources": [{"label": "OpenAI (re:Invent post)", "url": "https://openai.com/index/openai-aws-reinvent-2026/"}],
  "x": xb("https://x.com/OpenAI/status/2128193948124619259", "@OpenAI", "official", "2026-12-02")},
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
