"""Dec 7 PM news run (covers Mon Dec 7 ~6:40 AM CT through ~2:35 PM CT, plus one Dec 4 ChatGPT release note not caught earlier):
add 8 items, upgrade meta-muse-eu to Meta's own newsroom post + official @Muse X post, refresh X numbers for items dated since Nov 16.
Raw responses: research/x_news_measure_b1..b5_2026_12_07_pm.json.txt + x_news_search*_2026_12_07_pm.json.txt, local only."""
import json, glob
MEASURED = '2026-12-07T20:33:00Z'
pm = {}
for RAW in sorted(glob.glob('research/x_news_measure_*_2026_12_07_pm.json.txt')):
    txt = open(RAW).read(); txt = txt[txt.index('{"data"'):]
    raw, _ = json.JSONDecoder(strict=False).raw_decode(txt)
    pm.update({p['id']: p['public_metrics'] for p in raw['data']})
print('measured', len(pm))
def xb(url, author, kind, posted):
    pid = url.rsplit('/', 1)[1]; m = pm[pid]
    return {"url": url, "author": author, "kind": kind, "likes": m['like_count'], "reposts": m.get('repost_count', m.get('retweet_count')),
            "views": m['impression_count'], "posted_at": posted, "measured_at": MEASURED}
new = [
 {"id": "interoperable-context-agent-standards", "date": "2026-12-07", "category": "industry", "company": "OpenAI", "impact": "notable",
  "headline": "OpenAI, Microsoft, Nvidia and Notion pledge shared standards so your AI agents can swap skills, instructions and documents",
  "explainer": "Over time this should make it easier to switch AI assistants without setting everything up again: the companies say your saved instructions, skills, plugins and shared documents should carry over to whichever agent you pick. It's a public commitment, not a product: they'll adopt and extend existing standards like MCP, AGENTS.md and Agent Skills and build new ones together, while chat histories and memories can stay private to each app.",
  "source_url": "https://interoperable-context.org/letter", "source_name": "Interoperable Context (open letter)",
  "more_sources": [{"label": "The Verge", "url": "https://www.theverge.com/ai-artificial-intelligence/1051371/nvidia-microsoft-openai-ai-agents-connect"},
                   {"label": "Bloomberg", "url": "https://www.bloomberg.com/news/articles/2026-12-07/nvidia-openai-microsoft-unite-to-make-ai-agents-more-useful"}],
  "x": xb("https://x.com/NotionHQ/status/2130002384978141426", "@NotionHQ", "official", "2026-12-07")},
 {"id": "cohere-transcribe-2-open-weights", "date": "2026-12-07", "category": "model release", "company": "Cohere", "impact": "notable",
  "headline": "Cohere releases Transcribe 2, a free open speech-to-text model, plus a Nano version small enough for laptops and phones",
  "explainer": "If you dictate or transcribe meetings, you may soon get cleaner transcripts in apps like Superwhisper, Handy and Spokenly, and the small Nano model can run on your own laptop so the audio never leaves it. Cohere says Transcribe 2 makes 30% fewer English errors than its first version, covers 14 languages, detects the language by itself, adds word-by-word timestamps, can strip out 'ums' and repeats, and doesn't invent text during silence; both models are free to download under Apache 2.0.",
  "source_url": "https://cohere.com/blog/transcribe-2", "source_name": "Cohere",
  "more_sources": [{"label": "Cohere docs changelog", "url": "https://docs.cohere.com/changelog/transcribe-2"},
                   {"label": "Hugging Face: Transcribe 2 Nano model card", "url": "https://huggingface.co/CohereLabs/cohere-transcribe-2.0-nano"},
                   {"label": "TechCrunch", "url": "https://techcrunch.com/2026/12/07/cohere-updates-its-open-source-transcription-model-launches-a-nano-version/"}],
  "x": xb("https://x.com/cohere/status/2129946885452615697", "@cohere", "official", "2026-12-07")},
 {"id": "meta-muse-carplay", "date": "2026-12-07", "category": "feature", "company": "Meta", "impact": "notable",
  "headline": "Meta's Muse agent now works in Apple CarPlay, so you can talk to it while you drive",
  "explainer": "If you use Muse on an iPhone, you can now open it on your car's CarPlay screen and chat with it by voice to hand off to-dos on the road. Meta's chief AI officer Alexandr Wang said it went live on Dec 7, the same day Muse launched in the EU and Switzerland; Claude, Gemini Live and Perplexity already offer CarPlay voice.",
  "source_url": "https://x.com/Muse/status/2129999261874246006", "source_name": "@Muse on X",
  "x": xb("https://x.com/alexandr_wang/status/2129997830320509378", "@alexandr_wang", "official", "2026-12-07")},
 {"id": "grok-build-multiplayer-agents", "date": "2026-12-07", "category": "feature", "company": "xAI", "impact": "notable",
  "headline": "Grok Build's cloud agents go multiplayer: teammates can steer the same agent from Slack, Teams, Linear, Jira or GitHub",
  "explainer": "If your team uses Grok Build, anyone can now tag @Build in a Slack or Teams thread, a Linear or Jira ticket or a GitHub pull request and add context or redirect the agent while it works, instead of waiting for whoever started it. Each person's turn uses their own logins, approvals and billing, and the agent asks the right person in the thread for permission; agents started there run under a team account, so they no longer load anyone's personal secrets, files or skills (a team admin may need to turn on Team Followups).",
  "source_url": "https://cursor.com/changelog/multiplayer-slack", "source_name": "Grok Build changelog",
  "more_sources": [{"label": "Grok Build docs: Slack integration", "url": "https://docs.grok.com/build/agents-window/integrations/slack"}],
  "x": xb("https://x.com/build/status/2130018821020987417", "@build", "official", "2026-12-07")},
 {"id": "alibaba-happywan-video-model", "date": "2026-12-07", "category": "model release", "company": "Alibaba", "impact": "notable",
  "headline": "Alibaba's HappyWan video model makes clips up to 45 seconds long in one go",
  "explainer": "If you make AI videos, you can get up to 45 seconds in a single generation instead of stitching short clips together; creator apps such as Lovart and Newtake say it's coming to them. Alibaba Cloud lists it (plus a faster 'prime' version) for text-to-video, image-to-video, video from reference images and extending a video, at up to 1080p; for now its API is listed in the China (Beijing) region.",
  "source_url": "https://help.aliyun.com/en/model-studio/newly-released-models", "source_name": "Alibaba Cloud Model Studio",
  "more_sources": [{"label": "GitHub: AlibabaCloud-Official/HappyWan", "url": "https://github.com/AlibabaCloud-Official/HappyWan"}],
  "x": xb("https://x.com/testingcatalog/status/2129994457323872469", "@testingcatalog", "coverage", "2026-12-07")},
 {"id": "google-pomelli-promo-videos", "date": "2026-12-07", "category": "feature", "company": "Google", "impact": "notable",
  "headline": "Google's free Pomelli tool now turns a few photos or phone clips into short promo videos for small businesses",
  "explainer": "If you run a small business, you can give Pomelli a few shop or product photos and get back a vertical promo video with music and text in your brand's colors and fonts, or hand it raw phone clips and get a highlight reel. It can also animate a still image into a short loop; the features are free and experimental, in English, for adults 18+ in the countries where Pomelli works.",
  "source_url": "https://blog.google/innovation-and-ai/models-and-research/google-labs/pomelli-features-update/", "source_name": "Google blog"},
 {"id": "codex-capture-plugin", "date": "2026-12-07", "category": "feature", "company": "OpenAI", "impact": "minor",
  "headline": "Codex's new Capture plugin records a short demo video of what it changed in your app",
  "explainer": "If you build software with the Codex desktop app, you can install Capture and ask for a short video or screenshots showing a change, ready to attach to a pull request. OpenAI says to check the video for anything private before you share it.",
  "source_url": "https://developers.openai.com/codex/code-review?surface=app#app-show-a-visual-change-with-capture", "source_name": "OpenAI Codex docs",
  "x": xb("https://x.com/OpenAIDevs/status/2130036423755780118", "@OpenAIDevs", "official", "2026-12-07")},
 {"id": "chatgpt-composer-predictions-pro", "date": "2026-12-04", "category": "feature", "company": "OpenAI", "impact": "minor",
  "headline": "ChatGPT Pro's suggested next message is out of beta",
  "explainer": "If you pay for personal ChatGPT Pro, you may see a suggested next message after a reply; press Tab (Space on mobile) to put it in the box and edit it before sending. Generating suggestions is free and doesn't count toward your limits; it's in Codex desktop threads first and rolling out to Codex cloud and ChatGPT Work.",
  "source_url": "https://help.openai.com/en/articles/6825453-chatgpt-release-notes", "source_name": "ChatGPT release notes"},
]
Dd = json.load(open('data/news.json')); items = Dd['items']
have = {i['id'] for i in items}
add = [n for n in new if n['id'] not in have]
print('skipped dup', [n['id'] for n in new if n not in add])
for it in items:
    if it['id'] == 'meta-muse-eu':
        it['explainer'] = ("If you live in the EU, you can now use Meta's Muse agent (free for most tasks) in its app or inside WhatsApp and hand it chores like comparing prices, "
                           "chasing a refund or keeping a family calendar, and it asks before it sends an email or buys anything. Meta says it's for adults 18+ on iOS, Android "
                           "and muse.ai with paid plans for heavier use and local shopping and travel connectors, and @Muse says Switzerland got it the same day; "
                           "the $299 Muse Charm gadget is still US-only.")
        it['source_url'] = "https://about.fb.com/news/2026/12/meet-muse-your-personal-ai-agent-now-in-the-eu/"; it['source_name'] = "Meta Newsroom"
        it['more_sources'] = [{"label": "MacRumors", "url": "https://www.macrumors.com/2026/12/07/meta-muse-ai-agent-ios-app-eu/"},
                              {"label": "@Muse: now in Switzerland", "url": "https://x.com/Muse/status/2129985640980746473"}] + \
                             [s for s in it.get('more_sources', []) if 'macrumors' not in s['url']]
        it['x'] = xb("https://x.com/Muse/status/2129940740986098044", "@Muse", "official", "2026-12-07")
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
