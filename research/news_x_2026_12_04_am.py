"""Dec 4 AM news run (covers Thu Dec 3 ~2:40 PM CT through Fri Dec 4 ~6:35 AM CT): add 4 items, refresh X numbers for items dated since Nov 14.
Raw responses: research/x_news_measure_b1..b8_2026_12_04_am.json.txt + x_news_search*_2026_12_04_am.json.txt, local only."""
import json, glob
MEASURED = '2026-12-04T12:33:00Z'
pm = {}
for RAW in sorted(glob.glob('research/x_news_measure_*_2026_12_04_am.json.txt')):
    txt = open(RAW).read(); txt = txt[txt.index('{"data"'):]
    raw, _ = json.JSONDecoder(strict=False).raw_decode(txt)
    pm.update({p['id']: p['public_metrics'] for p in raw['data']})
print('measured', len(pm))
def xb(url, author, kind, posted):
    pid = url.rsplit('/', 1)[1]; m = pm[pid]
    return {"url": url, "author": author, "kind": kind, "likes": m['like_count'], "reposts": m.get('repost_count', m.get('retweet_count')),
            "views": m['impression_count'], "posted_at": posted, "measured_at": MEASURED}
new = [
 {"id": "qwen4-35b-a3b-open-weights", "date": "2026-12-04", "category": "model release", "company": "Alibaba", "impact": "notable",
  "headline": "Alibaba releases Qwen4-35B-A3B, a free download model small enough to run on a good home PC",
  "explainer": "If you run AI on your own computer (with tools like Ollama or llama.cpp), you can now download Qwen4-35B-A3B for free, and Alibaba says it beats its older 27B model and matches Qwen3.8-Flash-Next at about a third of the size. It can read images, handle very long documents (a 1-million-token context) and is under the Apache 2.0 license, so apps can build on it freely; it's also on Alibaba's Qwen Cloud.",
  "source_url": "https://huggingface.co/Qwen/Qwen4-35B-A3B", "source_name": "Qwen on Hugging Face",
  "more_sources": [{"label": "Qwen Cloud model overview", "url": "https://www.qwencloud.com/models/qwen4-35b-a3b"}],
  "x": xb("https://x.com/Alibaba_Qwen/status/2128672205282435077", "@Alibaba_Qwen", "official", "2026-12-04")},
 {"id": "chatgpt-tax-checkup", "date": "2026-12-03", "category": "feature", "company": "OpenAI", "impact": "notable",
  "headline": "ChatGPT's new Tax Checkup estimates what you'll owe or get back for 2026 and flags tax breaks to check",
  "explainer": "If you use ChatGPT in the US (Free, Go, Plus or Pro) with Finances turned on, you can ask it to \"run a tax checkup\" and get an estimate of your 2026 refund or bill, plus deductions and credits to look into before year-end, without uploading documents or linking a bank first. It's for planning only: it doesn't prepare or file your return or pay anything, it can make mistakes, and OpenAI says it strips Social Security numbers only from tax documents uploaded after the checkup starts, so start the checkup before you upload.",
  "source_url": "https://help.openai.com/en/articles/6825453-chatgpt-release-notes", "source_name": "ChatGPT release notes",
  "more_sources": [{"label": "OpenAI Help: Finances in ChatGPT (Tax Checkup)", "url": "https://help.openai.com/articles/20001222"}]},
 {"id": "gemini-4-neon-ai-mode-search", "date": "2026-12-03", "category": "feature", "company": "Google", "impact": "notable",
  "headline": "Google AI Pro and Ultra subscribers can now pick Gemini 4 Neon for harder questions in Search's AI Mode",
  "explainer": "If you pay for Google AI Pro or Ultra, you can now choose Gemini 4 Neon from the model menu (the \"+\" button) in Google Search, which switches you into AI Mode, for tougher multi-step questions with fresh links from the web. It's rolling out globally; AI Mode still uses the cheaper Gemini 4 Hydrogen by default, and free users don't get the choice.",
  "source_url": "https://9to5google.com/2026/12/04/gemini-4-neon-now-available-for-ai-mode-in-google-search/", "source_name": "9to5Google",
  "more_sources": [{"label": "@rmstein (Google Search VP) on X", "url": "https://x.com/rmstein/status/2128669477265170586"}],
  "x": xb("https://x.com/Google/status/2128672364518887798", "@Google", "official", "2026-12-03")},
 {"id": "dew-browser-ai-agents", "date": "2026-12-03", "category": "agent launch", "company": "Dew", "impact": "minor",
  "headline": "Dew, a new Mac browser in the style of Arc, comes with an agent that can do tasks in the browser for you",
  "explainer": "If you're losing Arc (it shuts down later this month) and use a Mac with Apple silicon, Dew is a free alternative with workspaces and a sidebar, plus an agent you can ask to do a task in the browser or show you how to change a setting. The free plan has 500 AI credits a month, $20 a month buys 2,000, you can bring your own AI model or switch the AI off entirely, and Windows and Linux are only on the roadmap.",
  "source_url": "https://techcrunch.com/2026/12/03/dews-new-web-browser-is-an-arc-alternative-featuring-ai-agents/", "source_name": "TechCrunch",
  "more_sources": [{"label": "Dew", "url": "https://dewbrowser.com/"}],
  "x": xb("https://x.com/MahyadGhassemi/status/2127888372664615421", "@MahyadGhassemi", "official", "2026-12-01")},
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
