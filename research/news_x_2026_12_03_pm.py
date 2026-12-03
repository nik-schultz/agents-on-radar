"""Dec 3 PM news run (covers Thu Dec 3 ~6:35 AM CT through ~2:40 PM CT): add 11 items, add an X block to claude-apple-watch,
add a Meta Newsroom source to meta-muse-charm-on-sale, refresh X numbers for items dated since Nov 14.
Raw responses: research/x_news_measure_b1..b8_2026_12_03_pm.json.txt + x_news_search*_2026_12_03_pm.json.txt, local only."""
import json, glob
MEASURED = '2026-12-03T20:37:00Z'
pm = {}
for RAW in sorted(glob.glob('research/x_news_measure_*_2026_12_03_pm.json.txt')):
    txt = open(RAW).read(); txt = txt[txt.index('{"data"'):]
    raw, _ = json.JSONDecoder(strict=False).raw_decode(txt)
    pm.update({p['id']: p['public_metrics'] for p in raw['data']})
print('measured', len(pm))
def xb(url, author, kind, posted):
    pid = url.rsplit('/', 1)[1]; m = pm[pid]
    return {"url": url, "author": author, "kind": kind, "likes": m['like_count'], "reposts": m.get('repost_count', m.get('retweet_count')),
            "views": m['impression_count'], "posted_at": posted, "measured_at": MEASURED}
D = "2026-12-03"
new = [
 {"id": "minimax-m4", "date": D, "category": "model release", "company": "MiniMax", "impact": "notable",
  "headline": "MiniMax launches M4, a huge new Chinese model it plans to release as a free download in the next few weeks",
  "explainer": "If you use an app or coding tool that lets you pick models (OpenRouter and OpenCode Go already list it), you can now try MiniMax's M4, which MiniMax calls its smartest model yet and says leads Chinese and open models at coding and agent tasks while still trailing the best U.S. models. The weights aren't downloadable yet: MiniMax says it will publish them after safety reviews, hopefully within a few weeks, and that it toned down some hacking skills in the public version.",
  "source_url": "https://www.minimax.io/blog/m4", "source_name": "MiniMax",
  "more_sources": [{"label": "Quartz (via Bloomberg)", "url": "https://qz.com/minimax-m4-ai-model-huawei-ascend-chips-120326"},
                   {"label": "MiniMax-M4 on GitHub (technical report)", "url": "https://github.com/MiniMax-AI/MiniMax-M4/"},
                   {"label": "OpenRouter", "url": "https://openrouter.ai/minimax/minimax-m4"}],
  "x": xb("https://x.com/MiniMax_AI/status/2128508504067436763", "@MiniMax_AI", "official", D)},
 {"id": "deepseek-open-weights-safety-policy", "date": D, "category": "industry", "company": "DeepSeek", "impact": "notable",
  "headline": "DeepSeek says its most powerful future models may stay off public download unless they pass safety red-line checks",
  "explainer": "If you rely on free DeepSeek models you can download and run yourself, future top-end ones may only come through DeepSeek's own app and API instead. Its new risk policy says a model that matches the world's best at cyberattacks, chemical or biological threats, manipulating people or escaping human control won't be released for download unless its review documents a margin of safety, and downloadable models will be tested without the extra safety filters its online service uses.",
  "source_url": "https://www.investing.com/news/economy-news/chinas-deepseek-sets-limits-on-opensource-models-as-global-ai-safety-fears-mount-5064966", "source_name": "Reuters (via Investing.com)",
  "more_sources": [{"label": "DeepSeek policy summary (PDF, Chinese)", "url": "https://static.deepseek.com/chat/transparency/a683d4a380e91fbd5582f08ac33b1afc314e51b3d335c5bdf1827cf536498e18.pdf"},
                   {"label": "Quartz", "url": "https://qz.com/deepseek-open-source-limits-safety-policy-120326"},
                   {"label": "Bloomberg Law", "url": "https://news.bloomberglaw.com/artificial-intelligence/deepseek-may-limit-open-source-releases-citing-safety-issues"}]},
 {"id": "medgemma-2-open-health-model", "date": D, "category": "model release", "company": "Google", "impact": "notable",
  "headline": "Google releases MedGemma 2, a free open health AI model, including a small version that runs offline on phones",
  "explainer": "You won't chat with MedGemma 2 yourself, but clinics and health apps can now build tools on it that pull up a patient's records, work out clinical scores and cite care guidelines, with a clinician checking the results. It's free to download (Hugging Face, Ollama and others) in a 26B version for servers and a small E4B version that runs offline on phones, tablets and laptops.",
  "source_url": "https://blog.google/innovation-and-ai/technology/health/medgemma-2/", "source_name": "Google",
  "more_sources": [{"label": "@GoogleDeepMind on X", "url": "https://x.com/GoogleDeepMind/status/2128536778009108496"}],
  "x": xb("https://x.com/sundarpichai/status/2128536733155479702", "@sundarpichai", "official", D)},
 {"id": "grok-bot-1-7-routine-logins", "date": D, "category": "feature", "company": "xAI", "impact": "notable",
  "headline": "Grok Bot 1.7 lets routines sign in with your saved logins and compares up to three hotels or rental cars",
  "explainer": "If you run routines on your own Grok Bot, they can now fill in your saved logins on the sites those logins are saved for (on an unshared Bot only, and they never change what's saved), so a routine that checks a dashboard no longer stalls at a sign-in page. Checkout is steadier too: the Bot settles the final total before showing an order card, pays with the card the Pay button names, waits for you to tap Pay again after a failed bank check, fills forms from Vault before asking you, and a required update no longer locks the app.",
  "source_url": "https://grok.com/product/bot/changelog", "source_name": "Grok Bot changelog",
  "x": xb("https://x.com/ericzakariasson/status/2128581497754145244", "@ericzakariasson", "coverage", D)},
 {"id": "claude-personal-finance-all-us-paid", "date": D, "category": "feature", "company": "Anthropic", "impact": "minor",
  "headline": "Claude's Personal Finance beta now reaches every Pro, Max and Ultra user in the US",
  "explainer": "If you pay for Claude in the US and didn't have it yet, you should now see Personal Finance, where you link bank and card accounts read-only and ask where your money went or what's due before payday. Anthropic says the beta, first launched Nov 5, has now rolled out to 100% of US Pro, Max and Ultra users.",
  "source_url": "https://x.com/claudeai/status/2128554320027066723", "source_name": "@claudeai on X",
  "more_sources": [{"label": "Claude: Introducing Personal Finance", "url": "https://claude.com/resources/articles/introducing-personal-finance-in-claude"}],
  "x": xb("https://x.com/claudeai/status/2128554320027066723", "@claudeai", "official", D)},
 {"id": "eu-meta-scam-ads-dsa-findings", "date": D, "category": "industry", "company": "Meta", "impact": "notable",
  "headline": "EU says Meta broke its online safety law by not doing enough about scam ads, including AI fakes of famous people",
  "explainer": "If you use Facebook or Instagram, treat ads where a famous person promises investment profits as likely scams: the EU says Meta didn't properly assess or stop such ads, including AI-generated impersonations, and didn't give users good enough tools to report them. These are preliminary findings that Meta rejects; if confirmed, Meta could be fined up to 6% of its worldwide yearly revenue.",
  "source_url": "https://digital-strategy.ec.europa.eu/en/news/commission-preliminarily-finds-meta-breach-digital-services-act-failure-protect-instagram-and", "source_name": "European Commission",
  "more_sources": [{"label": "AP", "url": "https://apnews.com/article/meta-scam-ads-european-union-fine-c2a5025bc30bd59fc81495f0a5a05774"},
                   {"label": "The Guardian", "url": "https://www.theguardian.com/technology/2026/dec/03/eu-accuses-meta-failing-to-protect-facebook-instagram-users-scam-ads"}],
  "x": xb("https://x.com/EU_Commission/status/2128456675837329902", "@EU_Commission", "official", D)},
 {"id": "google-pillowfort-game-maker", "date": D, "category": "feature", "company": "Google", "impact": "notable",
  "headline": "Google Labs' Pillowfort lets you make small 2D and 3D games by describing them and drawing on the screen",
  "explainer": "You can now start a playable browser game from an idea or your own sketch, then pause it and circle or scribble on the screen to show the AI what to change; others can play or remix it from a link, and you can export the project as a ZIP. It's an early Google Labs experiment built on Gemini 4, rolling out to adults in the US, India, Japan, Mexico, Nigeria, Pakistan and the Philippines with a waitlist elsewhere, and Google says your uploads aren't used to train its models.",
  "source_url": "https://blog.google/innovation-and-ai/models-and-research/google-labs/try-pillowfort/", "source_name": "Google",
  "more_sources": [{"label": "The Verge", "url": "https://www.theverge.com/tech/1049659/google-pillowfort-labs-ai-experiment-gaming"}],
  "x": xb("https://x.com/GoogleLabs/status/2128554301614420249", "@GoogleLabs", "official", D)},
 {"id": "microsoft-mai-transcribe-2-5", "date": D, "category": "model release", "company": "Microsoft", "impact": "notable",
  "headline": "Microsoft's MAI Transcribe 2.5 turns an hour of audio into text in under 6 seconds, still for $0.10",
  "explainer": "If an app you use turns meetings, calls or voice notes into text with Microsoft's model, it can switch to a more accurate version that's much better at telling who said what, at the same $0.10 per hour of audio. Microsoft says it covers 65 languages, can be given up to 10,000 names and terms to spell right, and is available now through Microsoft Foundry, OpenRouter and Vercel.",
  "source_url": "https://microsoft.ai/news/mai-transcribe-2-5/", "source_name": "Microsoft AI",
  "more_sources": [{"label": "Microsoft Foundry blog", "url": "https://techcommunity.microsoft.com/blog/azure-ai-foundry-blog/mai-transcribe-2-5-1-on-multilingual-accuracy-and-speed-at-0-10-per-hour-of-audi/4578746"},
                   {"label": "@mustafasuleyman on X", "url": "https://x.com/mustafasuleyman/status/2128534512808456242"}],
  "x": xb("https://x.com/MicrosoftAI/status/2128538723214135318", "@MicrosoftAI", "official", D)},
 {"id": "perplexity-teammates-carplay", "date": D, "category": "feature", "company": "Perplexity", "impact": "minor",
  "headline": "Perplexity's Teammates agents can now be called from CarPlay while you drive",
  "explainer": "If you use Perplexity's Teammates agents (part of the Max plan), you can now call one through Apple CarPlay and hand it work across your Computer sessions, Projects and connected apps by voice. Update the iPhone app, connect to CarPlay and call a teammate from the Teammates tab.",
  "source_url": "https://x.com/perplexity_ai/status/2128580620104475061", "source_name": "@perplexity_ai on X",
  "x": xb("https://x.com/perplexity_ai/status/2128580620104475061", "@perplexity_ai", "official", D)},
 {"id": "mistral-crashtral", "date": D, "category": "model release", "company": "Mistral", "impact": "minor",
  "headline": "Mistral's Crashtral predicts in seconds how a car crumples in a frontal crash, for carmakers' engineers",
  "explainer": "This won't show up in your chat app: it's a 1.5B-parameter physics model that car engineers can use to try many more crash designs quickly before running full simulations and real crash tests. It's an early preview, with open weights promised on Hugging Face in January 2027.",
  "source_url": "https://mistral.ai/news/mistral-crash-dynamics/", "source_name": "Mistral",
  "more_sources": [{"label": "SiliconANGLE", "url": "https://siliconangle.com/2026/12/03/mistral-introduces-crashtral-to-bring-physics-ai-simulations-to-automotive-engineering/"}],
  "x": xb("https://x.com/MistralAI/status/2128490064321679480", "@MistralAI", "official", D)},
 {"id": "gemini-api-mid-conversation-instructions", "date": D, "category": "feature", "company": "Google", "impact": "minor",
  "headline": "Gemini API lets apps change an agent's rules and tools mid-conversation without re-reading the whole chat",
  "explainer": "If you use an app built on Gemini, its agent can now be handed new rules partway through (say, 'refunds are paused') or gain and lose tools without the app paying to reprocess the whole conversation, which keeps long agent sessions cheaper and quicker. It's in public preview for all Gemini 4 models in the Interactions API, with no extra fee beyond normal input tokens.",
  "source_url": "https://blog.google/innovation-and-ai/technology/developers-tools/gemini-api-mid-conversation-updates/", "source_name": "Google",
  "x": xb("https://x.com/googledevs/status/2128581479903154540", "@googledevs", "official", D)},
]
Dd = json.load(open('data/news.json')); items = Dd['items']
have = {i['id'] for i in items}
add = [n for n in new if n['id'] not in have]
print('skipped dup', [n['id'] for n in new if n not in add])
for it in items:
    if it['id'] == 'claude-apple-watch' and not it.get('x'):
        it['x'] = xb("https://x.com/claudeai/status/2128507514912407674", "@claudeai", "official", D); print('x block added: claude-apple-watch')
    if it['id'] == 'meta-muse-charm-on-sale':
        ms = it.setdefault('more_sources', [])
        u = "https://about.fb.com/news/2026/12/meet-muse-charm-the-on-the-go-device-made-just-for-your-muse/"
        if u not in [m['url'] for m in ms]:
            ms.append({"label": "Meta Newsroom (in Meta Lab stores Dec 3)", "url": u}); print('source added: meta-muse-charm-on-sale')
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
