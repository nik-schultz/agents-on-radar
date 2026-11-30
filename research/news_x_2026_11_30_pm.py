"""Nov 30 PM news run (covers Mon Nov 30 ~6:40 AM CT through ~2:30 PM CT): add 8 items, refresh X numbers for items dated since Nov 14.
Raw responses: research/x_news_measure_b{1..6}_2026_11_30_pm.json.txt (108 existing + 6 new posts), local only."""
import json, glob
MEASURED = '2026-11-30T20:29:00Z'
pm = {}
for RAW in sorted(glob.glob('research/x_news_measure_b*_2026_11_30_pm.json.txt')):
    txt = open(RAW).read(); txt = txt[txt.index('{"data"'):]
    raw, _ = json.JSONDecoder(strict=False).raw_decode(txt)
    pm.update({p['id']: p['public_metrics'] for p in raw['data']})
print('measured', len(pm))
def xb(url, author, kind, posted):
    pid = url.rsplit('/', 1)[1]; m = pm[pid]
    return {"url": url, "author": author, "kind": kind, "likes": m['like_count'], "reposts": m.get('repost_count', m.get('retweet_count')),
            "views": m['impression_count'], "posted_at": posted, "measured_at": MEASURED}
new = [
 {"id": "cursor-is-now-grok-build", "date": "2026-11-30", "category": "agent launch", "company": "xAI", "impact": "notable",
  "headline": "Cursor is now Grok Build: SpaceXSI renames the AI coding app and rewrites its agent window to be 3x more responsive",
  "explainer": "If you use Cursor to build apps or websites with AI agents, nothing breaks: it's now called Grok Build, your agent sessions and choice of outside models (Claude, Gemini, GPT) carry over, and the rebuilt Agents Window loads faster and uses less memory. The new window is an open beta today with a wider rollout over the coming weeks, and from December 7 you'll tag @Build instead of @Cursor in Slack, GitHub, Linear and Jira; the brand now runs Grok (chat), Grok Build (coding), Grok Bot (AI teammates for everyday work) and the Grok API.",
  "source_url": "https://grok.com/news/cursor-is-now-grok-build", "source_name": "Grok (SpaceXSI)",
  "more_sources": [{"label": "9to5Mac", "url": "https://9to5mac.com/2026/11/30/spacex-gives-cursor-a-new-name-and-faster-interface/"},
                   {"label": "The Decoder", "url": "https://the-decoder.com/spacexsi-absorbs-cursor-into-grok-build-retiring-the-brand-it-bought-for-60-billion-in-august/"},
                   {"label": "Grok Build docs: Slack integration", "url": "https://docs.grok.com/build/agents-window/integrations/slack"}],
  "x": xb("https://x.com/build/status/2127470300136964424", "@build", "official", "2026-11-30")},
 {"id": "openai-superintelligence-limits-perplexity", "date": "2026-11-30", "category": "industry", "company": "OpenAI", "impact": "notable",
  "headline": "OpenAI calls for shared limits on how smart superintelligence can get, and says it will publish its own progress score",
  "explainer": "Nothing changes in ChatGPT today: this is a proposal from Sam Altman and Greg Brockman that AI labs agree on limits to how far AI can outpace people, with each step up allowed only after labs show safeguards are in place. OpenAI wants to use 'perplexity' (its closest stand-in for a model's IQ) as the shared yardstick, will publish its own scores over time, and says it paused training its most capable models in September for safety work; it landed the same day as Anthropic's similar call, so expect more talk of rules, not new limits on your chats.",
  "source_url": "https://openai.com/index/people-must-remain-in-control-of-the-future", "source_name": "OpenAI",
  "more_sources": [{"label": "Sam Altman on X", "url": "https://x.com/sama/status/2127475421830852976"},
                   {"label": "Investing.com", "url": "https://www.investing.com/news/stock-market-news/openai-calls-for-shared-ai-safety-standards-as-anthropic-tightens-safeguards-5056617"}],
  "x": xb("https://x.com/OpenAI/status/2127474840118702200", "@OpenAI", "official", "2026-11-30")},
 {"id": "capcut-plugin-chatgpt", "date": "2026-11-30", "category": "feature", "company": "ByteDance", "impact": "notable",
  "headline": "CapCut's video editor is now a ChatGPT plugin in the US: describe a video or upload clips and edit the draft by chatting",
  "explainer": "If you make short videos for a small business, a club or social media, you can now ask ChatGPT to build a first cut with CapCut (for example 'a 30-second vertical promo for my coffee shop with bold captions') and then fix it by chatting, like 'shorten scene 2' or 'swap the music'. It's US-only for now and you install it from the plugin directory in the ChatGPT desktop app; on web and phone you can only make a rough cut and find templates, and generating video, captions and slides needs the desktop app and may cost CapCut credits or a subscription.",
  "source_url": "https://www.capcut.com/mcp/chatgpt", "source_name": "CapCut",
  "more_sources": [{"label": "ShiftDelete.Net", "url": "https://shiftdelete.net/en/capcut-plugin-chatgpt-codex-live"},
                   {"label": "Greg Brockman on X", "url": "https://x.com/gdb/status/2127498902857236819"}],
  "x": xb("https://x.com/capcutapp/status/2127465785681658295", "@capcutapp", "official", "2026-11-30")},
 {"id": "anthropic-delays-next-model-pacing-essay", "date": "2026-11-30", "category": "industry", "company": "Anthropic", "impact": "notable",
  "headline": "Anthropic delays training its next Claude model to January for safety work, and Amodei proposes AI 'speed limit' laws",
  "explainer": "If you're waiting for the next big Claude model, expect it later: Anthropic pushed the start of training back at least six weeks, from November to January, to tighten security and alignment, and moved over 100 engineers onto safety work, though the Claude you use today doesn't change. In a new essay, CEO Dario Amodei asks lawmakers for mandatory testing, embedded government evaluators and a 60 to 90 day wait before a much smarter model may help build the next one; Anthropic itself will wait 14 days as a trial.",
  "source_url": "https://darioamodei.com/post/we-must-pace-the-frontier-part-2", "source_name": "Dario Amodei",
  "more_sources": [{"label": "TechCrunch", "url": "https://techcrunch.com/2026/11/30/anthropic-delays-its-next-ai-model-as-amodei-calls-for-laws-to-slow-the-frontier/"},
                   {"label": "CNBC", "url": "https://www.cnbc.com/2026/11/30/anthropic-delays-ai-model-pretraining-january.html"},
                   {"label": "Axios", "url": "https://www.axios.com/2026/11/30/amodei-new-essay-pacing-ai-delay"}],
  "x": xb("https://x.com/DarioAmodei/status/2127395811915145423", "@DarioAmodei", "official", "2026-11-30")},
 {"id": "google-search-history-ai-training-opt-out", "date": "2026-11-30", "category": "feature", "company": "Google", "impact": "notable",
  "headline": "Google adds a setting to keep your Search history on but stop it from training Google's AI models",
  "explainer": "If you want Google to remember your searches (for better results and easy re-finding) but don't want that activity used to train its generative AI, you'll soon be able to keep Search Services History on and opt out of AI training for future activity in Search, Maps and Shopping. It's rolling out globally over the coming months on your Search Services History page; it covers future activity only, and Gemini app chats have their own separate setting.",
  "source_url": "https://blog.google/products-and-platforms/products/search/search-services-history-controls/", "source_name": "Google Blog"},
 {"id": "apple-siri-ai-news-publishers", "date": "2026-11-30", "category": "feature", "company": "Apple", "impact": "notable",
  "headline": "Apple signs news deals with AP, BBC, CNN, The Washington Post and others so Siri AI answers draw on their reporting",
  "explainer": "If you use the new Siri AI beta, its answers about current events should be more up to date, drawing on licensed reporting from outlets like AP, BBC, CNN, The Guardian, The Washington Post, USA Today and local papers, with links to the source so you can tap through and check. Siri AI needs an Apple Intelligence device on iOS 27.2 or later, isn't available in the EU on iPhone or for under-13s, and has daily limits that Apple says it will later let you raise for a fee.",
  "source_url": "https://www.apple.com/newsroom/2026/11/apple-partnerships-expand-access-to-news-content-in-siri-ai-responses/", "source_name": "Apple Newsroom"},
 {"id": "mistral-clipstral-multimodal-embed", "date": "2026-11-30", "category": "model release", "company": "Mistral", "impact": "minor",
  "headline": "Mistral releases Clipstral, a free open model that makes photo and video collections searchable by text or image",
  "explainer": "Most people won't use this directly, but it's the kind of engine that lets an app find 'the beach photo with the red umbrella' or a scene in a video from a typed description in any language. Mistral says the 1.2B-parameter model beats open models up to about 4B parameters at image and video search, and it's free to download and use (Apache 2.0) on Hugging Face, so expect it inside photo, shopping and archive apps.",
  "source_url": "https://mistral.ai/news/mistral-multimodal-embed/", "source_name": "Mistral AI",
  "more_sources": [{"label": "Hugging Face model", "url": "https://huggingface.co/mistralai/Mistral-Multimodal-Embed-1B"},
                   {"label": "The Next Web", "url": "https://thenextweb.com/news/mistral-clipstral-multimodal-embedding"}],
  "x": xb("https://x.com/MistralAI/status/2127405079850271079", "@MistralAI", "official", "2026-11-30")},
 {"id": "aws-agentcore-payments-shopping-agents", "date": "2026-11-30", "category": "feature", "company": "Amazon", "impact": "minor",
  "headline": "AWS lets developers add checkout to shopping agents with Stripe, PayPal and Amazon Pay, with buyer approval on every charge",
  "explainer": "If a store's or app's shopping bot is built on Amazon's AgentCore, it can now take payment inside the chat, but every charge needs you to approve the exact items and total, your card details never reach the bot, and merchants can set spending limits. This is a developer tool, not something you switch on; it should mean more bots that can actually finish a purchase, with an approval step before money moves.",
  "source_url": "https://aws.amazon.com/about-aws/whats-new/2026/11/agentcore-payments-agentic-e-commerce/", "source_name": "AWS What's New",
  "more_sources": [{"label": "AgentCore payments docs", "url": "https://docs.aws.amazon.com/bedrock-agentcore/latest/devguide/payments.html"}],
  "x": xb("https://x.com/awswhatsnew/status/2127313845832315091", "@awswhatsnew", "official", "2026-11-30")},
]
Dd = json.load(open('data/news.json')); items = Dd['items']
have = {i['id'] for i in items}; links = {i['source_url'] for i in items}
add = [n for n in new if n['id'] not in have and n['source_url'] not in links]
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
