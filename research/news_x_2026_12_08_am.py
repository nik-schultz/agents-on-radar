"""Dec 8 AM news run (covers Mon Dec 7 ~2:35 PM CT through Tue Dec 8 ~6:40 AM CT, plus Dec 7 items the PM run didn't catch):
add 7 items, refresh X numbers for items dated since Nov 16.
Raw responses: research/x_news_measure_b1..b5_2026_12_08_am.json.txt + x_news_search*_2026_12_08_am.json.txt, local only."""
import json, glob
MEASURED = '2026-12-08T12:39:00Z'
pm = {}
for RAW in sorted(glob.glob('research/x_news_measure_*_2026_12_08_am.json.txt')):
    txt = open(RAW).read(); txt = txt[txt.index('{"data"'):]
    raw, _ = json.JSONDecoder(strict=False).raw_decode(txt)
    pm.update({p['id']: p['public_metrics'] for p in raw['data']})
print('measured', len(pm))
def xb(url, author, kind, posted):
    pid = url.rsplit('/', 1)[1]; m = pm[pid]
    return {"url": url, "author": author, "kind": kind, "likes": m['like_count'], "reposts": m.get('repost_count', m.get('retweet_count')),
            "views": m['impression_count'], "posted_at": posted, "measured_at": MEASURED}
new = [
 {"id": "nyt-sues-spacex-grok-copyright", "date": "2026-12-08", "category": "industry", "company": "xAI", "impact": "notable",
  "headline": "The New York Times sues SpaceX, claiming Grok was trained on its articles and repeats them word for word",
  "explainer": "Nothing changes in Grok for you today, but the case could shape how chatbots like Grok are allowed to answer news questions and quote paywalled articles. The Times filed in San Francisco federal court on Monday, saying Grok reproduces or closely paraphrases its stories without permission or payment; it already has similar suits against OpenAI, Microsoft and Perplexity.",
  "source_url": "https://www.theverge.com/ai-artificial-intelligence/1051811/nyt-sues-elon-musks-spacex-grok-copyright", "source_name": "The Verge"},
 {"id": "instinct-doordash-ordering", "date": "2026-12-07", "category": "feature", "company": "Instinct", "impact": "notable",
  "headline": "Instinct's AI agent can now order food, groceries and shop items from DoorDash when you text it",
  "explainer": "If you use the Instinct agent, you can connect your DoorDash account once and then just text it what you want delivered, without opening the DoorDash app. Instinct's CEO says it can pull details like a party's date and address from an invite, or fill a cart from a photo of a grocery list or recipe, so check the cart and address before it orders.",
  "source_url": "https://techcrunch.com/2026/12/07/instinct-and-doordash-team-up-for-agent-led-deliveries/", "source_name": "TechCrunch",
  "x": xb("https://x.com/noahrshinn/status/2130037682730590613", "@noahrshinn", "official", "2026-12-07")},
 {"id": "grok-bot-pages-comments-live-data", "date": "2026-12-07", "category": "feature", "company": "xAI", "impact": "notable",
  "headline": "Grok Bot can now edit its Pages from your comments, and Pages show live data from your connected apps",
  "explainer": "If Grok Bot makes you reports, memos or dashboards, you can now click any part of a Page and leave a comment, and the Bot changes just that spot instead of you describing the edit in chat. Pages also pull live numbers from your connected apps each time you open them, and each teammate sees their own data; the Page asks once before it reads, changes or runs something in a connected app (it shipped in Grok Bot 1.7.0 and was announced on Dec 7).",
  "source_url": "https://x.com/bot/status/2130059351486570836", "source_name": "@bot on X",
  "more_sources": [{"label": "Grok Bot changelog (1.7.0)", "url": "https://grok.com/product/bot/changelog"}],
  "x": xb("https://x.com/bot/status/2130059351486570836", "@bot", "official", "2026-12-07")},
 {"id": "whatsapp-scam-alert", "date": "2026-12-07", "category": "feature", "company": "Meta", "impact": "notable",
  "headline": "WhatsApp's optional Scam Alert uses an on-phone AI model to pause chats from strangers that look like scams",
  "explainer": "If you use WhatsApp, you can turn on Scam Alert (Settings > Account > Scam Alert) and it will pause a chat from an unknown sender that looks like a scam, show where they're messaging from and any groups you share, and let you block, report or keep chatting. Meta says the check runs entirely on your phone so your messages stay end-to-end encrypted; it's starting in countries where English is widely spoken, with more languages next year.",
  "source_url": "https://about.fb.com/news/2026/12/introducing-scam-alert-on-whatsapp/", "source_name": "Meta Newsroom",
  "more_sources": [{"label": "WhatsApp Blog", "url": "https://blog.whatsapp.com/scam-alert-your-new-scam-spotting-sidekick"},
                   {"label": "Engineering at Meta: how Scam Alert works", "url": "https://engineering.fb.com/2026/08/12/security/how-were-building-scam-alert-whatsapp/"}]},
 {"id": "antigravity-context-window-meter", "date": "2026-12-07", "category": "feature", "company": "Google", "impact": "minor",
  "headline": "Google Antigravity can now show how full the agent's memory for your conversation is",
  "explainer": "If you code with Google Antigravity, you can turn on a meter (Settings > Appearance > Advanced Settings) that shows how full the context window is, and click it for a breakdown. It helps you see when a long session is about to run out of room so you can start a fresh one.",
  "source_url": "https://x.com/antigravity/status/2130104762607484967", "source_name": "@antigravity on X",
  "x": xb("https://x.com/antigravity/status/2130104762607484967", "@antigravity", "official", "2026-12-07")},
 {"id": "copilot-fusion-tops-coding-agent-index", "date": "2026-12-07", "category": "feature", "company": "Microsoft", "impact": "minor",
  "headline": "GitHub says Copilot Fusion now ranks first among coding agents at about a third of Claude Code's cost per task",
  "explainer": "If you code with GitHub Copilot, picking Copilot Fusion (Standard, High or Max) in the model picker lets it choose the models for each step, and paid plans get 30% off those model costs until Dec 31, 2026. GitHub says Fusion Max topped Artificial Analysis's Coding Agent Index (score 60, $4.13 per task vs $12.61 for Claude Code with Opus 5.5); you're still billed for each model it uses at that model's standard rate.",
  "source_url": "https://github.blog/ai-and-ml/copilot-fusion-1-among-coding-agents-at-one-third-the-cost/", "source_name": "GitHub Blog",
  "x": xb("https://x.com/github/status/2129988989159633268", "@github", "official", "2026-12-07")},
 {"id": "claude-tag-read-only-github", "date": "2026-12-07", "category": "feature", "company": "Anthropic", "impact": "minor",
  "headline": "Claude Tag in Slack can now answer questions about a GitHub repository without being able to change it",
  "explainer": "If your team uses Claude in Slack through Claude Tag, admins on Team and Enterprise plans can now give it read-only GitHub access, so people can ask about a codebase without Claude being able to edit it.",
  "source_url": "https://support.claude.com/en/articles/12138966-release-notes", "source_name": "Claude release notes"},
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
