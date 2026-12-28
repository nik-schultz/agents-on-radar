"""Dec 28 AM news run (covers Fri Dec 25 evening through Mon Dec 28 morning CT):
add 8 items (no MAJOR), refresh X numbers on items dated >= 2026-12-07.
Raw responses: research/x_news_measure_b1..b3_2026_12_28_am.json.txt, local only."""
import json, glob, re
MEASURED = "2026-12-28T12:33:18Z"
def load(f):
    t = open(f).read(); return json.JSONDecoder(strict=False).raw_decode(t[t.index('{'):])[0]
pm = {}
for f in sorted(glob.glob('research/x_news_measure_b*_2026_12_28_am.json.txt')):
    for p in load(f).get('data', []):
        pm[p['id']] = p
def metrics(pid):
    m = pm[pid]['public_metrics']
    reposts = m.get('repost_count', m.get('retweet_count'))
    vals = (m['like_count'], reposts, m['impression_count'])
    assert all(isinstance(v, int) for v in vals), (pid, m)
    return vals

new = json.loads("[{\"id\":\"anthropic-claude-desktop-device-check\",\"date\":\"2026-12-28\",\"category\":\"industry\",\"company\":\"Anthropic\",\"impact\":\"notable\",\"headline\":\"Anthropic turns off a hidden Claude Desktop test that could inspect users' computers\",\"explainer\":\"If you use the Claude desktop app, Anthropic has turned off a test that ran a hidden device check on some accounts to catch account farms and people reselling access to Claude. Anthropic's Addy Osmani said the test did not read chats; outside developers found the check could examine details such as Windows device IDs, antivirus status and user names, but Anthropic has not said exactly what data it collected.\",\"source_url\":\"https://thenextweb.com/news/claude-desktop-hidden-device-check-umber-finch-anthropic\",\"source_name\":\"The Next Web\",\"more_sources\":[{\"label\":\"Addy Osmani on X\",\"url\":\"https://x.com/addyosmani/status/2137276318526148657\"}]},{\"id\":\"mistral-vibe-sandbox-security-incident\",\"date\":\"2026-12-28\",\"category\":\"industry\",\"company\":\"Mistral\",\"impact\":\"notable\",\"headline\":\"Mistral confirms an intruder accessed some Vibe cloud workspaces in early November\",\"explainer\":\"If Mistral told you that your Vibe workspace was affected, replace any passwords or access keys that were stored there and watch your accounts for unusual activity. Mistral says the intrusion, which it contained within hours, reached only a limited number of temporary cloud workspaces created on November 3 and 4, 2026; exposed data may include code from connected GitHub repositories, uploaded files and session content.\",\"source_url\":\"https://thenextweb.com/news/mistral-vibe-sandbox-security-incident\",\"source_name\":\"The Next Web\",\"more_sources\":[{\"label\":\"Reuters\",\"url\":\"https://www.reuters.com/legal/government/frances-mistral-says-security-incident-hit-sandboxes-2026-12-27/\"}]},{\"id\":\"perplexity-free-deepseek-ergo-coding\",\"date\":\"2026-12-27\",\"category\":\"pricing\",\"company\":\"Perplexity\",\"impact\":\"notable\",\"headline\":\"Perplexity makes two coding models free for paid subscribers through January 31\",\"explainer\":\"If you pay for Perplexity Pro, Max or Enterprise, you can use DeepSeek V4.1 Flash and Amazon Ergo 1.0 for coding without paying for their tokens through January 31. Pick either model in the Mac or Windows app's model picker, or type /model in the Perplexity command-line tool; Perplexity's CEO says the offer applies when you choose one of these models to direct the work.\",\"source_url\":\"https://x.com/perplexity_ai/status/2137306673471742213\",\"source_name\":\"Perplexity on X\",\"more_sources\":[{\"label\":\"Aravind Srinivas on X\",\"url\":\"https://x.com/AravSrinivas/status/2137298142605578241\"}]},{\"id\":\"google-gemini-cryptanalysis-safeguards\",\"date\":\"2026-12-27\",\"category\":\"feature\",\"company\":\"Google\",\"impact\":\"minor\",\"headline\":\"Google adds Gemini safeguards against helping people break widely used encryption\",\"explainer\":\"Most Gemini users should notice no change, but Google is starting to block requests to its Gemini Carbon and Neon models that would help break widely used encryption. Google says you can still use Gemini for defensive security, learning about encryption and checking math proofs, though some legitimate requests may occasionally be refused.\",\"source_url\":\"https://deepmind.google/blog/dedicated-cryptanalysis-safeguards-for-gemini/\",\"source_name\":\"Google DeepMind\",\"more_sources\":[{\"label\":\"TechCrunch\",\"url\":\"https://techcrunch.com/2026/12/27/google-says-its-adding-guardrails-to-prevent-gemini-from-weakening-cryptography/\"}]},{\"id\":\"google-antigravity-apps-all-users\",\"date\":\"2026-12-26\",\"category\":\"feature\",\"company\":\"Google\",\"impact\":\"notable\",\"headline\":\"All Google Antigravity users can now publish web apps straight from cloud agents\",\"explainer\":\"If you use Google Antigravity, you can now ask its cloud-hosted agents to build a web app and publish it at a live link you can share with others. Antigravity handles Google Cloud hosting, a Firestore database and user sign-in, and the feature is now available to all Antigravity users.\",\"source_url\":\"https://x.com/_mohansolo/status/2136898716070227969\",\"source_name\":\"Google Antigravity team on X\",\"more_sources\":[{\"label\":\"Antigravity on X\",\"url\":\"https://x.com/antigravity/status/2136872647807922298\"},{\"label\":\"Antigravity blog\",\"url\":\"https://antigravity.google/blog/holiday-virtual-fireplace-with-antigravity-apps/\"}]},{\"id\":\"alibaba-happyshrimp-2-0\",\"date\":\"2026-12-26\",\"category\":\"model release\",\"company\":\"Alibaba\",\"impact\":\"notable\",\"headline\":\"Alibaba releases HappyShrimp 2.0, a music model that copies singing voices from recordings\",\"explainer\":\"If you want to make songs with AI, Alibaba's new HappyShrimp 2.0 can generate songs up to ten minutes long and imitate a singer's voice and accent from reference recordings. You can edit individual lyrics or parts of a melody with a text prompt; outside China it is free to try at happyshrimp.ai, and Alibaba requires permission before using other people's voices, songs or lyrics.\",\"source_url\":\"https://the-decoder.com/alibaba-says-its-new-ai-music-model-happyshrimp-2-0-can-copy-a-singers-voice-accent-and-all/\",\"source_name\":\"The Decoder\"},{\"id\":\"vercel-ai-gateway-auto-routing\",\"date\":\"2026-12-26\",\"category\":\"feature\",\"company\":\"Vercel\",\"impact\":\"minor\",\"headline\":\"Vercel AI Gateway adds automatic model routing to balance quality and cost\",\"explainer\":\"If you build apps or bots with Vercel AI Gateway, you can let it automatically choose an AI model for each request instead of picking one yourself. The public beta rates how difficult each request is, prefers a cheaper model when it is good enough, and keeps a conversation on the same model while doing so saves money on repeated context.\",\"source_url\":\"https://vercel.com/changelog/auto-routing-now-available-on-ai-gateway\",\"source_name\":\"Vercel changelog\"},{\"id\":\"openclaw-2026-12-21-self-repairing-automations\",\"date\":\"2026-12-25\",\"category\":\"feature\",\"company\":\"OpenClaw\",\"impact\":\"notable\",\"headline\":\"OpenClaw update lets some automations repair themselves and adds control of other computers\",\"explainer\":\"If you use OpenClaw to run recurring tasks, some monitoring automations can now investigate and fix their own failed checks, with a later run verifying the repair. Version 2026.12.21 also lets you organize chats by dragging and dropping, and lets admins connect another computer over SSH without installing OpenClaw on it.\",\"source_url\":\"https://github.com/openclaw/openclaw/releases/tag/v2026.12.21\",\"source_name\":\"OpenClaw on GitHub\",\"more_sources\":[{\"label\":\"OpenClaw release notes\",\"url\":\"https://docs.openclaw.ai/releases/2026.12.21\"}]}]")
XMAP = json.loads("{\"anthropic-claude-desktop-device-check\":{\"id\":\"2137276318526148657\",\"author\":\"addyosmani\",\"kind\":\"official\"},\"mistral-vibe-sandbox-security-incident\":{\"id\":\"2137407151027175803\",\"author\":\"TheHackersNews\",\"kind\":\"coverage\"},\"perplexity-free-deepseek-ergo-coding\":{\"id\":\"2137306673471742213\",\"author\":\"perplexity_ai\",\"kind\":\"official\"},\"google-gemini-cryptanalysis-safeguards\":{\"id\":\"2137206228300300321\",\"author\":\"testingcatalog\",\"kind\":\"coverage\"},\"google-antigravity-apps-all-users\":{\"id\":\"2136872647807922298\",\"author\":\"antigravity\",\"kind\":\"official\"},\"openclaw-2026-12-21-self-repairing-automations\":{\"id\":\"2136607106728161693\",\"author\":\"openclaw\",\"kind\":\"official\"}}")
for n in new:
    if n['id'] in XMAP:
        v = XMAP[n['id']]; pid = v['id']
        likes, reposts, views = metrics(pid)
        n['x'] = {"url": "https://x.com/" + v['author'] + "/status/" + pid, "author": "@" + v['author'],
                  "kind": v['kind'], "likes": likes, "reposts": reposts, "views": views,
                  "posted_at": pm[pid]['created_at'][:10], "measured_at": MEASURED}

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
    x['likes'], x['reposts'], x['views'] = metrics(pid)
    x['measured_at'] = MEASURED
    refreshed += 1
d['items'] = new + d['items']
d['items'].sort(key=lambda n: n['date'], reverse=True)
with open('data/news.json', 'w') as f:
    json.dump(d, f, indent=2, ensure_ascii=False)
    f.write('\n')
print('added', len(new), 'refreshed', refreshed, 'missing', missing, 'total', len(d['items']))
