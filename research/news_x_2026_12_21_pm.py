"""Dec 21 PM news run (covers Mon Dec 21 ~6:30 AM CT through ~2:30 PM CT, plus anything dated Dec 19-21 the AM run missed):
add 6 items dated 2026-12-21 (1 MAJOR: Claude Opus 5.6 and Sonnet 5.6), refresh X numbers on items dated >= 2026-12-07.
Raw responses: research/x_news_measure_b1..b2_2026_12_21_pm.json.txt + x_news_search_official_2026_12_21_pm.json.txt, local only."""
import json, glob, re
MEASURED = '2026-12-21T20:37:22Z'
def load(f):
    t = open(f).read(); return json.JSONDecoder(strict=False).raw_decode(t[t.index('{'):])[0]
pm = {}
for f in sorted(glob.glob('research/x_news_measure_b*_2026_12_21_pm.json.txt')):
    for p in load(f).get('data', []):
        pm[p['id']] = p['public_metrics']
def xb(url, author, kind, posted):
    pid = url.rsplit('/', 1)[1]; m = pm[pid]
    return {"url": url, "author": author, "kind": kind, "likes": m['like_count'], "reposts": m['repost_count'],
            "views": m['impression_count'], "posted_at": posted, "measured_at": MEASURED}

new = [
 {"id": "mistral-voxtral-3-1", "date": "2026-12-21", "category": "model release", "company": "Mistral", "impact": "notable",
  "headline": "Mistral releases Voxtral 3.1, four preview speech models for transcription and text-to-speech in up to 54 languages",
  "explainer": "If you use an app or service that turns recordings into text or reads text aloud, its maker can now switch to Mistral's Voxtral 3.1 models, which are in public preview on the Mistral API and AI Studio. The update adds three transcription models (including live transcription in under half a second) covering up to 54 languages, plus a text-to-speech model in 39 languages with voice cloning and 43 preset voices; transcription costs $0.0035 to $0.008 a minute and text-to-speech $13 per million characters.",
  "source_url": "https://docs.mistral.ai/resources/release-notes/2026-12-21-voxtral-3-1-audio-family", "source_name": "Mistral docs release notes",
  "x": xb("https://x.com/MistralAI/status/2135110060615356871", "@MistralAI", "official", "2026-12-21")},
 {"id": "meta-muse-network", "date": "2026-12-21", "category": "agent launch", "company": "Meta", "impact": "notable",
  "headline": "Meta launches Muse Network, so your Muse agent can work with the Muse agents of people you trust to plan dinners, trips and shared projects",
  "explainer": "If you use Meta's Muse, you can now connect it with the Muse of someone you trust (open the Network tab, send an invite and they accept), and the two agents can sort out plans together, like finding an evening you are both free for dinner, without either Muse seeing the other person's calendar. You set sharing rules for each connection, by default your Muse checks with you before sharing private details beyond shared plans, you can read the full conversation between the two Muses, and either of you can end a connection; you can also share Muse spaces, such as shopping lists or trip planners. Meta says it is starting to roll out today and will also be available in WhatsApp.",
  "source_url": "https://about.fb.com/news/2026/12/muse-network-connect-your-muses-and-get-more-done-together/", "source_name": "Meta Newsroom",
  "more_sources": [{"label": "Muse blog", "url": "https://muse.ai/blog/how-we-built-muse-network"}],
  "x": xb("https://x.com/Muse/status/2135109266755444743", "@Muse", "official", "2026-12-21")},
 {"id": "claude-3d-builds", "date": "2026-12-21", "category": "feature", "company": "Anthropic", "impact": "notable",
  "headline": "Claude 3D Builds lets you describe an object and get a 3D model you can refine, test and export for 3D printing",
  "explainer": "If you pay for Claude (Pro, Max or Ultra), you can now ask it to use 3D Builds to design a 3D object from a description, photo, sketch or CAD file, then ask for changes or adjust the model yourself. Claude can run a simulation or stress test to estimate where a part might bend or break, give you parts and step-by-step building instructions, and export STL or 3MF files for 3D printing or STEP for CAD software; it's in beta on the web, desktop app, iOS and Android.",
  "source_url": "https://claude.com/changelog/design-3d-parts-in-claude", "source_name": "Claude changelog",
  "x": xb("https://x.com/ClaudeDevs/status/2135106428486791660", "@ClaudeDevs", "official", "2026-12-21")},
 {"id": "claude-opus-5-6-sonnet-5-6", "date": "2026-12-21", "category": "model release", "company": "Anthropic", "impact": "major",
  "headline": "Anthropic releases Claude Opus 5.6 and Sonnet 5.6, smarter models for coding, analysis and design, at the same prices as 5.5",
  "explainer": "If you use Claude, paid plans now get the new Opus 5.6 and Sonnet 5.6 on all Claude apps, and free users get Sonnet 5.6 as their default model. Anthropic says Opus 5.6 is a substantial improvement on Opus 5.5 that checks its work more carefully and is much better at reading charts and documents, building simulations and making 3D models, while Sonnet 5.6 gives clearer answers and is more dependable on high-volume work; both also roll out in Claude Duet. API prices stay the same ($4/$20 per million tokens for Opus 5.6, $2/$10 for Sonnet 5.6), and eligible paid plans get up to double usage from December 21 to January 3.",
  "source_url": "https://www.anthropic.com/news/claude-opus-5-6", "source_name": "Anthropic",
  "more_sources": [{"label": "TechCrunch", "url": "https://techcrunch.com/2026/12/21/anthropic-releases-new-sonnet-and-opus-models-with-enhanced-3d-skills/"},
                   {"label": "The Verge", "url": "https://www.theverge.com/ai-artificial-intelligence/1060317/claude-opus-sonnet-5-6-ai-restrictions"}],
  "x": xb("https://x.com/claudeai/status/2135097185549070631", "@claudeai", "official", "2026-12-21")},
 {"id": "google-antigravity-mobile-app", "date": "2026-12-21", "category": "feature", "company": "Google", "impact": "notable",
  "headline": "Google's Antigravity coding agent gets native Android and iPhone apps, so you can start, watch and approve agent work from your phone",
  "explainer": "If you use Google Antigravity to build software with AI agents, you can now do it from a phone: start remote agents without a laptop, or pair the app with Antigravity on your computer, then watch progress, review plans and code changes, and approve actions. Push notifications tell you when an agent is blocked or finished, and you sign in with a personal Google account or an eligible Workspace account; it's not available in the EEA, UK or Switzerland, and Gemini Enterprise accounts can't use it.",
  "source_url": "https://antigravity.google/blog/antigravity-mobile/", "source_name": "Google Antigravity blog",
  "x": xb("https://x.com/antigravity/status/2135071849931559109", "@antigravity", "official", "2026-12-21")},
 {"id": "instinct-amazon-shopping", "date": "2026-12-21", "category": "feature", "company": "Instinct", "impact": "notable",
  "headline": "Instinct becomes the first personal AI assistant with an official Amazon shopping integration, but checkout moves to Alexa",
  "explainer": "If you use Instinct in the US, you can now ask it for product ideas and get Amazon listings among its recommendations, based on what it knows about your needs, budget and preferences, with no account linking. Instinct can't buy for you: when it's time to check out, it sends you a link to continue with Alexa for Shopping on Amazon's site or app. It's available to all US Instinct users on iMessage, RCS and the iOS and Android apps.",
  "source_url": "https://techcrunch.com/2026/12/21/ai-agent-instinct-now-lets-you-browse-amazon-but-youll-need-to-use-alexa-to-check-out/", "source_name": "TechCrunch",
  "more_sources": [{"label": "The Verge", "url": "https://www.theverge.com/tech/1060096/amazon-shopping-instinct-ai-agent-integration"}],
  "x": xb("https://x.com/instinct/status/2134997320391360934", "@instinct", "official", "2026-12-21")},
]
d = json.load(open('data/news.json'))
ids = {n['id'] for n in d['items']}
for n in new:
    assert n['id'] not in ids, n['id']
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
