"""Dec 1 PM news run (covers Tue Dec 1 ~6:40 AM CT through ~2:38 PM CT): add 8 items, refresh X numbers for items dated since Nov 14.
Raw responses: research/x_news_measure_{b2,b4,b6,b7,r1..r6}_2026_12_01_pm.json.txt (119 existing + 7 new posts), local only.
(b1, b3, b5 came back redacted/truncated and were re-read as r1..r6 in 10-id calls.)"""
import json, glob
MEASURED = '2026-12-01T20:40:00Z'
pm = {}
for RAW in sorted(glob.glob('research/x_news_measure_*_2026_12_01_pm.json.txt')):
    txt = open(RAW).read(); txt = txt[txt.index('{"data"'):]
    raw, _ = json.JSONDecoder(strict=False).raw_decode(txt)
    pm.update({p['id']: p['public_metrics'] for p in raw['data']})
print('measured', len(pm))
def xb(url, author, kind, posted):
    pid = url.rsplit('/', 1)[1]; m = pm[pid]
    return {"url": url, "author": author, "kind": kind, "likes": m['like_count'], "reposts": m.get('repost_count', m.get('retweet_count')),
            "views": m['impression_count'], "posted_at": posted, "measured_at": MEASURED}
new = [
 {"id": "amazon-ergo-open-weights-model", "date": "2026-12-01", "category": "model release", "company": "Amazon", "impact": "notable",
  "headline": "Amazon releases Ergo, a free-to-download coding and agent model that costs $1/$3 per million tokens on Bedrock",
  "explainer": "If you build bots on Amazon Web Services or use coding tools like Claude Code, Codex, OpenCode or Kiro, there's now a fast, cheap Amazon model to try for coding and multi-step agent jobs: $1 per million input tokens and $3 per million output on Amazon Bedrock, with prompts and answers not stored or used for training. The weights are open under a free Amazon licence, so companies can also run it on their own computers; Amazon says it leads US open models on its coding tests but is still behind the best closed models, and a much faster 'Turbo mode' is in limited preview with no price yet.",
  "source_url": "https://www.aboutamazon.com/amazon-ergo", "source_name": "Amazon",
  "more_sources": [{"label": "AWS News Blog", "url": "https://aws.amazon.com/blogs/aws/aws-builds-for-more-ambitious-agents/"},
                   {"label": "AWS What's New: Ergo on Amazon Bedrock", "url": "https://aws.amazon.com/about-aws/whats-new/2026/11/amazon-ergo-open-weight-foundation-model-amazon-bedrock/"},
                   {"label": "ITPro re:Invent live blog", "url": "https://www.itpro.com/it-infrastructure/live/aws-re-invent-2026-all-the-news-updates-and-announcements-from-the-day-one-keynote"}],
  "x": xb("https://x.com/ajassy/status/2127848356768837910", "@ajassy", "official", "2026-12-01")},
 {"id": "meta-muse-charm-on-sale", "date": "2026-12-01", "category": "agent launch", "company": "Meta", "impact": "notable",
  "headline": "Meta's Muse Charm goes on sale for $299: a pocket gadget for your Muse agent, ordered by asking Muse",
  "explainer": "If you use Meta's Muse agent, you can now order the $299 Muse Charm (US, 18+) by asking Muse in the app; you approve the order in the chat, shipping and returns are free, and it reaches Meta's stores later this week. It's a small screen-and-voice device with a fingerprint unlock, up to 24 hours of battery and 12 months of Verizon 5G included, so you can hand Muse errands, notes and price watches without your phone; Meta says you still approve any spending or posting.",
  "source_url": "https://techcrunch.com/2026/12/01/metas-muse-charm-is-officially-on-sale/", "source_name": "TechCrunch",
  "more_sources": [{"label": "Meta: Muse Charm", "url": "https://www.meta.com/muse-charm/"},
                   {"label": "The Verge", "url": "https://www.theverge.com/tech/1037317/meta-muse-charm-ai-agent-gadget-price-release-date"},
                   {"label": "CNBC", "url": "https://www.cnbc.com/2026/12/01/meta-muse-charm-ai-agent-hardware.html"}],
  "x": xb("https://x.com/boztank/status/2127821795160199665", "@boztank", "official", "2026-12-01")},
 {"id": "google-ask-family-link-gemini-android-auto", "date": "2026-12-01", "category": "feature", "company": "Google", "impact": "notable",
  "headline": "Google's December Android Drop: ask Family Link to change your kids' phone rules, and have Gemini read your email in the car",
  "explainer": "If you manage a child's phone with Google Family Link, you can now just ask: 'Lock Alex's phone for dinner', 'Adjust downtime to 8 p.m.' or 'Grant 30 minutes of bonus screen time', and the new Gemini-powered Ask Family Link applies it right away (US, English, rolling out now; Google says the kids' data isn't used to train its AI). The same update lets Gemini on Android Auto check your inbox, summarize and star emails and reschedule calendar events by voice while you drive.",
  "source_url": "https://blog.google/products-and-platforms/platforms/android/android-drop-december-2026/", "source_name": "Google (The Keyword)",
  "more_sources": [{"label": "Google: Ask Family Link", "url": "https://blog.google/innovation-and-ai/technology/families/ask-family-link-parental-controls/"},
                   {"label": "Android Authority", "url": "https://www.androidauthority.com/gemini-android-auto-gmail-calendar-controls-3741734/"}],
  "x": xb("https://x.com/Android/status/2127847793729434041", "@Android", "official", "2026-12-01")},
 {"id": "claude-apple-watch", "date": "2026-12-01", "category": "feature", "company": "Anthropic", "impact": "notable",
  "headline": "Claude comes to Apple Watch for voice chats, on every plan including Free",
  "explainer": "If you use Claude on an iPhone, you can now talk to it from your Apple Watch on any plan (Free, Pro, Max, Ultra, Team and Enterprise). It's off by default on Enterprise plans and missing for some organizations, and Claude's monthly recap now also estimates how much time you've spent with it since November 22.",
  "source_url": "https://support.claude.com/en/articles/12138966-release-notes", "source_name": "Claude Help Center: release notes"},
 {"id": "google-cellgemma-open-model", "date": "2026-12-01", "category": "model release", "company": "Google", "impact": "notable",
  "headline": "Google DeepMind releases CellGemma, a free open model that predicts how human cells react to medicines",
  "explainer": "Nothing changes in your Gemini app: CellGemma is a research tool that lets scientists test thousands of drugs and gene changes on a computer before going to the lab, and it's small enough to run on one workstation graphics card. It's free (Apache 2.0, on Hugging Face and in Google AI Studio); Google says it helped find drugs that made resistant tumor cells respond to a cancer immunotherapy, but that was in lab dishes, not patients.",
  "source_url": "https://blog.google/innovation-and-ai/models-and-research/google-deepmind/cellgemma/", "source_name": "Google DeepMind",
  "more_sources": [{"label": "SiliconANGLE", "url": "https://siliconangle.com/2026/12/01/google-deepmind-launches-lightweight-cellgemma-model-to-accelerate-cancer-treatment-research/"}],
  "x": xb("https://x.com/GoogleDeepMind/status/2127810443485851867", "@GoogleDeepMind", "official", "2026-12-01")},
 {"id": "claude-managed-agents-amazon-bedrock", "date": "2026-12-01", "category": "feature", "company": "Anthropic", "impact": "minor",
  "headline": "Claude Managed Agents arrive on Amazon Bedrock in preview, run inside a company's own AWS account",
  "explainer": "If your company builds Claude agents on Amazon Web Services, it can now run Anthropic's ready-made long-running agent service there, with tools and code running in its own AWS account, access set by its existing AWS permissions and billing through AWS. There's no extra charge beyond the Claude model and AWS resources used; it's in preview in 14 AWS regions and doesn't change the Claude apps.",
  "source_url": "https://aws.amazon.com/about-aws/whats-new/2026/12/claude-managed-agents-amazon-bedrock-preview/", "source_name": "AWS What's New",
  "more_sources": [{"label": "Claude Platform release notes", "url": "https://platform.claude.com/docs/en/release-notes/overview"}],
  "x": xb("https://x.com/awswhatsnew/status/2127814642982703525", "@awswhatsnew", "official", "2026-12-01")},
 {"id": "aws-greenlight-agent-rules-preview", "date": "2026-12-01", "category": "feature", "company": "Amazon", "impact": "minor",
  "headline": "AWS Greenlight (preview) turns a company's policies into hard rules its AI agents can't break",
  "explainer": "Mostly for businesses: a company running agents on AWS can write its rules once (say, a support agent may refund up to a set amount after certain checks) and Greenlight checks every agent action against them outside the agent, so a wrong decision by the AI still can't break the rule. AWS also previewed Bedrock Gateway for per-person AI budgets and smart routing that sends easy requests to cheaper Anthropic or OpenAI models.",
  "source_url": "https://aws.amazon.com/blogs/aws/aws-builds-for-more-ambitious-agents/", "source_name": "AWS News Blog",
  "more_sources": [{"label": "Amazon re:Invent 2026 news briefing", "url": "https://www.aboutamazon.com/news/aws/aws-re-invent-2026-ai-news-updates"}],
  "x": xb("https://x.com/awswhatsnew/status/2127799545124032606", "@awswhatsnew", "official", "2026-12-01")},
 {"id": "grok-bot-1-4-event-triggers", "date": "2026-11-30", "category": "feature", "company": "xAI", "impact": "notable",
  "headline": "Grok Bot 1.4 routines can start the moment an email, Slack message or paid invoice arrives, and can opt you out of data brokers",
  "explainer": "If you use Grok Bot routines, they no longer have to check your apps on a timer: a routine can now start as soon as something happens in Slack, Gmail, your Bot's own inbox, GitHub, Teams, Linear, Sentry, PagerDuty, Origin or a webhook, with filters so it ignores the noise, and event routines don't spend credits on empty checks. Version 1.4.0 (rolling out from 10% of users; ask your Bot to 'update my routines') also lets a routine you allow finish a purchase within a limit you set, and can ask data-broker sites to remove your details, reporting each as Done, Waiting or Blocked.",
  "source_url": "https://grok.com/product/bot/changelog", "source_name": "Grok Bot changelog",
  "more_sources": [{"label": "Tesla North", "url": "https://teslanorth.com/2026/12/01/grok-bot-event-triggers-routines/"}],
  "x": xb("https://x.com/bot/status/2127825509849743636", "@bot", "official", "2026-12-01")},
]
Dd = json.load(open('data/news.json')); items = Dd['items']
have = {i['id'] for i in items}
add = [n for n in new if n['id'] not in have]
print('skipped dup', [n['id'] for n in new if n not in add])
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
