"""Dec 15 AM news run (covers Mon Dec 14 ~2:35 PM CT through Tue Dec 15 ~6:35 AM CT, plus Kling 4.5 Preview and Suno v6.1 from Dec 14 morning, missed earlier):
add 5 items (no MAJOR), refresh X numbers for items dated since Nov 26 + 4 new X blocks. No model price change. Today picks automatic.
Raw responses: research/x_news_measure_b1..b2_2026_12_15_am.json.txt + x_news_search1..3_2026_12_15_am.json.txt, local only."""
import json, glob
MEASURED = '2026-12-15T12:36:00Z'
def load(f):
    t = open(f).read(); return json.JSONDecoder().raw_decode(t[t.index('{'):])[0]
pm = {}
for f in sorted(glob.glob('research/x_news_measure_*_2026_12_15_am.json.txt')) + sorted(glob.glob('research/x_news_search*_2026_12_15_am.json.txt')):
    for p in load(f).get('data', []):
        pm[p['id']] = p['public_metrics']
print('measured', len(pm))
def xb(url, author, kind, posted):
    pid = url.rsplit('/', 1)[1]; m = pm[pid]
    return {"url": url, "author": author, "kind": kind, "likes": m['like_count'], "reposts": m.get('repost_count', m.get('retweet_count')),
            "views": m['impression_count'], "posted_at": posted, "measured_at": MEASURED}
new = [
 {"id": "sakana-code-fugu-max-v2", "date": "2026-12-15", "category": "agent launch", "company": "Sakana AI", "impact": "notable",
  "headline": "Sakana AI releases Sakana Code, a free open-source coding agent for Mac and Linux, plus Fugu Max v2, a model that hands each job to the best AI for it",
  "explainer": "If you or someone on your team uses coding agents like Codex or Claude Code, you can now try a free, open-source alternative (Apache 2.0) as a Mac desktop app or a Mac/Linux command-line tool, and it also works on documents, spreadsheets and Google Drive files, producing cited reports with charts. It runs on Fugu Max v2 by default, which Sakana says routes each task to the most suitable open or closed model and scores higher than GPT-6.2 Astra, Gemini 4 Neon and Claude Fable 5.2 on Terminal-Bench 4.0, DeepSWE and SWE-Atlas-QnA at much lower cost (Sakana's own benchmarks). Fugu Max v2 is also sold through an API at $1.00 input / $4.50 output / $0.10 cached per million tokens, and Sakana calls the code experimental.",
  "source_url": "https://sakana.ai/sakana-code-release/", "source_name": "Sakana AI",
  "more_sources": [{"label": "Sakana Code on GitHub", "url": "https://github.com/SakanaAI/SakanaCode"},
                   {"label": "Unite.AI", "url": "https://www.unite.ai/sakana-ai-releases-open-source-coding-agent-and-fugu-max-v2/"}],
  "x": xb("https://x.com/SakanaAILabs/status/2132652765755359386", "@SakanaAILabs", "official", "2026-12-15")},
 {"id": "kling-4-5-preview-45-second-video", "date": "2026-12-14", "category": "model release", "company": "Kling AI", "impact": "notable",
  "headline": "Kling AI launches Kling 4.5 Preview: AI video clips up to 45 seconds in one go, with sound, and cheap 480p drafts before you pay for the final",
  "explainer": "If you make AI videos for social posts, ads or stories, paid Kling subscribers can now generate a single clip up to 45 seconds long (3 to 45 seconds) from text or an image, with dialogue, music and sound effects in dozens of languages. A new Draft Mode lets you test an idea in cheap 480p first and only render the 1080p final once you like it, with list prices of $0.014 per second at 480p and $0.072 per second at 1080p. It is a preview of Kling 4.5, available on the web and through MCP/CLI, with API access only for select enterprise customers and developers.",
  "source_url": "https://kling.ai/blog/kling45preview-is-now-live-subscribers-get-early-access", "source_name": "Kling AI",
  "more_sources": [{"label": "Kling AI press release (Malay Mail)", "url": "https://www.malaymail.com/news/money/mediaoutreach/2026/12/14/kling-ai-launches-kling-45-preview-bringing-45-second-video-generation-and-cost-effective-draft-mode-to-creators/508146"}],
  "x": xb("https://x.com/Kling_ai/status/2132489260481613928", "@Kling_ai", "official", "2026-12-14")},
 {"id": "suno-v6-1-and-wild", "date": "2026-12-14", "category": "model release", "company": "Suno", "impact": "minor",
  "headline": "Suno releases v6.1 and v6.1-wild music models with clearer vocals, steadier quality in long songs and cleaner stems",
  "explainer": "If you make songs with Suno on a Pro, Premier or Platinum plan, you can pick v6.1 for clearer vocals and instruments, quality that holds up through longer songs, and cleaner separated stems to take into a music editor, or v6.1-wild for more varied melodies and experimental genres. It follows long prompts, MIDI files and [bracketed] production cues more closely than v6, and v6 stays in the model picker. Suno published no test results, and the free plan still uses v6-mini.",
  "source_url": "https://suno.com/blog/v6-1-and-v6-1-wild-crisper-vocals-more-control-and-bigger-exploration", "source_name": "Suno",
  "more_sources": [{"label": "Suno help center", "url": "https://help.suno.com/en/articles/15140993"},
                   {"label": "The Next Web", "url": "https://thenextweb.com/news/suno-v6-1-ai-music-model-update"}],
  "x": xb("https://x.com/suno/status/2132506472278090044", "@suno", "official", "2026-12-14")},
 {"id": "openai-preserving-human-understanding", "date": "2026-12-14", "category": "industry", "company": "OpenAI", "impact": "minor",
  "headline": "OpenAI publishes its approach to keeping humans able to understand and direct advanced AI, including keeping AI self-improvement under human direction",
  "explainer": "Nothing changes in ChatGPT today, but OpenAI's new post says it will accept slower progress with less efficient systems if that keeps people able to understand and oversee what AI does. It lays out three steps: fund research that makes models explain their work, keep humans accountable for decisions they delegate to AI, and keep recursive self-improvement (AI helping build better AI) under human direction. It is a statement of principles from OpenAI's head of alignment, not a product or a rule.",
  "source_url": "https://openai.com/index/preserving-human-understanding", "source_name": "OpenAI",
  "x": xb("https://x.com/OpenAI/status/2132612939320553826", "@OpenAI", "official", "2026-12-14")},
 {"id": "anthropic-economic-index-undercurrents", "date": "2026-12-15", "category": "industry", "company": "Anthropic", "impact": "minor",
  "headline": "Anthropic's new Economic Index finds faster productivity growth in AI-heavy industries but no visible effect on unemployment or pay yet",
  "explainer": "If you wonder whether AI is changing jobs, Anthropic's new report says it has not visibly changed unemployment or wages so far, though labor productivity is growing faster in AI-exposed US industries like IT and finance (about 6 percentage points faster in the most exposed quarter of industries, and AI is likely not the only cause). Among Claude users it interviewed in both April and October, 84% of those in more AI-exposed jobs say AI raises their productivity a lot or enormously (up from 73%), and workers say AI could do 44% of their tasks on its own (up from 36%). US computing-major enrollment is down almost 20% since 2024.",
  "source_url": "https://www.anthropic.com/research/economic-index-december-2026-report", "source_name": "Anthropic"},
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
