"""Dec 4 PM news run (covers Fri Dec 4 ~6:35 AM CT through ~2:35 PM CT, plus Dec 3 items missed earlier): add 6 items, refresh X numbers for items dated since Nov 14.
Raw responses: research/x_news_measure_b1..b4_2026_12_04_pm.json.txt + x_news_search*_2026_12_04_pm.json.txt, local only."""
import json, glob
MEASURED = '2026-12-04T20:33:00Z'
pm = {}
for RAW in sorted(glob.glob('research/x_news_measure_*_2026_12_04_pm.json.txt')):
    txt = open(RAW).read(); txt = txt[txt.index('{"data"'):]
    raw, _ = json.JSONDecoder(strict=False).raw_decode(txt)
    pm.update({p['id']: p['public_metrics'] for p in raw['data']})
print('measured', len(pm))
def xb(url, author, kind, posted):
    pid = url.rsplit('/', 1)[1]; m = pm[pid]
    return {"url": url, "author": author, "kind": kind, "likes": m['like_count'], "reposts": m.get('repost_count', m.get('retweet_count')),
            "views": m['impression_count'], "posted_at": posted, "measured_at": MEASURED}
new = [
 {"id": "grok-bot-calls-from-your-number", "date": "2026-12-04", "category": "feature", "company": "xAI", "impact": "notable",
  "headline": "Grok Bot can now phone businesses from your own number, and shows which of your Bots use up your plan",
  "explainer": "If you use Grok Bot, it can now place calls with your own verified phone number as the caller ID, so the dentist or cable company sees you calling; you still approve each call first, can follow a live transcript, and can take over or end it. The same update adds a detailed usage breakdown in Settings (with tips like trimming routines you no longer need), Grok Bot as Android's default assistant, iPhone home-screen widgets, voice speed from 0.5x to 2x, drawing on an image to show what to change, and X posts or X Chat messages drafted as cards you approve before they go out.",
  "source_url": "https://x.com/bot/status/2128928386970255681", "source_name": "Grok Bot on X",
  "more_sources": [{"label": "TAO Media", "url": "https://www.tao.media/grok-bot-adds-calls-from-your-own-number-usage-tracking-and-mobile-shortcuts/"},
                   {"label": "Grok Bot changelog (1.4.0: verified caller number lasts 30 days)", "url": "https://grok.com/product/bot/changelog"}],
  "x": xb("https://x.com/bot/status/2128928386970255681", "@bot", "official", "2026-12-04")},
 {"id": "openai-california-government-chatgpt", "date": "2026-12-04", "category": "industry", "company": "OpenAI", "impact": "notable",
  "headline": "California's state and local agencies can now get ChatGPT Enterprise with no per-user fee and half-price usage",
  "explainer": "If you live in California, your city hall, county office or state agency can now sign up for ChatGPT Enterprise with no monthly per-user fee, a 50% discount on usage and no minimum, so you may start dealing with offices that use AI to review documents, translate notices or process applications. Each agency decides whether and how to use it; OpenAI points to Minnesota translators and North Carolina's treasurer finding money owed to residents as examples.",
  "source_url": "https://openai.com/index/expanding-ai-access-california-government", "source_name": "OpenAI"},
 {"id": "microsoft-sico-gui-android-agent-models", "date": "2026-12-04", "category": "model release", "company": "Microsoft", "impact": "minor",
  "headline": "Microsoft releases Sico-GUI, free open models that work Android apps by looking at the screen",
  "explainer": "If you're waiting for an AI that can operate your phone's apps for you, Microsoft just published four free models (0.8B to 9B, MIT license) that read an Android screenshot and tap, type or scroll to finish a task; the 9B one completed 61.5% of the AndroidWorld test tasks. It's for developers for now: tested on emulators only, not on real phones or other apps, and there's no app to install.",
  "source_url": "https://huggingface.co/microsoft/Sico-GUI-9B", "source_name": "Microsoft on Hugging Face",
  "more_sources": [{"label": "Sico on GitHub", "url": "https://github.com/microsoft/Sico"}],
  "x": xb("https://x.com/HuggingPapers/status/2128799621275107540", "@HuggingPapers", "coverage", "2026-12-04")},
 {"id": "gemini-api-durable-implicit-caching", "date": "2026-12-04", "category": "feature", "company": "Google", "impact": "minor",
  "headline": "Gemini API keeps reused prompt parts longer, so apps built on Gemini 4 get cache discounts more often",
  "explainer": "If you use an app built on Gemini 4, it may run a little cheaper and quicker on repeat requests: Google now saves reused prompt parts to encrypted disk for up to 12 hours instead of dropping them, so more requests get the discounted cached-token price, at no extra storage fee. Nothing changes for you to do; apps with a zero-data-retention exception stay on memory-only caching.",
  "source_url": "https://ai.google.dev/gemini-api/docs/changelog", "source_name": "Gemini API changelog"},
 {"id": "meta-muse-brazil", "date": "2026-12-03", "category": "agent launch", "company": "Meta", "impact": "notable",
  "headline": "Meta's Muse personal agent launches in Brazil, in Portuguese and inside WhatsApp",
  "explainer": "If you're 18 or over in Brazil, you can now use Muse in Portuguese on iOS, Android, muse.ai or in WhatsApp to compare prices, track an order, check a flight or buy movie tickets, with more than 20 local partner connectors rolling out; it asks before it sends an email or buys anything, and it's free for most tasks with paid plans for more. In Canaltech's first-day test it couldn't calculate shipping, said Amazon Brazil blocks it, and suggested a concert that had been postponed, so double-check what it finds.",
  "source_url": "https://about.fb.com/br/news/2026/12/muse-o-agente-pessoal-de-ia-da-meta-chega-ao-brasil/", "source_name": "Meta (Brazil)",
  "more_sources": [{"label": "Canaltech hands-on (Portuguese)", "url": "https://canaltech.com.br/inteligencia-artificial/muse-chega-ao-brasil-testamos-o-agente-pessoal-de-ia-da-meta/"},
                   {"label": "g1 (Portuguese)", "url": "https://g1.globo.com/inovacao/noticia/2026/12/03/muse-ia-da-meta-que-pode-enviar-e-mails-e-reservar-viagens-por-voce-chega-ao-brasil.ghtml"}],
  "x": xb("https://x.com/Muse/status/2128463006073794792", "@Muse", "official", "2026-12-03")},
 {"id": "doordash-ai-assisted-data-breach", "date": "2026-12-03", "category": "industry", "company": "DoorDash", "impact": "notable",
  "headline": "DoorDash says hackers used automated AI tools to break in and take customers' contact details and addresses",
  "explainer": "If you use DoorDash, watch for phishing texts and emails that know your name, phone number and delivery address: DoorDash says attackers using automated AI tools got that contact information in November, though not passwords or full card or bank details, so it isn't asking you to change your password. It's one of the first big consumer breaches a company has blamed on AI tools, a reminder that the same automation that runs errands for you is being used against the services you use.",
  "source_url": "https://help.doordash.com/en-us/dashers/article/dx-november-2026-security-incident", "source_name": "DoorDash",
  "more_sources": [{"label": "BleepingComputer", "url": "https://www.bleepingcomputer.com/news/security/doordash-discloses-data-breach-caused-by-ai-powered-cyberattack/"},
                   {"label": "The Verge", "url": "https://www.theverge.com/tech/1050304/doordash-november-cyberattack-ai-tools-data-breach"}],
  "x": xb("https://x.com/Polymarket/status/2128623815705907664", "@Polymarket", "coverage", "2026-12-03")},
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
