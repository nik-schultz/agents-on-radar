"""Dec 21 AM news run (covers Fri Dec 18 ~2:35 PM CT through Mon Dec 21 ~6:30 AM CT, incl. weekend):
add 4 items dated 2026-12-18 (afternoon, after the PM run; no MAJOR), refresh X numbers on items dated >= 2026-12-07.
Raw responses: research/x_news_measure_b1..b2_2026_12_21_am.json.txt + x_news_*_2026_12_21_am.json.txt, local only."""
import json, glob, re
MEASURED = '2026-12-21T12:40:00Z'
def load(f):
    t = open(f).read(); return json.JSONDecoder(strict=False).raw_decode(t[t.index('{'):])[0]
pm = {}
for f in sorted(glob.glob('research/x_news_*_2026_12_21_am.json.txt')):
    for p in load(f).get('data', []):
        pm[p['id']] = p['public_metrics']
def xb(url, author, kind, posted):
    pid = url.rsplit('/', 1)[1]; m = pm[pid]
    return {"url": url, "author": author, "kind": kind, "likes": m['like_count'], "reposts": m['repost_count'],
            "views": m['impression_count'], "posted_at": posted, "measured_at": MEASURED}

new = [
 {"id": "meta-muse-glimmer-1-5", "date": "2026-12-18", "category": "model release", "company": "Meta", "impact": "notable",
  "headline": "Meta releases Muse Glimmer 1.5, a free 30B open-weights model for coding and agents that runs on a Mac or PC with one consumer GPU",
  "explainer": "If you like running AI on your own computer, you can now download Meta's Muse Glimmer 1.5 for free and run it locally, even offline, on a supported Mac or PC with a single consumer GPU; Meta says 32 GB of RAM is enough for its full 1-million-token context. It keeps the efficient 30-billion-parameter design of Glimmer 1.0 but is much stronger at coding and multi-step agent tasks, takes image and video input, and is released under the Apache 2.0 license on Hugging Face and dev.meta.ai, with smaller 4-bit versions and an open-source local runner.",
  "source_url": "https://research.meta.ai/blog/muse-glimmer-1-5", "source_name": "Meta AI Research",
  "more_sources": [{"label": "Hugging Face", "url": "https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B"}],
  "x": xb("https://x.com/AIatMeta/status/2134035004175028414", "@AIatMeta", "official", "2026-12-18")},
 {"id": "chatgpt-skydive-windows", "date": "2026-12-18", "category": "feature", "company": "OpenAI", "impact": "notable",
  "headline": "ChatGPT's Skydive, which controls your computer by voice, comes to Windows, with a free holiday trial for Plus users until January 2",
  "explainer": "If you use a Windows PC, you can now use Skydive in the ChatGPT desktop app to ask, by voice or typing, where something is on screen or to have it click and type for you while you watch. Until January 2, 2027, ChatGPT Plus and Business Standard users on Windows and Mac can try Skydive free for up to an hour a week; normally it comes with Pro plans (outside the EEA, UK and Switzerland) and Business Premium seats.",
  "source_url": "https://help.openai.com/en/articles/20001745-using-skydive-on-mac-and-windows", "source_name": "OpenAI Help Center",
  "more_sources": [{"label": "The Verge", "url": "https://www.theverge.com/ai-artificial-intelligence/1059712/openai-chatgpt-skydive-windows-voice-control"}],
  "x": xb("https://x.com/ChatGPT/status/2134029835479499198", "@ChatGPT", "official", "2026-12-18")},
 {"id": "claude-saved-logins-browser-tasks", "date": "2026-12-18", "category": "feature", "company": "Anthropic", "impact": "notable",
  "headline": "Claude can now save website logins so its cloud browser can sign in for you on later tasks",
  "explainer": "If you ask Claude to do things on websites for you, you can now save a login once (choose \"Save for next time\" when you sign in during a browser task) so Claude's cloud browser can sign in on later visits. Saved passwords are locked with your passkey and you approve each sign-in by default, or you can set a login to Always allow, in which case Anthropic holds the key that can open that password; some sites, including many banks, can't be saved. It's in beta and rolling out gradually on Pro, Max and Ultra plans in the US, in Claude and Claude Duet.",
  "source_url": "https://claude.com/changelog/saved-logins-for-browser-tasks", "source_name": "Claude changelog"},
 {"id": "meta-muse-interests-connector", "date": "2026-12-18", "category": "feature", "company": "Meta", "impact": "notable",
  "headline": "Meta's Muse adds an Interests connector that shares a summary of your Muse chats with Facebook and Instagram, on by default for new users",
  "explainer": "If you use Meta's Muse agent, check Settings > Interests: when it's on, Muse sums up your interests and shopping preferences from your chats and shares that summary (not full chats) with your Facebook and Instagram profiles, and Meta will start using it to personalize ads no earlier than March 31. It's on by default for new Muse users who have other profiles on their Meta account, so turn it off or disconnect if you don't want that; you can also review, edit or delete the summary.",
  "source_url": "https://muse.ai/blog/muse-interests-connector", "source_name": "Muse (Meta)",
  "more_sources": [{"label": "Engadget", "url": "https://www.engadget.com/2351296/meta-interests-personalize-ads-facebook-and-instagram/"},
                   {"label": "The Decoder", "url": "https://the-decoder.com/meta-turns-your-muse-ai-chats-into-personalized-instagram-and-facebook-ads/"}],
  "x": xb("https://x.com/juokaz/status/2133930026189848819", "@juokaz", "coverage", "2026-12-18")},
]
d = json.load(open('data/news.json'))
ids = {n['id'] for n in d['items']}
for n in new:
    assert n['id'] not in ids, n['id']
# refresh existing
refreshed = 0; missing = []
for it in d['items']:
    x = it.get('x')
    if not x or it['date'] < '2026-12-07':
        continue
    pid = re.search(r'/status/(\d+)', x['url']).group(1)
    if pid not in pm:
        missing.append(it['id']); continue
    m = pm[pid]
    x['likes'], x['reposts'], x['views'], x['measured_at'] = m['like_count'], m['repost_count'], m['impression_count'], MEASURED
    refreshed += 1
d['items'] = new + d['items']
json.dump(d, open('data/news.json', 'w'), indent=1, ensure_ascii=False)
open('data/news.json','a').write('\n')
print('added', len(new), 'refreshed', refreshed, 'missing', missing, 'total', len(d['items']))
for n in new: print(n['id'], json.dumps(n.get('x')))
