"""Dec 10 PM news run (covers Thu Dec 10 ~6:40 AM CT through ~2:35 PM CT):
add 10 items, refresh X numbers for items dated since Nov 26 + the 6 new X blocks.
Raw responses: research/x_news_measure_b1..b2_2026_12_10_pm.json.txt + x_news_search1..8_2026_12_10_pm.json.txt, local only."""
import json, glob
MEASURED = '2026-12-10T20:33:00Z'
pm = {}
for RAW in sorted(glob.glob('research/x_news_measure_*_2026_12_10_pm.json.txt')):
    txt = open(RAW).read(); txt = txt[txt.index('{"data"'):]
    raw, _ = json.JSONDecoder(strict=False).raw_decode(txt)
    pm.update({p['id']: p['public_metrics'] for p in raw['data']})
print('measured', len(pm))
def xb(url, author, kind, posted):
    pid = url.rsplit('/', 1)[1]; m = pm[pid]
    return {"url": url, "author": author, "kind": kind, "likes": m['like_count'], "reposts": m.get('repost_count', m.get('retweet_count')),
            "views": m['impression_count'], "posted_at": posted, "measured_at": MEASURED}
D = "2026-12-10"
new = [
 {"id": "claude-duet-out-of-research-preview", "date": D, "category": "agent launch", "company": "Anthropic", "impact": "major",
  "headline": "Claude Duet is out of research preview: no waitlist, in more than 150 countries for Pro, Max, Ultra and Team plans",
  "explainer": "If you pay for Claude Pro, Max, Ultra or Team, you can now use Claude Duet without a waitlist: it checks connected tools like your email and calendar, picks up tasks without being asked, and keeps working on its own cloud computer after you put your phone down. It now asks for approval about a third less often and lets you set standing permissions for routine actions (like posting in one Slack channel), but still asks before payments and deletions; the EEA, UK and Switzerland come next.",
  "source_url": "https://support.claude.com/en/articles/12138966-release-notes", "source_name": "Claude release notes",
  "more_sources": [{"label": "Claude blog: Work has a new rhythm with Claude Duet", "url": "https://claude.com/blog"},
                   {"label": "9to5Mac", "url": "https://9to5mac.com/2026/12/10/claude-duet-drops-waitlist-expands-to-more-than-150-countries/"}],
  "x": xb("https://x.com/claudeai/status/2131090969177334183", "@claudeai", "official", D)},
 {"id": "gemini-transcribe-1-models", "date": D, "category": "model release", "company": "Google", "impact": "notable",
  "headline": "Google launches Gemini Transcribe 1 and Transcribe Live 1, new speech-to-text models coming to the Gemini app and YouTube",
  "explainer": "If you dictate to Gemini, use captions on YouTube, or have a bot that answers phone calls, transcripts should get more accurate, including through background noise and with tricky words like medicine names. Developers get Gemini Transcribe 1 (recordings up to 8 hours, up to 8 speakers told apart) and Transcribe Live 1 (live calls in 88 languages) today, with the batch model priced 37% below the model it replaces (about $0.0032 a minute).",
  "source_url": "https://blog.google/innovation-and-ai/models-and-research/gemini-models/gemini-transcribe-1/", "source_name": "Google blog",
  "more_sources": [{"label": "Gemini API release notes", "url": "https://ai.google.dev/gemini-api/docs/changelog"},
                   {"label": "The Verge", "url": "https://www.theverge.com/news/1053977/google-gemini-transcribe-live-1-ai-audio-model"}],
  "x": xb("https://x.com/sundarpichai/status/2131077945620086944", "@sundarpichai", "official", D)},
 {"id": "gemini-connected-apps-70-realtor-calm", "date": D, "category": "feature", "company": "Google", "impact": "notable",
  "headline": "Gemini passes 70 connected apps, adding Realtor.com, Calm, Cost Plus Drugs, any.do, Read AI and GoDaddy",
  "explainer": "If you use the Gemini app, you can now connect Realtor.com to search for homes, Cost Plus Drugs to check medicine prices at local pharmacies, any.do for calendars and to-dos, Read AI for meeting recaps, Calm, GoDaddy and Hublocal, then use them by @-mentioning the app in a chat. Google says connecting Apple Health and other health apps for fitness insights is coming soon.",
  "source_url": "https://blog.google/innovation-and-ai/products/gemini-app/connected-apps/", "source_name": "Google blog",
  "x": xb("https://x.com/Google/status/2131115363450417508", "@Google", "official", D)},
 {"id": "chrome-gemini-skills-reference-files", "date": D, "category": "feature", "company": "Google", "impact": "notable",
  "headline": "Skills in Gemini in Chrome can now hold reference files, be built by chatting, and kick in automatically",
  "explainer": "If you use Gemini in Chrome, you can now attach files to a saved skill (like a style guide or your family's food restrictions), build a new skill just by describing it, and let Gemini apply the right saved skill on its own when it fits the page you're on. Skills can be imported or downloaded in the open SKILL.md format, and Google scans each one with VirusTotal for prompt injection and malicious links before it's saved.",
  "source_url": "https://blog.google/products-and-platforms/products/chrome/gemini-chrome-skills-update/", "source_name": "Google blog",
  "x": xb("https://x.com/googlechrome/status/2131103415887687919", "@googlechrome", "official", D)},
 {"id": "muse-small-business-adobe-connectors", "date": D, "category": "feature", "company": "Meta", "impact": "notable",
  "headline": "Meta's Muse adds business connectors, including Adobe Photoshop, Lightroom, Express and Acrobat tools in the US",
  "explainer": "If you run a small business and use Meta's Muse agent, you can now give it ongoing goals that it works on in the background and connect more of your business tools, and in the US the new Adobe for Muse connector lets it touch up batches of product photos, customize promo designs and turn invoices or contracts into searchable PDFs. It still brings work back for you to review and approve, such as before posting an Instagram carousel.",
  "source_url": "https://muse.ai/business", "source_name": "Meta (Muse for Small Business)",
  "more_sources": [{"label": "9to5Mac (Adobe for Muse)", "url": "https://9to5mac.com/2026/12/10/adobe-just-gave-metas-muse-a-useful-new-set-of-skills/"}],
  "x": xb("https://x.com/Muse/status/2131061270325686411", "@Muse", "official", D)},
 {"id": "anthropic-490k-people-survey-ai", "date": D, "category": "industry", "company": "Anthropic", "impact": "notable",
  "headline": "Anthropic shares what 490,074 people in 180 countries said they want from AI",
  "explainer": "If you've wondered whether other people feel the way you do about AI, Anthropic's October interviews found most people who described AI's effect on their own money said it helped, while over 80% of stories about other people said it left them worse off. Safer AI was the top ask in North America, Europe and East Asia, better and cheaper access was the top ask in Africa and Latin America, and work, friendships and the arts were what people most wanted AI to leave alone.",
  "source_url": "https://institute.anthropic.com/your-thoughts-on-ai/", "source_name": "Anthropic",
  "x": xb("https://x.com/AnthropicAI/status/2131077830750732795", "@AnthropicAI", "official", D)},
 {"id": "homeview-chatgpt-claude-gemini-apps", "date": D, "category": "feature", "company": "Apple", "impact": "notable",
  "headline": "Apple's HomeView 27.3 adds ChatGPT, Claude, Gemini and other AI chat apps",
  "explainer": "If you have an Apple HomeView and update it to 27.3 with iOS 27.3 on your iPhone, AI apps like ChatGPT, Claude and Gemini from your phone are added to its Home Screen automatically, so you can talk to your usual assistant at home. 9to5Mac says these are basic versions (CarPlay apps resized for the screen), not the full apps.",
  "source_url": "https://9to5mac.com/2026/12/10/homeview-adds-chatgpt-claude-gemini-more-with-new-update/", "source_name": "9to5Mac"},
 {"id": "ucp-checkout-youtube-ads", "date": D, "category": "feature", "company": "Google", "impact": "notable",
  "headline": "Google's agent-ready UCP checkout comes to YouTube ads in the US and to Shopify, BigCommerce, Salesforce and Stripe stores",
  "explainer": "If you watch YouTube in the US on your phone or TV, you can now buy some products straight from an ad with Google Pay without opening a new tab. It runs on the Universal Commerce Protocol, the same open standard that lets the Gemini app and AI Mode in Search check out for you, and more stores (all eligible Shopify merchants in the US, Canada and Australia, plus BigCommerce, Salesforce and Stripe sellers) can now plug in, so agent checkout will work at more shops.",
  "source_url": "https://blog.google/products-and-platforms/products/shopping/ucp-checkout-expansion/", "source_name": "Google blog"},
 {"id": "search-live-visual-responses", "date": D, "category": "feature", "company": "Google", "impact": "minor",
  "headline": "Search Live now shows on-screen visuals while you talk, powered by Gemini 4 Live",
  "explainer": "If you talk to Google Search with the Live button in the Google app, you'll now also see key details, step-by-step instructions, comparisons or lists of local stores appear on screen as it answers, with links to go deeper. It's available globally wherever AI Mode is offered, on Android and iOS.",
  "source_url": "https://blog.google/products-and-platforms/products/search/search-live-visual-responses-gemini-4-live/", "source_name": "Google blog"},
 {"id": "github-copilot-image-generation-ga", "date": D, "category": "feature", "company": "Microsoft", "impact": "minor",
  "headline": "GitHub Copilot can now make and edit images for your projects, using GPT Image 2.5 Flare",
  "explainer": "If you use a paid GitHub Copilot plan, you can now describe an image (a mockup, an illustration for a README) in chat and Copilot creates it, saves it to your project and edits it on request, with an optional visible \"Made with AI\" watermark. Images are billed separately and count toward your AI credits.",
  "source_url": "https://github.blog/changelog/2026-12-10-image-generation-in-copilot-ga/", "source_name": "GitHub changelog"},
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
T = json.load(open('data/today.json'))
T['days'][D]['picks'] = ["claude-duet-out-of-research-preview", "meta-muse-korea-taiwan-hk-gulf", "chatgpt-health-lab-results-appointments"]
json.dump(T, open('data/today.json', 'w'), indent=2, ensure_ascii=False); open('data/today.json','a').write('\n')
print('picks', T['days'][D])
