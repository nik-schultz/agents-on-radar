"""Dec 8 PM news run (covers Tue Dec 8 ~6:40 AM CT through ~2:30 PM CT): add 10 items, refresh X numbers for items dated since Nov 24.
Raw responses: research/x_news_measure_b1..b2_2026_12_08_pm.json.txt + x_news_search1..3_2026_12_08_pm.json.txt, local only."""
import json, glob
MEASURED = '2026-12-08T20:28:00Z'
pm = {}
for RAW in sorted(glob.glob('research/x_news_measure_*_2026_12_08_pm.json.txt')):
    txt = open(RAW).read(); txt = txt[txt.index('{"data"'):]
    raw, _ = json.JSONDecoder(strict=False).raw_decode(txt)
    pm.update({p['id']: p['public_metrics'] for p in raw['data']})
print('measured', len(pm))
def xb(url, author, kind, posted):
    pid = url.rsplit('/', 1)[1]; m = pm[pid]
    return {"url": url, "author": author, "kind": kind, "likes": m['like_count'], "reposts": m.get('repost_count', m.get('retweet_count')),
            "views": m['impression_count'], "posted_at": posted, "measured_at": MEASURED}
new = [
 {"id": "nano-banana-3", "date": "2026-12-08", "category": "model release", "company": "Google", "impact": "major",
  "headline": "Google's Nano Banana 3 image model lets you tap any object in a picture and change just that part, or split an image into layers",
  "explainer": "If you make or edit pictures in the Gemini app, you can now tap or describe one object and change only that, split a picture into editable layers, make transparent backgrounds and keep the same character or style across images. Google calls it its best image model yet; it's rolling out today to all Gemini users 18+ (limits depend on your plan) and in Search, Gemini Notebook, Flow and Google Pics, and developers pay $30 per million image output tokens on the paid API tier (about $0.03 for a 1K image, $0.34 for 8K; no free tier).",
  "source_url": "https://blog.google/innovation-and-ai/models-and-research/gemini-models/nano-banana-3/", "source_name": "Google Blog",
  "more_sources": [{"label": "Google Blog: Nano Banana 3 in the Gemini app", "url": "https://blog.google/innovation-and-ai/products/gemini-app/nano-banana-3-gemini-app/"},
                   {"label": "9to5Google", "url": "https://9to5google.com/2026/12/08/nano-banana-3-launch/"},
                   {"label": "Gemini API pricing", "url": "https://ai.google.dev/gemini-api/docs/pricing"}],
  "x": xb("https://x.com/GoogleDeepMind/status/2130347348953845824", "@GoogleDeepMind", "official", "2026-12-08")},
 {"id": "chatgpt-dots-own-email", "date": "2026-12-08", "category": "feature", "company": "OpenAI", "impact": "notable",
  "headline": "ChatGPT dots can now get their own email address, so you can forward or CC them tasks",
  "explainer": "If you use a ChatGPT dot on a Pro or Business plan, you can give it its own email address and forward it a thread or attachment, or CC it on a conversation, and it emails you back, without connecting your inbox to ChatGPT. OpenAI's example is forwarding a contractor's invoice and asking how it compares with the quote; the dot only acts on emails and instructions from you, and on Enterprise it stays off until an admin turns it on.",
  "source_url": "https://help.openai.com/en/articles/6825453-chatgpt-release-notes", "source_name": "ChatGPT release notes"},
 {"id": "claude-quickbooks", "date": "2026-12-08", "category": "feature", "company": "Anthropic", "impact": "notable",
  "headline": "Claude can now work in QuickBooks: sort transactions, reconcile accounts and handle bills",
  "explainer": "If you keep a small business's books in QuickBooks, you can add the Intuit QuickBooks plugin in Claude (Plugins, search QuickBooks, Add) and ask it to categorize transactions, match them to invoices and bills, reconcile against bank statements, or pull profit-and-loss and cash-flow reports. It's on all Claude plans in the US on web and desktop; you choose whether Claude asks before it changes anything, and some settings let it make changes without asking, so check those first.",
  "source_url": "https://claude.com/changelog/intuit-quickbooks-in-claude", "source_name": "Claude changelog",
  "x": xb("https://x.com/claudeai/status/2130290328305565878", "@claudeai", "official", "2026-12-08")},
 {"id": "canva-cora-agent", "date": "2026-12-08", "category": "agent launch", "company": "Canva", "impact": "notable",
  "headline": "Canva launches Cora, one AI assistant that builds designs, decks, websites, sheets and social posts across the whole app",
  "explainer": "If you use Canva, you can now describe an idea once (even out loud) and Cora turns it into a matching set of editable designs, such as a landing page, a pitch deck, flyers and a month of social posts, in your brand style. It replaces Canva's earlier AI assistant, runs on Canva's own models, and is rolling out this week to free and paid users in the US, Canada, the UK, Australia and New Zealand.",
  "source_url": "https://techcrunch.com/2026/12/08/canva-launches-cora-a-new-ai-assistant-after-layoffs-and-slowing-growth/", "source_name": "TechCrunch",
  "more_sources": [{"label": "The Verge", "url": "https://www.theverge.com/tech/1052003/canva-cora-ai-agent-launch"}],
  "x": xb("https://x.com/canva/status/2130361856879624651", "@canva", "official", "2026-12-08")},
 {"id": "meta-muse-ember-1-1", "date": "2026-12-08", "category": "model release", "company": "Meta", "impact": "notable",
  "headline": "Meta's Muse Ember 1.1 small model gets smarter and 30% cheaper, and it's free to try until Dec 15",
  "explainer": "If you run helper bots or coding agents on Meta's small Muse Ember model, switching to Muse Ember 1.1 gets you better results for less: it's free in Muse Code and on the Meta Model API until Dec 15, then $0.07 in / $0.35 out per million tokens (30% below Ember 1.0) with no extra charge for long prompts. Meta says it's smarter across agents, coding and multimodal work at about half the cost per task (Artificial Analysis Intelligence Index 40.8 vs 36.1 for Ember 1.0 at max effort).",
  "source_url": "https://research.meta.ai/blog/muse-ember-1-1", "source_name": "Meta AI",
  "more_sources": [{"label": "Meta AI developers: build with Muse Ember 1.1", "url": "https://dev.meta.ai/resources/blog/build-with-muse-ember-1-1"}],
  "x": xb("https://x.com/AIatMeta/status/2130332900449001661", "@AIatMeta", "official", "2026-12-08")},
 {"id": "nori-supernori-family-agent", "date": "2026-12-08", "category": "agent launch", "company": "Nori", "impact": "notable",
  "headline": "Nori launches SuperNori, an AI agent a whole family shares for meal plans, groceries, bookings and household paperwork",
  "explainer": "If your family uses the Nori app or Family Hub screen, its new SuperNori agent can now do the jobs on your lists, like planning a week of dinners around allergies and sending the shopping list to Instacart, booking a table by phone, or turning a school form into calendar events, and it buys things only with your approval. Basic Nori stays free; SuperNori is $59.99 a year, with extras like the AI browser and phone calls sold separately or as a $6.79/month add-on; it starts today on the Family Hub and comes to app-only users next month.",
  "source_url": "https://techcrunch.com/2026/12/08/nori-launches-an-ai-agent-to-help-families-manage-their-everyday-lives/", "source_name": "TechCrunch"},
 {"id": "claude-tag-slack-ga", "date": "2026-12-08", "category": "feature", "company": "Anthropic", "impact": "notable",
  "headline": "Claude Tag in Slack is out of beta: tag Claude in a channel and hand it work",
  "explainer": "If your team is on a Claude Team or Enterprise plan, an owner can now set up Claude Tag so anyone in a Slack channel Claude has been added to can tag @Claude on a request and hand it the job. Claude posts a checklist in the thread, keeps it updated, and shares the result there; it had been in public beta until today.",
  "source_url": "https://claude.com/changelog/claude-tag-in-slack-is-generally-available", "source_name": "Claude changelog"},
 {"id": "anthropic-claude-cryptanalysis-ban", "date": "2026-12-08", "category": "industry", "company": "Anthropic", "impact": "notable",
  "headline": "Anthropic bars Claude from helping find new ways to break widely used encryption",
  "explainer": "For almost everyone nothing changes, but Claude will now refuse work aimed at breaking widely used cryptography, such as attacks on today's standard algorithms or their post-quantum replacements, and Anthropic warns some legitimate math research may get blocked too. The new Usage Policy rule and safeguards are live on Claude Opus 5.5, Fable 5.2 and Mythos 5.2, apply to every customer including verified security researchers, and are expected to touch under 0.006% of Opus sessions.",
  "source_url": "https://claude.com/changelog/cyber-safeguards-cryptanalysis", "source_name": "Claude changelog",
  "more_sources": [{"label": "TechCrunch", "url": "https://techcrunch.com/2026/12/08/anthropic-bans-use-of-claude-to-research-vulnerabilities-in-widely-used-encryption/"},
                   {"label": "CNBC", "url": "https://www.cnbc.com/2026/12/08/anthropic-claude-ai-cryptography.html"}]},
 {"id": "gemini-notebook-comics", "date": "2026-12-08", "category": "feature", "company": "Google", "impact": "minor",
  "headline": "Gemini Notebook can now turn your notes into comics",
  "explainer": "If you use Gemini Notebook, you can pick Comic in the Studio panel to turn your notes or an idea into a multi-panel comic in the style, language, format and length you choose, then use Revise to change it. It runs on the new Nano Banana 3 image model, on the web, Android and iOS.",
  "source_url": "https://blog.google/innovation-and-ai/products/gemini-notebook/comic/", "source_name": "Google Blog",
  "more_sources": [{"label": "9to5Google", "url": "https://9to5google.com/2026/12/08/gemini-notebook-redesign/"}],
  "x": xb("https://x.com/testingcatalog/status/2130376153278095784", "@testingcatalog", "coverage", "2026-12-08")},
 {"id": "chatgpt-real-estate-agent-plugin", "date": "2026-12-08", "category": "feature", "company": "OpenAI", "impact": "minor",
  "headline": "ChatGPT adds a Real Estate Agent plugin for listings, property comparisons and deal deadlines",
  "explainer": "If you're a residential real estate agent using ChatGPT, you can add the Real Estate Agent plugin to draft listing and marketing materials, compare properties, keep track of deal deadlines and write client follow-ups. It's on web and desktop for Plus, Pro, and Business Standard and Premium; some workflows need a separate app connection.",
  "source_url": "https://help.openai.com/en/articles/6825453-chatgpt-release-notes", "source_name": "ChatGPT release notes",
  "more_sources": [{"label": "Real Estate plugins in ChatGPT", "url": "https://chatgpt.com/plugins?category=real-estate"}]},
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
