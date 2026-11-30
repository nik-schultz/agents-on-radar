## 2026-11-09 (AM news run, ~8:45 AM AST)
- Added 7 items: **chatgpt-dots-sign-in-codes** (2026-11-07, notable; dots fill email sign-in codes; @JamesZmSun), **meta-muse-spaces** (2026-11-06, notable; Meta Newsroom + TechCrunch/Verge; @Muse), **anthropic-agent-memory-dreaming** (2026-11-06, notable industry; "components of agent memory" engineering post; @AnthropicAI), **claude-code-cloud-auto-setup** (2026-11-06, notable; @ClaudeDevs), **chatgpt-sites-remix** (2026-11-06, minor; Business/Enterprise; @ChatGPT), **opencode-browse** (2026-11-06, notable agent launch; @opencode), **baidu-ernie-5-5-flash-base** (2026-11-05, minor; HF weights; coverage @ivanfioravanti). Added `OpenCode` and `Baidu` to `NEWS_CO`. No new MAJOR item.
- meta-muse-specialized-models X block switched to Zuckerberg's @finkd post (most-engaged; @AIatMeta kept under more_sources).
- Refreshed X on 85 existing + 7 new posts (92; measured_at 2026-11-09T12:34:06Z; raw research/x_news_measure_2026_11_09_am.json.txt, local only). Top story still **gpt-6-cyber**; hottest overall **claude-personal-finance**.
- Pricing: no official price change found; ai-pricing.json (checked_on 2026-11-03) due weekly refresh.
- BACKLOG: Muse Spaces self-updating tracker idea; OpenCode Browse / dot sign-in codes "agent in your logged-in browser" idea.
- Sync: first push was rejected because origin/main had the Nov 8 builder commits (3e36928 PR #1, 9b7ada1 publish) that local main lacked. Applied diff 19c370e..9b7ada1 onto local main (non-site files merged cleanly; site/ rebuilt), reset local publish to origin/main, then redeployed so the live builder is kept. test_bot_builder.py 38 OK.
- Deployed: local main `03bf3c7`, publish `7d62f08` (parent 9b7ada1), Actions run 42618345698 succeeded; live /news/ shows the new items, /bot-instructions/ 200.
- Skipped: OpenAI Devs "Tomorrow." teaser (ModRetro Chromatic merch drop, not AI); Elon Grok Bot "fixes underway" posts (no shipped change); GitHub Copilot Projects (Oct 28, old); Gemini file editing, Mistral Large 4 weights, Grok API watermark, Gemini Android Auto (already in file); Anthropic $3.4B generator deal / DeepSeek agent DAU / Apple Siri plans (reports, not launches); Baidu ERNIE Evolve, NVIDIA Lyra 2.0 (research).

## 2026-11-06 (PM news run, ~3:30 PM ET / ~2:30 PM CT)
- Added 5 items: **meta-muse-specialized-models** (notable, Active Memory/Focus via Muse Wonder training; @AIatMeta), **amazon-alexa-text-shopping** (notable, Alexa for Shopping over SMS invite rollout; @amazonnews), **google-antigravity-remote-agents** (notable, cloud remote agents + voice mode rollout; @antigravity — clearer Nov 6 public push after AM skipped the Nov 3 changelog start), **visa-agentic-commerce-benchmark** (notable industry, 57.2% pass / ~43% fail shopping runs; coverage @cuysheffield), **openai-hacktron-partnership** (minor, Daybreak Red security partnership; no X block). Added `Visa` to `NEWS_CO` in build.py. No new major (flagship) item.
- Refreshed X on 23 recent/major posts + 4 new announcing posts (27 measured; measured_at 2026-11-06T20:34:06Z; raw: research/x_news_measure_2026_11_06_pm_batch1.json.txt, local only). Top story still **gpt-6-cyber** (~20.1k likes / ~3.57M views) as hottest major ≤14 days; hottest overall engagement remains claude-personal-finance (~41.8k likes / ~9.19M views).
- Pricing: no `ai-pricing.json` change.
- BACKLOG: Alexa text-shopping confirmation watch-out; Visa benchmark reinforces shopping human-confirm guidance; Antigravity remote/voice as possible coding-agent note.
- Skipped: GPT-6.2 Astra/Sol leaks (rumor); Meta Muse "Spaces" (TechCrunch only, no clear Meta product page — may overlap specialized-models demos); METR Anthropic pace report / Oumi FAiE / Quest / Ant Ling 3.2-flash (secondary or already covered angles); OpenAI ChatGPT analytics rumor.
- Deployed: local main `f8fe920` (news `52b652d` + changelog), publish `57a467d` (news `3412d88`), Actions runs 42289603338 / 42289709904 succeeded; live /news/ 200.

# Ops changelog

## 2026-11-06 (midday trending, ~1:10 PM ET / noon CT)
- Added `ask-claude-about-your-own-spending` (Claude Personal Finance US beta via Plaid; read-only; inbox). Sources: Claude article, Help, Verge, Plaid, Engadget, HN 50382192 (11/10). Not framed as deal/bill-cutting.
- Extended `practice-a-job-interview-out-loud` with Meta Muse voice + full-screen avatar (Meta newsroom 2026-11-05, Verge, TNW).
- Updated `make-a-customer-service-call` and `call-and-book-by-phone` for native Grok Bot US phone calls (TeslaNorth, Teslarati); kept bill-negotiation demos out of framing.
- Refreshed popularity on 49 tracked X posts. Mentions/feedback of BotsDoThat: none. Bugs: none.
- Source mix after run: 123 use cases, 497 source links, X 74/497 = 15% (community 29%).
- Deployed: local main `9a59b57`, publish `d99c37c`. Push Actions 42268633847 / 42269798102 hit transient Pages failures (build OK); workflow_dispatch 42270368813 succeeded. Live: /use-cases/ask-claude-about-your-own-spending/ 200.


## 2026-11-06 (daily QA, ~7:00 AM CT)
Checks
- Live site up: `/` `/news/` `/use-cases/` `/ai-pricing/` `/trending/` and sample use-case pages all HTTP 200. validate: 122 use cases, 12 blueprints, 0 errors. build: 168 indexed pages + 404. check_links: 13,493 links scanned, 0 broken internal (960 unique external; not run with `--external` this run).
- Headless Chrome at 320px on home, news, use-cases, ai-pricing, trending, and 2 guides: no horizontal overflow, no JS pageerrors, images load after lazy scroll (0 broken). Homepage instant search loads `/assets/search-index.json` (200) and finds the resignation guide; `/use-cases/?q=resignation` shows "1 of 122 use cases"; copy-prompt button flips to "Copied ✓". Viewport meta present. All 68 `<img>` tags have `alt` (decorative ones empty). No bugs found in `static/app.js`.

Bugs fixed
- None.

Improvement for visitors
- `restaurant-reservations-by-agent` and `book-an-appointment-with-an-ai-agent`: added a watch-out that agents can report a booking as done when it never went through (Eon 19-model false-"done" finding), plus a See also link to `make-your-agent-prove-it-finished-the-job`. BACKLOG "did it really happen?" item marked done. last_checked set to 2026-11-06.

Deploy
- local main `d338009` (QA `fb7e0ad` + changelog), publish `6ec644a` (QA `354bcd1`), Actions runs 42223871811 / 42224496710 succeeded; live restaurant guide shows the new Eon watch-out.

## 2026-11-06 (AM news run, ~7:30 AM ET / CT)
- Added 6 notable items (all dated 2026-11-05, missed by the Nov 5 PM window): **claude-personal-finance** (Anthropic US beta via Plaid; @claudeai), **meta-muse-voice-avatars** (Meta Muse voice + expressive avatars; @alexandr_wang), **perplexity-teammates** (always-on Max work agents; @perplexity_ai), **cursor-build-live-apps** (cloud agent builds/deploys shareable apps; @cursor_ai), **mistral-studio-managed-agents** (Studio managed agents/apps; @MistralAI), **thinking-machines-inkling-2-small** (594B MoE / 17B active on Tinker; @thinkymachines). Added `Thinking Machines` to `NEWS_CO` in build.py. No new major (flagship) item.
- Refreshed X on 46 recent posts (measured 2026-11-06T12:31:45Z; raw: research/x_news_measure_2026_11_06_am_batch{1,2}.json.txt, local only). Top story still **gpt-6-cyber** (~18.1k likes / ~2.89M views) as hottest major ≤14 days; hottest overall engagement is claude-personal-finance (~34.8k likes / ~6.33M views) → Trending #1.
- Pricing: no `ai-pricing.json` change (no listed text-API price changes; Inkling Tinker pricing and Omni video $/sec stay outside the table).
- BACKLOG: Claude Personal Finance spending Q&A idea; Muse voice interview-rehearsal idea; Cursor/Perplexity noted as paid/dev-leaning.
- Skipped: GPT-6 Cyber / Omni 1.2 Flash / Conductor / Pierre (already listed); Anthropic Claude Enterprise security center (enterprise admin); Google Antigravity Remote Agents (changelog start Nov 3, not a clear Nov 6 launch); Baidu ERNIE 5.5 Flash Base, Planet satellite AI, Glasshand, Rerun (niche/single-digest); Genie 4 already listed.
- Deployed: local main `a086159` (news `c55674a` + changelog), publish `e365834` (news `0f78833`), Actions runs 42218612508 / 42218872218 succeeded; live /news/ 200. Top story still gpt-6-cyber; Trending #1 claude-personal-finance.


## 2026-11-05 (PM news run, ~3:30 PM ET / ~2:30 PM CT)
- Added 5 items: **gpt-6-cyber** (major, OpenAI Daybreak Red security model), gemini-omni-1-2-flash (notable, 15s video + 30% cheaper), openai-linux-lpe-pipeline (notable, 948 Linux LPE exploits + patches), meta-acquires-conductor (notable), openai-acquire-pierre (notable, no X block — no strong official post).
- Refreshed X on 93 posts (measured 2026-11-05T20:35Z). Top story is now gpt-6-cyber (~10.2k likes / ~0.90M views) as hottest major ≤14 days; Carbon still higher absolute engagement (~34.1k likes / ~6.95M views) but outside that window ranking.
- Pricing: no `ai-pricing.json` change (Omni is video $/sec, not in text API table; GPT-6 Cyber is restricted Daybreak pricing).
- BACKLOG: logged Omni video guide idea + skipped candidates.
- Deployed: local main `b56e1fc` (news `f1222c2` + changelog), publish `dec13ae`, Actions runs 42104182841 / 42104333902 / 42104526932 succeeded; live /news/ 200, GPT-6 Cyber is Top story.

## 2026-11-04 (daily QA, ~9:10 AM AST)
Checks
- Live site up (homepage 200 in 0.24s). validate 0 errors; build 161 indexed pages + 404; check_links 12,960 links, 0 broken internal.
- Outbound links (743 unique hrefs, GET with a browser user agent): no real breakages. 70 non-2xx are the usual bot blocks/rate limits (403/405/429, FTC, X); only U.S. News and two Business Wire pages timed out, as in earlier runs.
- Headless Chrome on the live site, all 163 pages at 320px: no horizontal scroll, no JS exceptions, no failed requests, no broken images. All-guides search `?q=resignation` shows "1 of 119 use cases"; copy-prompt button shows "Copied ✓".
- No bugs found, so no fixes needed.

Improvement for visitors
- New guide `understand-your-tax-forms-with-ai-safely` (inbox, Easy), from the BACKLOG autocomplete item "can ai fill out tax forms": use AI to explain forms and build a checklist and question list, with personal details stripped, and file with tax software or a pro. Sources: NYT (Mar 5, 2026, chatbots off by over $2,000 on average), NerdWallet, CBS News, IRS Taxpayer Advocate Service, IRS Topic 254. Now 120 use cases. BACKLOG item marked done.

## 2026-11-04 (AM news run, ~8:45 AM AST)
- Added 3 news items: Tencent Hy4 open-weight model with vision (Nov 4, notable, @TencentHunyuan official post), Netflix AI Discover mood-based tab (Nov 3, notable, @YahooFinance coverage), Google Guided Learning in Classroom/Search plus Gemini off by default for K-12 student accounts (Nov 3, notable, @Marie_Haynes coverage). Tencent and Netflix added to `NEWS_CO`. No major releases.
- Refreshed X engagement on 82 existing items (measured 2026-11-04); Gemini 4 Carbon (34,092 likes / 6.93M views) still top story.
- Skipped: Claude Enterprise "smart reports / group budgets" (single unofficial source), monday.com-in-Gemini connector (partner blog only), XPENG GroundingPI (research). Checked OpenAI changelog, Anthropic, Google, xAI, Meta, Mistral, DeepSeek: nothing else new. No pricing table changes (Hy4 not in table).
- BACKLOG: logged a "pick a movie by mood" idea.

## 2026-11-03 (PM news run, ~4:45 PM AST)
- Added 3 news items: OpenAI "engineering for the physical world" (notable), Anthropic FlashProve provable inference (notable), xAI Grok Bot Data Bot (notable, agent launch). No major releases.
- Refreshed X engagement on 79 existing items (measured 2026-11-03); new items carry official-post X blocks (@OpenAI, @AnthropicAI, @bot).
- No pricing changes; ai-pricing.json untouched. BACKLOG PM section added.

## 2026-11-03 (SEO on-site fixes from the traffic research, ~2:15 PM CT; asked via the SEO agent after Nik's "get more traffic" request)
From the GSC export Oct 22–Nov 1 (446 impressions, 3 clicks) and ops/drafts/traffic-research-2026-11-03.md, items #1, #2, #3, #7, #10. Item #6 is left for the weekly run.
- #1 Titles and descriptions for zero-click pages. New optional use-case field `seo_description` (build.py uses it before the generated description). Blueprints now also accept `seo_title` and `seo_description`.
  - add-events-and-reminders-by-asking-your-bot: "Add calendar events and reminders just by asking your bot" -> "Add calendar events and reminders by asking AI (Grok, Gemini)"
  - practice-speaking-a-new-language: "Practice speaking a new language out loud with AI" -> "Practice speaking a new language with an AI voice partner"
  - weekend-family-activities: seo_title "AI weekend activity ideas that fit your kids and weather" -> "Weekend ideas for kids, matched to the weather by AI"
  - control-your-smart-home-with-a-private-ai: "Control your smart home by talking to a private AI" -> "Private AI voice control for your smart home (Home Assistant)"
  - hire-a-chief-of-staff-bot: "Set up a “chief of staff” bot that plans your other bots" -> "AI chief of staff: one bot that plans which bots you need"
  - let-chatgpt-run-your-icloud-mail-and-calendar: seo_title "ChatGPT with iCloud Mail and your iPhone calendar" -> "ChatGPT for iCloud Mail and iPhone Calendar: how to set it up"
  - /news/: "Latest in AI: new models and AI agent launches, explained" -> "AI news this week: new models and AI agent launches, explained"
  - Each use case above also got a hand-written seo_description (all 155 characters or fewer).
- #2 compare-two-documents: "Compare two versions of a document or contract" -> seo_title "What tool can compare two versions of a contract?" plus seo_description. New optional `compare_table` field, rendered as "Which tool should you use to compare two contract versions?". Rows: Word Compare (Microsoft Support), Google Docs Compare documents (Google Docs Editors Help, added to sources) and ChatGPT/Claude/Gemini/Grok. last_checked set to 2026-11-03.
- #3 New guide /can-ai-make-phone-calls-for-you/ ("Can AI make phone calls for you? What works and what it costs"). Contents:
  - Answer-first lead, then what AI can do on the phone, which agents can call (Grok Bot with a calling add-on, Meta Muse, Instinct, Cue by Manus), and per-minute costs.
  - A "What goes wrong" section, 6 FAQs (FAQPage JSON-LD) and a sources list.
  - Linked from the cost guide, /what-can-bots-do/ and the 4 phone use cases (call-and-book-by-phone, make-a-customer-service-call, let-a-bot-answer-and-screen-your-calls, restaurant-reservations-by-agent). It is also in NEW_GUIDES, so it appears in search and llms.txt.
  - /blueprints/phone-call-bot/: "Phone Call Bot: a bot blueprint" -> "Phone call bot: have AI make calls and book for you", plus seo_description.
- Voice prices: new `voice_platforms` list in data/ai-pricing.json, from official pricing pages checked 2026-11-03. validate.py now checks its source_url and checked_on.
  - Retell AI pay-as-you-go: $0.07–$0.31/min; voice engine $0.055/min; US Twilio calls $0.015/min; number $2/mo. Source: https://www.retellai.com/pricing
  - Bland Start: $0.14/min with the model, STT and voices included; $0 platform fee; transfer $0.05/min. Source: https://www.bland.ai/pricing
  - Vapi pay as you go: $0.05/min hosting, with providers billed at cost on top; Vapi's own calculator shows $82–$129 for 1,000 min. Source: https://vapi.ai/pricing
  - Re-verified the existing `voice` rows on their official pages: xAI grok-voice-3.0 $0.08/min, OpenAI gpt-live-1 $0.05/min, Mistral Voxtral 3 voice agent API $0.04/min.
- #7 /what-can-bots-do/:
  - Title "What is an AI agent? Simple terms, vs. chatbots" -> "What is an AI agent, and what can it do for you?".
  - The lead now gives personal-use examples.
  - New #personal-use section with 10 linked examples. The meta description has a computed count.
- #7 /ai-agent-examples/:
  - Title "{n} AI agent examples for everyday life" -> "{n} AI agent examples for personal use and everyday life". The count is still computed (119 today); the "115" in search results was Google's cached copy.
  - New answer-first lead.
  - New FAQ "What are examples of AI agents for personal use?".
- #10 Cost guide:
  - Answer-first lead for a personal bot (computed API range plus per-minute voice range, noting the lowest is a hosting fee).
  - Description now starts "What a personal AI agent costs per month".
  - #voice renamed "AI voice agent cost per minute and per month", with a platform table (per minute, one 5-min call, 20 min/month, 300 min/month, what the price covers, source and date) and the voice-model list kept under it.
  - Voice FAQ updated; new FAQ "How much does an AI phone call cost per minute?".
- Homepage: only the computed "linked sources" count changed (408 -> 409). No layout change. Untouched: /advertise/, sponsor_checkout, X.
- Drafts only, nothing submitted (gitignored ops files):
  - ops/launch_drafts.md draft A now targets alvinreal/awesome-openclaw (the old URL redirects there).
  - New section E there with free directories only (ToolDirectory.ai, toolhype.dev, Future Tools, Nukkadly, AlternativeTo; SaaSHub pending). TAAFT ($49), Futurepedia (no public form) and Toolify ($99) were dropped.
  - growth-plan.md and content-calendar.md point to it.
- Checks: validate 0 errors; build 161 pages; check_links 0 broken internal.

## 2026-11-03 (Starter Pack signup wording, deployed ~1:35 PM CT, approved by Nik via chat)
Deployed after Kit form 10088120's confirmation email was confirmed to deliver StarterPack.pdf (Download incentive).
- scripts/build.py: new NL_PACK_* constants. `newsletter_box()` copy for every signup box (homepage, /newsletter/, issue pages, end-of-article, mid-article, hub and sidebar cards):
  - Full/end variant: "Get the free Starter Pack: 7 AI agents you can put on a schedule", with a line naming ChatGPT, Claude, OpenClaw and Hermes Agent, the power-user bonus, and asks-before-sending/buying/deleting. Button "Send me the Starter Pack".
  - Mid-article (`nl-mid`) and sidebar card variant: "Free Starter Pack for subscribers", so the 6 long guides never show two identical box headings.
  - Note under the form: "We'll email you a confirm button. Click it to confirm and get your Starter Pack."
- Use-case pages: the nl-pointer line now mentions the free Starter Pack (7 setups plus a power-user bonus).
- /newsletter/:
  - Hero lead mentions the pack.
  - New section #subscriber-extras, "What subscribers get that the site doesn't" (the pack's 7 setups, the bonus, prompts and steps for 4 tools, the safety rule, arrives on confirm).
  - New FAQ "What is the Starter Pack, and how do I get it?" (FAQPage JSON-LD stays valid).
  - Meta description mentions the pack.
- llms.txt newsletter line mentions the pack. static/app.js success message: "Almost there: check your inbox and click Confirm to get your Starter Pack."
- Left out on purpose: the weekly subscriber-only extras and "first word" bullets from signup-copy.md (not built yet, so the site doesn't promise them).
- Untouched: homepage layout, /advertise/ (only the global app.js cache-bust hash changes), sponsor_checkout, X.
- Drafts: ops/drafts/starter-pack/starter-pack.md and .pdf gained "8. Bonus for power users: the self-improving ops desk (Hermes Agent)", with sources. The PDF was copied to /workspace/StarterPack.pdf for the Kit upload.
- Checks: validate 0 errors; build 160 pages; check_links 0 broken internal.
- Subscriber-only fix (approved): added `ops/drafts/` to .gitignore and ran `git rm -r --cached ops/drafts/`. The files stay on disk, but the next deploy stops publishing them.
  - Caveat: the 7-setup PDF the midday deploy pushed (25ab406) is still in public git history, so the old version can still be downloaded from that commit.
  - kit-setup.md size note updated to about 0.32 MB.

## 2026-11-03 (Agentic rework of 14 chat-prompt use cases + hub notes, ~9:45 AM CT, asked by Nik in chat)
The 14 chat-prompt use cases from the Oct 28 backlog proposal (the 12 migrated Oct 19 pages plus the two letter pages added Oct 20-21; every tool was a plain chat app).
Rewritten as agent tasks (same slugs; new steps, prompt, tool notes, setup, FAQ "Which AI tools can do this?"; every product claim cites an official help page):
- `understand-a-confusing-letter`: reads the letter from a photo, Google Drive PDF or Gmail; asks first, then puts the deadline on Google Calendar; sends an email reply only after approval. New title "…and let AI handle the next step", seo_title "Understand a confusing letter with AI, then act on it". Notes that Claude's Gmail connector sees attachment names only.
- `appeal-a-health-insurance-denial`: reads denial/EOB from a Drive folder, adds the appeal deadline (+1 week-before event) after you OK it, writes the appeal and a call log as Google Docs; you send it the way the plan asks. Guide steps 1, 2 and 5 updated to match.
- `write-a-complaint-that-gets-fixed`: searches Gmail for order and support emails, builds a dated timeline, drafts the complaint and sends it only after approval; adds the deadline to the calendar. See also: let-ai-send-emails-for-you, make-a-customer-service-call.
- `moving-checklist-and-change-of-address`: Claude finds every company with your address in your email and puts utility dates on the calendar; ChatGPT Work's cloud browser fills in address-change pages, pauses for sign-in and asks before it saves; USPS left to you on usps.com.
- `organize-a-parents-care-paperwork`: Claude reads a Drive folder of scans and PDFs, builds a care binder Google Doc with sources per fact and a call log, and adds appointments after you OK them. See also: medication-reminders-for-a-parent.
- Sources added: Claude Help "Use Google Workspace connectors", OpenAI Help "Using cloud browser in ChatGPT", "Managing app permissions in ChatGPT", ChatGPT release notes. Tools now carry notes on who can do which step (Gemini/Grok/ChatGPT free = explain and draft only).
Labeled "Chat prompt" (an honest agentic version would just duplicate an existing page). New optional field `chat_prompt: {"agentic_alt": slug}`; build.py shows a "Chat prompt" badge on the page header, on cards and in /ai-agent-examples/, plus a note above the steps pointing to the agentic page:
- `fill-out-a-long-form` → hand-a-clunky-web-form-to-an-agent
- `review-a-lease-before-signing` → understand-a-confusing-letter
- `prepare-for-a-doctor-visit` → prescription-ready-and-time-to-leave
- `homework-help-that-teaches` → school-email-digest
- `tailor-your-resume-to-a-job` → job-match-digest
- `sell-your-stuff-online` → sell-on-marketplace-with-rules
- `test-a-side-hustle-idea` → get-a-researched-report-with-sources
- `write-a-letter-of-recommendation` → email-ghostwriter-style-guide
- `write-a-resignation-letter` → let-ai-send-emails-for-you
/use-cases/ vs /ai-agent-examples/
- /use-cases/: title "AI agent use cases you can copy and run, step by step"; new description; note under the lead: "Each use case is a step-by-step page you can copy and run… Want a quick overview first? AI agent examples puts everything agents can do on one page, grouped by part of life. Pages marked Chat prompt are one-off prompts…"
- /ai-agent-examples/: title unchanged; description now "…on one page, grouped by inbox, calls, shopping, travel, family, health and work. Each links to a how-to."; note: "This page is the one-page overview of what AI agents can do, grouped by part of life. To set one up, open its step-by-step page, or search and filter all of them in use cases…"
- CSS: .chat-badge, .chat-note, .hub-note in static/style.css (appended). BACKLOG.md: both Oct 28 proposals marked done.
- Deployed with scripts/deploy.sh at ~9:43 AM CT: main 29b81d2, publish 4abd7d6, GitHub Pages run 41666837834 success. Live check: /use-cases/, /ai-agent-examples/ and the rewritten and labeled pages return 200 with new titles, notes and badges; CSS live. (This line is committed with the next deploy.)

## 2026-11-03 (SEO improvement pass, ~9:30 AM CT, asked by Nik in chat)
Audit (all 159 built pages: titles, descriptions, H1s, heading order, image alt, canonicals, JSON-LD parse, sitemap, llms.txt, in-content links)
- Clean: one H1 per page, canonical on every page, every JSON-LD block parses, no image without alt, no heading-level skips, no duplicate titles or descriptions, every indexed page in the sitemap.
- Fixed: 8 use-case titles were 63-65 chars (cut off in Google). Added keyword-first `seo_title` (51-57 chars) to plan-your-day, daily ads/sales report, prescription-ready, weekend activities, team of agents, people-search removal, shared Apple account, scanned paper mail.
- Fixed: /about/ meta description was 83 chars; now a full sentence about how use cases are found, measured and sourced.
- llms.txt: added the newsletter, a link to each of the 8 category hubs and the past newsletter issues (were missing). llms-full.txt: each use case now includes its FAQ answers (31 use cases have them).
Internal links (build.py)
- Every use-case page: "New to this?" line now links "what an AI agent is, in simple terms" (/what-can-bots-do/ was linked from only 6 pages' content) before the no-code guide; pages that list OpenClaw or Hermes Agent as a tool link the OpenClaw vs Hermes guide.
- Use-case sidebar "More in <category>" box: added "All <category> use cases →" (category hub) and "Every AI agent example on one page →" (/ai-agent-examples/ was linked from 3 pages' content).
Newsletter signups
- Use-case pages: one-line pointer under the copy-paste prompt, "Want one new job like this each week, with a prompt to copy? Get the free BotsDoThat Weekly email" → /newsletter/ (was linked from 3 pages' content; existing sidebar card and end-of-page form unchanged).
- Long guides (cost, no-code, OpenClaw vs Hermes, email safety, what is an AI agent, AI agent examples): added a mid-article signup (existing newsletter_box, inline variant, after the 3rd section) in addition to the end form. New NL_MID_PATHS + _insert_mid in build.py.
New pages (Google autocomplete pulled Nov 3; neither duplicates an existing page)
- `let-ai-send-emails-for-you` (inbox, Easy), title tag "Can AI send emails for you? ChatGPT, Claude and Gemini". Targets "can chatgpt send emails for me / on my behalf", "can claude send emails for me", "can gemini send emails for me", "can ai agents send emails". Approve-before-send prompt, setup (official connect buttons, permission settings, drafts-only option), watch-outs, 4-question FAQ. Sources: OpenAI release notes + app permissions help, Claude Google Workspace connectors help, Gemini Apps tasks help, TechRadar hands-on (Jun 9, 2026; no attachments), Tatsulok comparison (Oct 14, 2026), Google suggestions. No stats.
- `set-up-chatgpt-scheduled-tasks` (work, Easy), title tag "ChatGPT scheduled tasks: ideas and how to set one up". Targets "chatgpt scheduled tasks ideas / examples / free / not working", "how to schedule chatgpt tasks". Plan limits (3 Free/Go, 5 Plus, 10 Business/Edu, 15 Pro/Enterprise), notification setup, why tasks pause, shared-link privacy, Pulse retirement, 5-question FAQ. Sources: OpenAI scheduled tasks help + release notes (Jun 17, Aug 25, 2026), Claude Cowork scheduling help, XDA and MakeUseOf hands-ons, 2 r/ChatGPT threads, Google suggestions. No stats.
- Now 118 use cases; source mix X 73/455 = 16% (both new pages use 0 X links).
- Deployed with scripts/deploy.sh at ~9:35 AM CT: main 61de7a6, publish a934e61, GitHub Pages run 41665358379 success. Live check: both new pages 200 with new titles, nl-pointer and mid-article signups live, new seo_titles and /about/ description live, both pages in sitemap. (This line is committed with the next deploy.)

## 2026-11-03 (Weekly SEO + AI-answer run, ~7:45 AM PT)
Audit (titles, descriptions, H1s, canonicals, JSON-LD, sitemap, robots.txt, llms.txt)
- 157 pages: no duplicate titles or descriptions, one H1 per page, canonical on every indexed page; robots.txt allows search + AI crawlers and points to the sitemap; llms.txt/llms-full.txt and sitemap include the new page. Descriptions already capped at 155 chars by mdesc (the 160+ hits were HTML entities).
- Fix: 4 use-case titles were 76-87 chars and truncated in Google. New optional `seo_title` field (build.py) used for the shopping-list photo cart, IFTTT plain-words, AI coach and ChatGPT + iCloud Mail guides.
New / improved pages (Google autocomplete pulled Nov 3: "ai agent to book flights", "can chatgpt book flights", "can ai agents book flights", "ai voice agent cost per month", "personal ai agent cost")
- New `book-a-flight-with-an-ai-agent` (travel, Medium), title tag "Can an AI agent book flights for you? How to do it safely": short answer up top, 5 steps, copy prompt with stop-before-payment, setup, watch-outs, 3-question FAQ (FAQPage + HowTo JSON-LD). Sources: OpenAI Help (cloud browser), Google blog (AI Mode travel), HN 49904198 (Dots trip review), HN 50174185 (Show HN flight booking in Claude), Travel Distribution News. 0 X. BACKLOG item closed.
- Cost guide: 2 new FAQ answers (on page, FAQPage JSON-LD and llms-full.txt) for "How much does an AI voice agent cost per month?" (300-minute example from the official per-minute prices) and "How much does a personal AI agent cost?" (plan range computed from the consumer price table).
- Source mix: 116 use cases, X 73/440 = 17% (ops/source-mix.md).
AI price refresh (all rows re-checked on official pages Nov 3; checked_on = 2026-11-03)
- Unchanged: OpenAI (gpt-6-astra, 6.1-sol, 6.1-terra, 6-luna, GPT-Live), Anthropic (Fable 5.1, Opus/Sonnet/Haiku 5.5), Google (4 Argon, 3.8 Flash, 3.1 Flash-Lite), xAI (grok-4.7, 4.3, voice), Groq, Mistral (Large, Large 4, Voxtral 3), Meta Muse Wonder, DeepSeek.
- Added: gemini-3.5-flash-lite $0.30 / $2.50 (cached $0.03); Gemini 2.5 Flash-Lite calls redirect to it from Dec 1.
- Plans: Claude Max is now $100 (5x) and a separate Claude Ultra is $200 (10x weekly, no 5-hour limit, $200 API credits); was "Max from $100, 5x or 20x". Google AI Plus $4.99 and AI Pro $19.99 a month are now shown in USD on gemini.google, so added and removed from "not verified". ChatGPT plan prices and SuperGrok still not shown on official pages (stay unverified).
- Blueprint cost notes and the cost guide are computed from the table at build time, so they follow automatically (blueprint models unchanged in price).
AI answers / analytics
- Citation checks: no direct access to ChatGPT, Perplexity, Google AI Overviews or Grok answers from this box; a web-search engine check for "how much does it cost to run an AI agent per month" and "how to build an AI agent without coding" did not cite botsdothat.com. The site is indexed for brand queries.
- Search Console and Cloudflare analytics: not accessed this run; no numbers reported.
- Checks: validate 0 errors (116 use cases); build 157 indexed pages + 404; check_links 12,082 links, 0 broken internal.
- Deploy: main cc21c29 / publish 10c018c; GitHub Actions run 41662208153 succeeded (7:17 AM PT). Live 200: /, new flight guide, cost guide (new FAQs present), /ai-pricing/ (Claude Ultra row present). This deploy line is committed with the next deploy.

## 2026-11-03 (News update, AM, ~7:40 AM ET)
- Added 3 items: `google-dreambeans-india` (Nov 3, minor, feature; Google India blog, TechCrunch, The Hindu; no x block, only low-engagement coverage), `gemini-2-5-auto-route-december` (Nov 2, notable, pricing; Gemini API changelog + deprecations; no x block), `apple-watch-live-rewind-siri-recap-beta` (Nov 2, notable, feature; TechCrunch, Apple Support, Engadget; no x block, top posts under 5 likes).
- X: re-measured 79 posts, measured_at 2026-11-03; raw research/x_news_measure_2026_11_03_am.json.txt (local), script research/news_x_2026_11_03_am.py. Top story unchanged: Gemini 4 Carbon 34,093 likes / 2,750 reposts / 6.91M views. No MAJOR release.
- Pricing: no table change (no Gemini 2.5 rows in the table). BACKLOG: Apple Watch recap use-case idea; Gemini 2.5 auto-route note for cost pages.
- Skipped: Claude message threads (already covered Nov 2), OpenAI Grid Protectors (energy policy), Anthropic amended S-1 (already covered), NYT v. Brave lawsuit, Squarespace/SUSE layoffs, Garry Tan token spend, GPT-Rosalind-6 (trusted access only), Hydrogen-1.0 (developer science model), enterprise agent press releases (Aion, Sequel, Abacum, Tripo, 10x), markets news, a mis-dated "Grok 4 released" aggregator entry.
- Checks: validate 0 errors; build 156 indexed pages + 404; check_links 11,994 links, 0 broken internal.
- Deploy: main b78dacf / publish 73b061a; GitHub Actions run 41635612757 succeeded in 23s (7:26 AM ET). This deploy line is committed with the next deploy.

## 2026-11-02 (News update, PM, ~3:30 PM ET)
- Added 6 items, all dated 2026-11-02: Claude API message threads beta (Claude Platform release notes; @ClaudeDevs), OpenAI LifeVal everyday-tasks eval (openai.com; @OpenAI), Meituan LongCat-2.5 (LongCat API changelog; @Meituan_LongCat), SemiAnalysis GDPx benchmark (SemiAnalysis; @SemiAnalysis_), ChatGPT Chat+Work tab merge and ChatGPT Classic retiring Jan 30, 2027 (TechCrunch, 9to5Mac; @9to5mac), Claude watermark extended to Mythos 5 / Opus 4.7 / Opus 4.6 / Sonnet 4.6 from Nov 3 (Mashable, Claude Help Center; no X post).
- build.py NEWS_CO: added Meituan and SemiAnalysis.
- X: re-measured 79 posts (74 existing refreshed + 5 new), measured_at 2026-11-02; raw file research/x_news_measure_2026_11_02_pm.json.txt (local, gitignored); script research/news_x_2026_11_02_pm.py.
- Top story unchanged: Gemini 4 Carbon (major, Oct 28), 34,089 likes / 2,750 reposts / 6.90M views. No MAJOR release this run.
- Pricing: no change to data/ai-pricing.json. BACKLOG: LifeVal chores as use-case ideas, GDPx watch-out, Chat+Work/Classic guide updates.
- Checks: validate 0 errors; check_links 11,986 links, 0 broken internal.
- Deploy: main 4960b80 / publish 627fe47; GitHub Actions run 41519811834 succeeded (3:31 PM ET). Live: /news/ 200 with the new items. This deploy line is committed with the next deploy.

## 2026-11-02 (Trending watch, midday)
- New: `turn-a-photo-of-your-shopping-list-into-a-cart` (shopping, Easy): photograph a handwritten list or export it from Notes and Walmart's Sparky turns it into a cart matched to your usual store and past purchases; you check every line and pay yourself. Sources: Walmart newsroom (Oct 30), PPC Land (Oct 30), Winning With Walmart, Market & Tech (Nov 2), Hip2Save hands-on (Oct 14). New tool `walmart-sparky` in tools.json. No price/deal framing.
- New: `make-your-agent-prove-it-finished-the-job` (work, Easy): a standing "no proof, not done" rule so agents show a confirmation number, email, link or screenshot and say NOT DONE when something failed. Sources: Eon benchmark (Oct 28; 19 models, 41 tasks, false "done" the most common violation, 290 runs, all 19 models), Ctech (Oct 30), arXiv 2606.09863 (false success 45-48% of failures in airline/retail tasks; AI judges best AUROC 0.65), booking-truth (0 vs 17 false successes in 120 sandbox trials), Ashutosh Singhal Substack (Jul 1).
- Extra sources: Engadget "How to use Claude Duet" (Oct 31; weekly sales and cashflow dashboard example) on `daily-ads-and-sales-report`; CAR Confidence used-car guide (UK, updated Oct 11) on `research-a-used-car-from-a-listing`. Both were X-only; X-only use cases now 5 (was 7).
- Refreshed 48 X posts. 115 use cases; X 17% of source links (73/435); all 12 new links are non-X.
- Checks: validate 0 errors; build 156 indexed pages + 404; check_links 11,965 links, 0 broken internal. Mentions/feedback: none (X search botsdothat / botsdothat.com / "bots do that" / @botsdothat since Oct 30 = unrelated uses; HN Algolia "botsdothat" 0 hits; web search shows only our own pages). Bugs/complaints: none.
- Deploy: main e0eecfc / publish acfda08; GitHub Actions run 41497739366 succeeded (1:08 PM ET). Live: both new guides and the two updated guides return 200. This deploy line is committed with the next deploy.

## 2026-11-02 (daily QA, 7:00 AM CT)
Checks
- Live site: up. Homepage, /news/, /use-cases/, /ai-pricing/, /advertise/, /newsletter/ and /run-your-bots-for-less/ all returned 200 (0.13-0.25s).
- Internal links: 0 broken (11,752 links before the change, 11,821 after; 154 indexed pages + 404). validate 0 errors.
- Outbound links (798 unique): no real breakages. The HEAD check flagged 15 support.google.com help pages, 3 The Next Web articles (including this morning's Apple Intelligence China source) and a YouTube video as 404/500, but every one loads (200) with a normal GET; the only exception is one Google help page that rate-limited (429). FTC pages still 404 to this box for every URL (known bot block). openai.com, Hacker News (405 to HEAD), Fast Company, Retail Dive, RentCafe, StreetInsider, Riverside, AHRQ, NAIC and Search Engine Land return the usual 403/405 bot blocks; Business Wire, U.S. News and thetechsignal.co timed out.
- Real browser (headless Chrome, live site): all 155 pages scanned at 320px wide with no page-level horizontal scroll, no JS exceptions and no failed requests or broken images. Homepage quick search ("spend limit") returns results, all-guides search `?q=resignation` shows "1 of 112 use cases", the copy-prompt button shows "Copied ✓", and the cost calculator deep link loads the Web Page Watcher preset.

Bug fixed
- On phones 380px wide or narrower, the homepage's opening "scanning X, Reddit and the web…" splash box was about 18px wider than the screen at 320px, so the end of the first line was cut off. It now uses a smaller font and padding on narrow screens (`static/style.css`). The other hero items that extend past 320px are decorative (radar art and hidden blip labels) and are already clipped by `.hero`.

Improvement for visitors
- New guide `practice-negotiating-your-salary-or-job-offer` (work, Easy), from the BACKLOG autocomplete item "ai to negotiate salary": pick a target and walk-away number from real pay data, draft a short counteroffer or raise email, and role-play the recruiter or manager with feedback. Sources: Forbes (Jun 15, 2025), Fortune (May 25, 2023), the BLS guide to using wage data in salary negotiations, and Google search suggestions. Watch-outs: the AI doesn't know real pay for your area, never invent a competing offer, keep internal pay data out of the chat. No stats or claims beyond the sources. Now 113 use cases; X is 73 of 423 source links (17%). BACKLOG item marked done; `ops/source-mix.md` updated.
- Deploy: main ce56a9b / publish 62761a8; GitHub Actions run 41451320890 succeeded. Live: the new guide returns 200 and the live stylesheet has the narrow-phone fix. This deploy line is committed with the next deploy.

## 2026-11-02 (News update, AM, ~7:30 AM ET)
- Added 6 items: `chatgpt-codex-shared-usage-december` (Oct 31, notable, pricing; OpenAI Help Center usage-limits + card/device-limits articles, The Decoder; coverage @codexresets_ 663 likes / 57 reposts / 80,390 views), `deepseek-dsh-superagent-prototype` (Oct 31, notable, agent launch; GitHub, TechNode, Help Net Security; no x block, no official DeepSeek post), `apple-intelligence-china-qwen` (Oct 31, notable, feature; Apple China newsroom, The Verge, The Next Web; no x block, only low-engagement reposts), `grok-api-text-watermark` (Oct 31, minor, feature; xAI docs; no x block), `claude-ultra-plan-no-5-hour-limit` (Oct 30, notable, pricing; Claude Help Center, The Next Web, claude.com/pricing; @claudeai 31,905 / 1,931 / 6.90M), `chatgpt-mobile-account-switching` (Oct 30, minor, feature; ChatGPT release notes; @thsottiaux 14,461 / 650 / 3.17M). All measured Nov 2 AM.
- Updated `openai-robots-txt-ai-training-signal`: headline/explainer now cover Microsoft (honors it from Feb 1, 2027) and Anthropic (already honors it); added The Verge and Search Engine Land sources.
- No new NEWS_CO entries. Top story unchanged: Gemini 4 Carbon (@sundarpichai 34,087 likes / 2,750 reposts / 6.89M views). Trending: ChatGPT Pro limits doubled (38,663 / 2,674 / 6.91M), Claude Ultra plan (new, 31,905 / 1,931 / 6.90M), Block Dessa.
- Refreshed X numbers on 71 existing items (all x blocks posted in the last 60 days). Raw response in research/x_news_measure_2026_11_02_am.json.txt (local only), applied with research/news_x_2026_11_02_am.py.
- Pricing: no table change (subscription-plan changes only; no official API token price changes found).
- Skipped: Gemini Drops October roundup (items already covered), Google PlanAssist for UK planning officers (government tool), OpenAI Agents API weekly updates (developer, employee post, no docs), Cursor marketplace malicious Claude Code extension (security incident), Android Studio Rabbit 2 bring-your-own-agent (developer-only), CNBC JPMorgan/Amazon agent-blocking analysis (analysis of known blocks), OpenAI short film teaser, OpenAI $20B raise / UAE deals / policy push, Anthropic monitor-evasion research (safety research), Meta-Fourier humanoid "Max" (anonymous-source report), GPT-6.2 Astra / Claude Mythos 5.5 / GLM-5.5 (rumors), LongCat-2.5 (developer-only open model), finance/markets stories. Nothing new on anthropic.com/news, Mistral news (since Oct 29), DeepSeek API updates (since Oct 17), Gemini API changelog (since Oct 30) or the Grok Bot changelog (still v0.78.1).
- BACKLOG: ChatGPT/Codex shared allowance + device caps + Claude Ultra rename for the run-for-less/cost pages; Apple Intelligence China watch; DeepSeek Super-agent watch for an always-on agent comparison.
- Checks: validate 0 errors (112 use cases); build 153 indexed pages + 404; check_links 11,752 links, 0 broken internal.
- Deploy: main f415f5d / publish bf6cd92; GitHub Actions run 41445977346 succeeded in 24s (7:36 AM ET). Live /news/ (200) shows all 6 new items and the updated robots.txt headline. This deploy line is committed with the next deploy.

## 2026-10-30 (News update, PM, ~1:40 PM MT)
- Added 7 items: `openai-teen-violence-safeguards` (Oct 30, notable, feature; OpenAI, Reuters via US News; no x block, no OpenAI post found), `zest-text-restaurant-concierge` (Oct 30, notable, agent launch; TechCrunch; no x block, only low-engagement aggregators), `doordash-amazon-agent-orders-tiny` (Oct 30, notable, industry; TechCrunch, Fortune; coverage @TechCrunch 38 likes / 7 reposts / 20,252 views), `gemini-api-computer-use-ga` (Oct 30, minor, feature; Gemini API release notes + Computer Use guide; no x block), `openai-robots-txt-ai-training-signal` (Oct 30, minor, industry; OpenAI, Google Search Central, Unite.AI; no x block), `pika-h3-flex-open-weights` (Oct 29, notable, model release; Pika blog, Business Wire, Hugging Face; @pika_labs 1,539 / 281 / 808,632), `elevenlabs-sfx-v3` (Oct 29, notable, model release; ElevenLabs blog; @ElevenLabs 477 / 115 / 995,333). All measured Oct 30 PM.
- New NEWS_CO entries: Zest, DoorDash, ElevenLabs, Pika. Top story unchanged (Gemini 4 Carbon); trending: ChatGPT Pro limits, Block Dessa, Claude for Legal.
- Refreshed X numbers on 54 existing items (items from Oct 14 on); Gemini 4 Carbon @sundarpichai now 33,990 likes / 2,742 reposts / 6.76M views; ChatGPT Pro limits @thsottiaux 37,637 / 2,616 / 5.55M. Raw response in research/x_news_measure_2026_10_30_pm.json.txt (local only), applied with research/news_x_2026_10_30_pm.py.
- Pricing: no table change (no official API token price changes found; Gemini Computer Use is billed as regular tokens).
- Skipped: OpenAI Private Intelligence promo post (product announced Sep 29 at DevDay, not new), OpenAI agent-monitoring research (safety research, same as AM skip), GPT-6.2 / Grok 4.8 leaks (rumors), Claude Enterprise Smart Reports and pooled budgets, Claude API 128 MB request limit, Microsoft Copilot harness in Foundry (enterprise/developer), Tencent WorkBuddy remote control (China-only), Cartesia Managed Agents, Mischief 1, Nace Drex Max (developer-only or single-source), CrowdStrike agent intrusion report and Alphabet/Reddit stock drop (security/markets). Nothing new from Anthropic models, xAI, Mistral, DeepSeek, Groq or Qwen since AM; Grok Bot changelog still v0.78.1.
- BACKLOG: Zest as a possible extra tool for `restaurant-reservations-by-agent`; "finish checkout yourself" watch-out for shopping guides; SFX v3 home-video sound guide idea; robots.txt AI-training opt-out note for the site.
- Checks: validate 0 errors (112 use cases); build 153 indexed pages + 404; check_links 11,734 links, 0 broken internal.
- Deploy: main 5d99c99 / publish 4c649ed; GitHub Actions run 41115896772 succeeded in 23s (1:31 PM MT). Live /news/ shows all 7 new items; top story and trending unchanged. This deploy line is committed with the next deploy.

## 2026-10-30 (midday trending watch)
- New use case `catch-calendar-clashes-hiding-in-your-email` (WIRED six-agent test, Fast Company, r/AI_Agents, Fieldwork, X). Extra non-X sources on `proactive-next-moves-bot` (HN 50292727) and `hand-your-most-hated-chores-to-a-personal-agent` (WIRED). Refreshed 48 X posts. 112 use cases, X 17% of source links (73/419).
- Checks: validate 0 errors; build 153 indexed pages + 404; check_links 11,718 links, 0 broken internal. No site mentions or complaints found.

## 2026-10-30 (SEO agent: newsletter conversion + SEO quick wins, Nik's growth request)
Newsletter (Kit form 10088120, unchanged; no test signup submitted)
- Signup box now also at the end of /use-cases/, /blueprints/, /ai-pricing/, /run-your-bots-for-less/ and /about/ (`NL_END_PATHS`). These were the only content hubs without one.
- "Forward it" line under every form now links the shareable /newsletter/ page (was /#subscribe).
- /newsletter/ landing page: title "Free AI agents newsletter: the BotsDoThat Weekly", visible breadcrumb, "What's in each issue" (only what issues really contain), "Read the latest issue" button, 5-question FAQ (free, weekly, no coding, unsubscribe, what happens to your email) with FAQPage + BreadcrumbList JSON-LD.
- Audit finding: no issue has been emailed yet (both sent_on null); new subscribers get only Kit's confirmation. Flagged in ops/growth-plan.md as the main newsletter blocker (send needs Grok CEO + Nik approval).
SEO quick wins (GSC Oct 22-26: cost and no-code queries at positions 61-98, /news/ 33 impressions at 8.2)
- Cost guide: title "How much does it cost to run an AI agent per month?" (Google autocomplete "ai agent cost per month", "how much does an ai agent cost per month"), description rewritten to 147 chars so it no longer truncates, new "AI agent cost at a glance" box (software, pay-per-use range from the existing table, voice per-minute, model choice) with jump links to the calculator and no-code guide. No new numbers; all values come from the page's existing computed data.
- No-code guide: title "How to build an AI agent without coding in 7 steps", new description.
- /news/: description reworded so the key part shows; new "New to AI agents?" line linking the explainer, no-code guide, cost guide and /newsletter/. Title unchanged (it already ranks ~8).
Plan and drafts
- New ops/growth-plan.md: newsletter audit, top 5 actions, weekly X content system + 5 X drafts for BotsDoThat - Marketing / Nik, 4-week SEO page plan from real autocomplete gaps, and free listing/backlink drafts (E-G). Nothing posted, emailed or submitted.
- Homepage, /advertise/, config.json sponsor_checkout and the @botsdothat account untouched.
- Checks: validate 0 errors (111 use cases, 12 blueprints); build 152 indexed pages + 404; check_links 11,631 links, 0 broken internal. Headless Chromium at 390px: no horizontal scroll, no JS errors on /newsletter/ and the cost guide.
- Deploy: scripts/deploy.sh at 8:38 AM CT (no other deploy running; origin/main was 34f53ab). main edeb45c / publish 36dc4e3; GitHub Actions run 41064875899 succeeded (finished 8:42 AM CT). Live checks 8:42 AM CT, all 200 with new titles and a signup form: /newsletter/, cost guide, no-code guide, /news/, /use-cases/, /blueprints/, /ai-pricing/, /run-your-bots-for-less/, /about/. This deploy line is committed with the next deploy.

## 2026-10-30 (daily QA, 7:00 AM CT)
Checks
- Live site: up. Homepage, /news/, /ai-pricing/, /use-cases/, /advertise/ and /newsletter/ all returned 200.
- Internal links, anchors, assets: 0 broken (check_links); validate 0 errors.
- Outbound links (617 unique, HEAD then GET with a browser user agent): no real breakages. Re-checked the flagged ones slowly: support.google.com (429 rate limit) and the Hacker News thread load fine (200). The rest are the usual bot blocks: openai.com, help.openai.com, chatgpt.com and claude.ai (403), ftc.gov / consumer.ftc.gov (404 to this box for every URL, same as Oct 29), meta.com help (400 to scripts), and Cloudflare challenges at Oracle's blog, Business Wire, Forbes, investing.com, NAIC, RentCafe, Retail Dive and StreetInsider (new since the Oct 29 PM news run; it's a "Just a moment..." challenge page, not a 404).
- Real browser check (headless Chromium, local build): no horizontal scroll at 320px or 1280px on 10 key pages (incl. the new iCloud Mail and IFTTT guides), no broken images, no JS errors (only the Cloudflare analytics beacon refusing localhost, expected). Copy-prompt button copies and shows "Copied ✓". Homepage instant search, `?q=` links, all-guides filter and the index-failure fallback all work. Live site at 390px: instant search returns results, no console errors.

Bugs fixed
- None found.

Improvement for visitors
- New guide `plan-your-day-from-your-calendar-and-to-do-list` (family, Easy), from the BACKLOG autocomplete item "ai to plan my day": an assistant connected to your calendar and task list proposes a time-blocked plan, you approve it, then it adds the blocks. Sources: r/todoist (Mar 24, 2026, Claude + Todoist + Google Calendar daily planner), r/ChatGPT (Jul 2025, weekly plan), Gemini Apps Help (Calendar, Google Tasks, Daily Brief), Claude Help Center (Google Workspace connectors) and Google search suggestions. Watch-out notes that Claude's own pages differ on whether its Calendar connector can add events. Now 111 use cases; X is 72 of 412 source links (17%). BACKLOG item marked done; `ops/source-mix.md` updated.
- Deploy: main c26aaa2 / publish 34f53ab; GitHub Actions run 41053581941 succeeded. New guide page returns 200 live. This deploy line is committed with the next deploy.

## 2026-10-30 (News update, AM, ~6:40 AM CT)
- Added 3 items (all dated Oct 29): `chatgpt-pro-usage-doubled` (notable, pricing; ChatGPT release notes, BleepingComputer, The Decoder; X @thsottiaux 36,588 likes / 2,552 reposts / 4,778,683 views, now Trending #1), `google-jules-winding-down` (notable, industry; @julesagent post, The Verge; @julesagent 1,131 / 62 / 154,851), `meta-style-sketch-ai-closet` (minor, feature; TechCrunch; coverage @MattNavarra 98 / 7 / 19,139). All measured Oct 30 AM.
- Extra sources on `gemini-edit-files-in-chat`: The Verge, 9to5Google. No new NEWS_CO entries. Top story unchanged (Gemini 4 Carbon); trending: ChatGPT Pro limits, Block Dessa, Claude for Legal.
- Refreshed X numbers on 51 existing items (items from Oct 14 on); Gemini 4 Carbon @sundarpichai now 33,732 likes / 6.68M views, Claude for Legal 31,438 / 7.69M, OpenAI API credits 9,019 / 1.95M, Mistral Large 4 5,690 / 627K. Raw response in research/x_news_measure_2026_10_30_am.json.txt (local only), applied with research/news_x_2026_10_30_am.py (now writes indent=2 to match the repo).
- Pricing: no table change (the Pro change is plan allowance, not API token prices; no new API prices found).
- Skipped: OpenAI misalignment monitoring and Anthropic self-assessment (safety research, consistent with the Oct 29 skip), Le Chonk "training camp" post (same release as Mistral Large 4), Claude Usage & Cost Analytics API and GitHub Copilot code review updates (developer-only), xAI custom moderation (covered by grok-api-guidelines), Meta x Ohio State Muse research, WIRED Accenture/Pentagon story (disputed), DeepSeek/Moonshot distillation report (unconfirmed), Canada-Cohere stake (not verified from a primary source), Alphabet stock, Rivian/VW assistant licensing. No new models from xAI, Anthropic, DeepSeek, Groq or Mistral since the last run; Grok Bot changelog still v0.78.1.
- BACKLOG: Style Sketch trip-outfit planning as a watch item for a "plan outfits / pack for a trip" entry once it's outside SEA; Jules users moving to Antigravity noted.
- Checks: validate 0 errors (110 use cases); build 151 indexed pages + 404; check_links 11,532 links, 0 broken internal.
- Deploy: main e0265a8 / publish d0e09bc; GitHub Actions run 41049255882 succeeded in 23s (6:36 AM CT). Live /news/ shows all 3 new items, with the ChatGPT Pro item at Trending #1. This deploy line is committed with the next deploy.

## 2026-10-29 (News update, PM, ~2:30 PM CT)
- Added 8 items: `mistral-large-4-open-weights` (Oct 29, notable, model release; Mistral news, TechCrunch, Hugging Face; X @MistralAI 4,076 likes / 532 reposts / 313,778 views), `claude-mobile-carplay-multi-account` (Oct 29, notable; @claudeai 4,218 / 151 / 213,017; Crypto Briefing), `gemini-edit-files-in-chat` (Oct 29, notable; Google blog; @GeminiApp 1,527 / 146 / 75,771), `amazon-alexa-for-shopping-100-actions` (Oct 29, notable; aboutamazon.com, TechCrunch; @amazonnews 13 / 2 / 1,670), `openai-model-spec-five-values` (Oct 29, notable, industry; OpenAI, model-spec.openai.com, Reuters; no x block: no OpenAI post found, only low-engagement aggregators), `granola-voice-typing` (Oct 29, minor; TechCrunch; @meetgranola 1,128 / 46 / 103,309), `gemini-shared-avatars` (Oct 29, minor; @GeminiApp 73 / 5 / 7,099; Gemini Help), `grok-bot-shopping-subscriptions` (Oct 27 changelog date, notable; x.ai/changelog/bot, The Tech Signal; @ericzakariasson 1,152 / 38 / 124,621). All measured Oct 29 PM.
- New NEWS_CO entries: Amazon, Granola. Top story unchanged (Gemini 4 Carbon); trending: Claude for Legal, Block Dessa, Genie 4.
- Refreshed X numbers on 44 existing items (items from Oct 14 on); Gemini 4 Carbon @sundarpichai now 32,739 likes / 6.15M views, Claude for Legal 30,202 / 7.1M. Raw response in research/x_news_measure_2026_10_29_pm.json.txt (local only), applied with research/news_x_2026_10_29_pm.py.
- Pricing: added row Mistral Large 4 ($0.70 in / $0.07 cached / $2.10 out per 1M) from Mistral's launch post; mistral.ai/pricing FAQ still quotes "Mistral Large" at $0.50 / $1.50, so that row stays.
- Skipped: "DeepSeek V4.1 Flash Cyber" (a third-party refusal-removed hosted variant, not a DeepSeek release), Mistral Responses API (developer preview), Meta developer MCP app tools (Oct 26, developer-only), Anthropic misuse self-assessment and AI for Science expansion (research/programs), Wabi and Mintive funding, OpenAI election center and gpt-4o lawsuit (not product news).
- BACKLOG: "find and cancel forgotten subscriptions" guide candidate (Grok Bot templates + Alexa Subscribe & Save), Alexa for Shopping as extra tool, Gemini file editing for study entries, CarPlay/Granola watch.
- Checks: validate 0 errors (110 use cases); build 151 indexed pages + 404; check_links 11,521 links, 0 broken internal.
- Deploy: main 1eadb29 / publish d7c4dac; GitHub Actions run 40940507850 succeeded in 29s (2:29 PM CT). Live /news/ and /ai-pricing/ show the new items and the Mistral Large 4 row. This deploy line is committed with the next deploy.

## 2026-10-29 (Trending watch, midday)
- New: `let-chatgpt-run-your-icloud-mail-and-calendar` (Inbox, Easy): ChatGPT's iCloud Mail and iCloud Calendar plugins (Oct 27, all plans). Sources: OpenAI Help Center, MacRumors, 9to5Mac, Engadget, r/ChatGPT; X @ChatGPT 5,790 likes / 391 reposts / 1,920,915 views (measured Oct 29).
- New: `tell-ifttt-what-to-automate-in-plain-words` (Work, Easy): IFTTT.ai AI Agent + plain-language Applets, free plan now unlimited Applets with 1,000 credits/month. Sources: IFTTT launch post, AI Agent page, Help Center, plans page, Product Hunt (#8 Oct 29, score 98, 7 comments), HiTecWeb; X @ltibbets 25 / 5 / 2,846. New tool `ifttt`.
- New: `get-an-ai-coach-that-helps-you-start-overwhelming-tasks` (Family, Easy): ChatGPT Projects + scheduled check-ins as a getting-started coach. Sources: r/ChatGPT parent post (Oct 28), manast.me ADHD body-double guide (Feb 7), OpenAI Help (scheduled tasks, Projects). No popularity number (Reddit counts not readable from the box).
- Extra sources: The Straits Times Muse test (Oct 28) on `proactive-next-moves-bot` (no longer X-only) and `restaurant-reservations-by-agent` (+ cancellation watch-out).
- Refreshed 46 tracked X posts. Source mix: 110 use cases, X 72/405 links (18%), X-only entries 7.
- Mentions/feedback: none. Bugs: none.

## 2026-10-28 (News update, PM)
- Added 9 items (all dated Oct 28): `google-gemini-4-carbon` (MAJOR, model release; Google blog, 9to5Google, VentureBeat; X @sundarpichai 15,791 likes / 1,173 reposts / 1,301,637 views), `chatgpt-dots-texting` (notable; ChatGPT Learn, The Verge, 9to5Mac; @ChatGPT 3,084 / 136 / 242,297), `claude-for-legal-artifacts` (notable; Claude blog, Reuters, Legal IT Insider; @claudeai 13,363 / 702 / 1,535,190), `google-connected-apps-platform` (notable; Google blog, TechCrunch; coverage @Marie_Haynes 27 / 2 / 2,243), `github-copilot-fusion` (notable, company Microsoft; GitHub changelog + Microsoft Copilot harness blog; @satyanadella 554 / 70 / 58,996), `nvidia-nemotron-3-5-transcribe` (notable; NVIDIA on Hugging Face, TechCrunch; @NVIDIAAI 3,106 / 245 / 223,086), `perplexity-voice-gpt-live-1` (minor; 9to5Mac; @AskPerplexity 152 / 13 / 31,495), `gemini-immersive-explorations` (minor; Google blog; @GeminiApp 385 / 29 / 21,792), `meta-waddle-world` (minor; TechCrunch; coverage @MattNavarra 33 / 1 / 8,233). All measured Oct 28 PM.
- New NEWS_CO entry: Perplexity. Gemini 4 Carbon is now the Top story.
- Refreshed X numbers on 32 existing items (all items from Oct 14 on); raw response in research/x_news_measure_2026_10_28_pm.json.txt (local only), applied with research/news_x_2026_10_28_pm.py.
- Pricing: no table change. Gemini 4 Carbon's announced intro price ($2 / $10, later $4 / $20) isn't on the Gemini API pricing page and the model isn't open to developers yet, so it's listed under not_verified. GitHub Copilot Fusion's 30% discount (through Nov 30) is noted in the news item only.
- Skipped: "Grok 5" (only a fan site; nothing on x.ai/news or the xAI release notes), OpenAI reportedly buying Google TPUs (unconfirmed), Amazon Alexa Photo Frame (no date on the official page), OpenAI-ServiceNow and Claude Enterprise smart reports (enterprise-only), Cloudflare GLM-5.3 data exposure, Giotto Alto/Solo.
- BACKLOG: dots texting as an extra source for the text-me agent entries; Connected Apps guide once it's live for normal users.
- Checks: validate 0 errors (106 use cases); build 146 indexed pages + 404; check_links 11,105 links, 0 broken internal.

## 2026-10-28 (Trending watch, midday)
- New: `add-an-ai-to-your-friends-group-chat-to-make-plans` (Bookings & travel, Easy), Instinct group chats on iMessage. Sources: TechCrunch (Oct 5), Business Insider (Oct 6), X @noahrshinn (Oct 27; 1,068 likes, 37 reposts, 137,199 views measured Oct 28).
- Extra sources: Link balance (Link help center, The Defiant, X @instinct) + watch-out on `pay-with-a-single-use-virtual-card`; Off Grid AI Product Hunt on the private-AI entry; TechCrunch on the family group-chat entry.
- Refreshed 45 X posts. Source mix: 106 use cases, X 69/382 links (18%), X-only entries 8.
- Mentions/feedback: none. Bugs: none.

## 2026-10-28 (Weekly SEO run (Wed), 10:15 AM CT)
Research (free sources: Google autocomplete, HN, web search)
- Gaps picked: agent file safety/sandboxing (autocomplete "sandbox ai agents", "best sandbox for ai agents", "are ai agents safe to use", "is hermes ai agent safe"; Ask HN 50192875) and insurance claims (autocomplete "ai to help with insurance claims", "chatgpt for insurance claims", "ai agent for insurance claims"; open BACKLOG item). Riverside candidate was already shipped on 10-27.

New pages
- `keep-an-ai-agent-from-deleting-your-files` (Work, Easy): one working folder, sandbox on, ask before deleting/moving, backups and a test restore, setup notes for Claude Cowork, Codex, OpenClaw and Hermes Agent. Sources: Claude Help (Use Cowork safely), Claude Academy best practices, OpenAI Codex sandboxing docs, OpenClaw sandboxing/workspace-access docs, Hermes Agent secure-on-a-work-machine guide, The Register (Jul 16, 2026), Ask HN 50192875 (4 points, 6 comments, measured Oct 28), GitHub anthropics/claude-code #86872. No time-saved claims.
- `put-together-an-insurance-claim-with-an-ai-agent` (Inbox & paperwork, Easy): agent gathers photos, receipts and dates into a claim packet and draft; you submit it yourself. Sources: NAIC, Insurance Information Institute, Texas Department of Insurance, Claude Help (Cowork). No stats quoted.
- New tools in data/tools.json: openclaw, hermes-agent.

Other improvements
- New "See also" box (build.py `see_also_html`, data field `see_also`). Used to fix the duplicate meal-plan backlog item: the one-off plan page and the recurring grocery-agent page now explain the difference and link to each other (no canonical, no deletion).
- Internal links into the new pages from: sort-and-rename-a-messy-folder, use-a-private-ai-on-your-own-computer-for-your-files, appeal-a-health-insurance-denial, get-roadside-help-abroad, the email-safety guide (Related), the OpenClaw vs Hermes safety section, and the "Are AI agents safe to use?" FAQ on /what-can-bots-do/ and /ai-agent-examples/. Plus automatic tag-based Related links, hubs and categories.
- llms.txt, llms-full.txt, sitemap.xml and the search index include both new pages. FAQPage, HowTo and BreadcrumbList JSON-LD are generated for both.

Checks
- validate 0 errors (105 use cases, 12 blueprints); build 145 indexed pages + 404; check_links 11,000 links, 0 broken internal, 647 unique external.

AI-citation check (Oct 28, ~10:10 AM CT)
- Web search tool: botsdothat.com/ai-agent-examples/ was the #1 result for "everyday AI agent use cases" and "AI agent examples for everyday life". Not in results for "what is an AI agent for beginners", "OpenClaw vs Hermes Agent", "how much does it cost to run an AI agent" or "how to keep an AI agent from deleting your files" (new page, not live yet at check time).
- Bing (top 10, plain HTML fetch) and DuckDuckGo HTML: botsdothat.com not present for any of the 6 queries (DuckDuckGo served a bot challenge for 2 of them).
- X: no posts mentioning botsdothat from other accounts.
- Not tested: Perplexity (403 without login), ChatGPT, Google AI Overviews and Grok answers (no logged-out access or tool for these).

Proposals (need approval, see BACKLOG)
- Rework or label the 14 chat-prompt use cases; clarify /use-cases/ vs /ai-agent-examples/ with cross-pointers; meal-plan canonical only if they still compete.

Deploy
- scripts/deploy.sh at 10:15 AM CT (no other deploy running; origin/main was 458fac8). main f7970a4 / publish db419ba; GitHub Actions run 40714089308 succeeded in 35s (10:15 AM CT). Live checks 10:16 AM CT, all 200: both new pages, /what-can-bots-do/, /ai-agent-examples/, the email-safety guide, /openclaw-vs-hermes-agent/, both meal-plan pages (See also box present), /use-cases/, /, llms.txt, llms-full.txt, sitemap.xml (both new URLs listed). This deploy line is committed with the next deploy.

## 2026-10-28 (daily QA run, 7:10 AM CT)
Status: live site https://botsdothat.com/ is up (homepage 200 in about 0.22 s; /use-cases/, /trending/, /news/, /advertise/, /ai-pricing/, /assets/app.js, /assets/style.css, the search index, sitemap.xml and llms.txt all 200).

Checks
- validate 0 errors (102 use cases before this run); build 142 indexed pages + 404; check_links 10,756 links, 0 broken internal. app.js passes a syntax check.
- Outbound links (628 unique): 563 OK, 65 not-200, none real. The checker's HEAD requests got 404 from support.google.com (10 help pages) and thenextweb.com (2 articles) and 405 from Hacker News and Zumper; every one returned 200 with the right page title on a normal GET (Zumper serves a bot challenge). Still script-only blocks: openai.com / help.openai.com, claude.ai, ftc.gov, Riverside help, RentCafe, Retail Dive, Android Authority, AHRQ, kit.com/privacy (429); Business Wire timed out.
- Console errors and real-device rendering were not checked in a browser this run (static review only).

Bugs fixed
- None found.

Improvement for visitors
- New guide from the backlog: `organize-your-photos-by-asking` (Family & home, Easy). Connect Google Photos to Gemini and use a task to pick the best shots from a trip or event, skip near-duplicates and save them to a new private album, optionally on a monthly schedule. The prompt forbids deleting, moving, editing or sharing anything. Watch-outs cover the gradual rollout (18+, not in some US regions), wrong picks (Ask Photos is experimental), albums being labels not folders, and checking shared albums for private photos. Sources: Gemini Apps Help, Google Photos Help (Ask Photos, albums), Google blog (Feb 10, 2026). No stats quoted. BACKLOG item marked done.
- After: validate 0 errors, 103 use cases; build 143 indexed pages + 404; check_links 10,824 links, 0 broken internal.

## 2026-10-27 (trending watch, midday)
- Added 3 use cases: turn-a-recording-into-an-episode-clips-and-posts (Riverside Agents; Riverside blog + help center, Forbes, Podnews, @NadavKeyson launch post 560 likes / 1,917 reposts / 991,250 views), use-a-private-ai-on-your-own-computer-for-your-files (Hob; HN 159 points / 36 comments, GitHub 243 stars, FounderMag, OSFY), get-a-text-before-something-needs-doing (Kiwi; Product Hunt #11 with 109 upvotes / 15 comments, Kiwi blog, Business Wire on Ant LingGuang 2.0). All measured Oct 27. New tools: riverside-agents, hob, kiwi.
- Non-X sources added to 6 X-only entries (X-only count 14 -> 8). Refreshed 43 X posts and 28 HN scores.
- Totals: 102 use cases, 358 source links, X 67/358 = 19%. No BotsDoThat mentions found on X, HN or the web.

## 2026-10-27 (weekly SEO and AI-chatbot run, 9:20 AM CT)
Deploy: main 4bde33a / publish d33cb3f (GitHub Actions run 40519984038 succeeded 9:19 AM CT). Live pages checked after deploy: /, /ai-pricing/, the cost guide, /trending/, /use-cases/, /blueprints/, /category/run-for-less/, /newsletter/, /advertise/, /privacy/, /ai-agent-examples/, the build guide, /run-your-bots-for-less/, both retitled use cases, llms.txt, llms-full.txt, sitemap.xml and robots.txt. All returned 200, and llms.txt now says prices were checked on 2026-10-27. The saashub-verification meta is still present, and VERIFY_META is unchanged.

Changes
- AI prices (data/ai-pricing.json): every checked_on is now 2026-10-27. Each official page was re-read: OpenAI pricing + API changelog + batch guide, Anthropic, Google Gemini API, xAI models, Groq, DeepSeek, Mistral, Meta launch post, claude.com/pricing, chatgpt.com/pricing and gemini.google/subscriptions. No API price changed from the previous values. Added: Meta Muse Wonder cached input $0.20, now listed on Meta's post, where it was null before. Added: Google AI Ultra consumer row, "from $99.99/month" for 5x AI Pro limits, $199.99/month for 20x, US pricing now shown on the official page. The Google not_verified entry is narrowed to the AI Plus and Pro USD prices. The DeepSeek source_url now has a trailing slash (https://api-docs.deepseek.com/quick_start/pricing/), because the old URL serves the "first API call" page to fetchers. The Haiku/Fable price line in pick-a-smaller-model-for-simple-jobs is unchanged and its date was updated to Oct 27. Blueprint cost notes are recalculated from the table, with no number changes. Still not_verified: ChatGPT Go/Plus/Pro prices (not shown in page text), xAI SuperGrok, Groq consumer, and Google AI Plus/Pro USD. Seen but not added: GPT-5.6 Sol promo pricing ($4/$20 through at least Nov 21, 2026), gemini-3.5-flash-lite ($0.30/$2.50), and DeepSeek Search/Fetch at $0.75 per 1K requests, billed from Nov 1, 2026.
- New quotable content for search gaps:
  1. A "Cheapest AI API by job" table at /ai-pricing/#cheapest, plus a matching FAQ (in FAQPage schema) and a line in llms-full.txt. It is computed only from verified rows: overall Groq gpt-oss-20b $0.075/$0.30; small from the big labs gpt-6-luna and Haiku 5.5 $0.10/$0.50; with a free tier gemini-3.1-flash-lite $0.25/$1.50; mid-size gpt-oss-120b $0.15/$0.60; flagship grok-4.7 $2/$6; DeepSeek flash off-peak $0.15/$0.60; batch 50% off.
  2. A cost guide FAQ, "How do I work out what my AI agent will cost?", giving the formula, 4 numbered steps (including checking the usage page after one test run) and a worked example.
- Technical SEO: added ItemList schema to /trending/ (top 20), /use-cases/ (all 99), /blueprints/ (12) and all 8 category pages. ItemList pages went from 3 to 14. Added an sr-only h2 on /trending/ to fix the h1→h3 skip. Category descriptions now use mdesc, fixing /category/run-for-less/ at 194 chars. Trimmed the /newsletter/ (165), /advertise/ (188) and /privacy/ (169) descriptions. Shortened 2 long use-case titles (slugs kept): "Have a bot watch your kids' team apps for plan changes" and "Let your bot sign in without seeing your passwords".

Checks
- validate 0 errors (99 use cases, 12 blueprints); build 139 indexed pages + 404; check_links 10,478 links, 0 broken internal. The SEO audit script found 0 issues: title and description lengths, canonical, one h1, heading order, JSON-LD parse, and no duplicate titles or descriptions. robots.txt allows the AI crawlers and lists the sitemap; the sitemap has 139 URLs.
- Cloudflare Web Analytics (GraphQL, bots excluded), Oct 20 00:00 to Oct 27 00:00 CT: 89 visits, 112 page views, google.com referrals 25 visits, t.co 1. Top pages: / (56 pv), /blueprints/ 6, /use-cases/ 5, /news/ 5. US 74 visits. p75 LCP 0.73 s, INP 64 ms, CLS 0.002. This window is a little different from the Oct 26 baseline (78 visits / 101 pv / 18 Google), so the two are not an exact match.
- Search Console: not available this run. The box has no API access, and I didn't use a signed-in browser.
- AI/search citation check (web-search tool used in this run, Oct 27): botsdothat.com/ai-agent-examples/ showed up as result #1 for "AI agent examples for everyday life" and #3 for "AI agent use cases for everyday people". It did not appear in the top 5 for "how to build an AI agent for beginners", "cheapest AI API 2026" or "how much does it cost to run an AI agent per month". DuckDuckGo HTML top ~10 did not show botsdothat for any of the 5 queries. Bing blocked script access. Google, ChatGPT and Perplexity answers could not be verified.

## 2026-10-27 (daily QA run, 7:00 AM CT)
Status: live site https://botsdothat.com/ is up (homepage 200 in about 0.26 s; /use-cases/, /trending/, /news/, /advertise/, /ai-pricing/, app.js, style.css, sitemap.xml and llms.txt all 200).

Checks
- validate 0 errors (98 use cases before this run); build 138 indexed pages + 404; check_links 0 broken internal links. app.js passes a syntax check; the search index loads (114 entries). Every page has one h1 and a viewport tag; no images without alt text, no empty links or buttons, no missing local images or scripts.
- Outbound links (470 unique): no real breakages. Script-only blocks: openai.com and help.openai.com (403), claude.ai (403), investing.com and retaildive.com (403), YouTube and Hacker News (429 rate limits), kit.com/privacy (429). ftc.gov and consumer.ftc.gov now return 404 to scripts for every page, even the homepage (they used to 403); the three FTC pages we link still show up in a current web search, so this is a bot block, not moved pages. Meta help (400), dev.meta.ai (500) and Business Wire (timeout) failed to curl but loaded fine through a normal fetch.
- Console errors and real-device rendering were not checked in a browser this run (static review only).

Bugs fixed
- None found.

Improvement for visitors
- New guide from the backlog: `find-an-apartment-that-fits-your-list` (Family & home, Easy). It walks through using the rental apps inside ChatGPT (Apartments.com, Zumper, RentCafe, Apartment List) to search live listings from a must-have list, compare rent, fees and pet rules, and request tours only for picked places. The prompt tells the AI not to guess missing details or contact anyone without a go-ahead. Watch-outs cover stale listings, rental scams (FTC advice) and not sharing ID or SSN early. Sources: CoStar/Apartments.com press release (Sep 8, 2026), RentCafe help, Zumper, FTC. No stats quoted. BACKLOG item marked done.
- After: validate 0 errors, 99 use cases; build 139 indexed pages + 404; check_links 0 broken internal.

## 2026-10-26 (news update, 2:30 PM CT)
- Added 6 items to data/news.json (newest first): GPT-6.1 Terra, OpenAI's new mid-size computer-use model at $1 in / $5 out (Oct 26, notable, X @OpenAI); Anthropic files S-1 for a Nasdaq IPO as "ANT" (Oct 26, notable, X @AnthropicAI); Claude for Nonprofits plugin (Oct 26, notable, X @claudeai); Claude Enterprise merges chat and Cowork (Oct 23, notable, missed earlier, no official X post found); Gemini Notebook as a Connected App in Gemini (Oct 23, notable, missed earlier); Walmart Agent Gateway and Agent Profiles for AI shopping agents (Oct 21, notable, missed earlier, no credible high-engagement X post).
- Rated GPT-6.1 Terra notable, not major: it is OpenAI's mid tier, and GPT-6 Astra remains the flagship. Top story stays Claude Duet.
- New company "Walmart" in NEWS_CO (scripts/build.py).
- Pricing: added gpt-6.1-terra ($1.00 / $5.00, cached $0.05) to data/ai-pricing.json from the official OpenAI pricing page.
- X numbers for the 3 new posts: research/x_news_measure_2026_10_26_pm.json.txt, applied by research/news_x_2026_10_26_pm.py. Other tracked posts were re-measured this morning.
- No new use case: Terra's form filling and invoice entry are already covered by existing web-form and invoice use cases; Walmart agent shopping is logged for the backlog once Agent Profiles roll out.
- Checked: OpenAI API changelog and pricing, Anthropic news, Claude blog, xAI news, Mistral, DeepSeek updates, Google blog and Workspace Updates, TechCrunch, and X posts from the major labs since this morning. Skipped: Mirendil Fern 0.1 and Nanbeige4.3-33B (small labs, research-scale), a Gemini "Remembered items" APK teardown (unreleased), and roundups.

## 2026-10-26 (daily QA run, 7:15 AM CT)
Status: live site https://botsdothat.com/ is up (homepage 200 in about 0.2 s; /use-cases/, /trending/, /news/, /advertise/, app.js, style.css and the search index all 200).

Checks
- validate 0 errors (94 use cases before this run); build 134 indexed pages + 404; check_links 0 broken internal links. A quick scan found no images without alt text and no empty links or buttons.
- Outbound links (686 unique): no real breakages. Bot-check or rate-limit responses to scripts only: openai.com, help.openai.com, claude.ai, ftc.gov / consumer.ftc.gov (whole domain 403s to curl), investing.com, and 10 Hacker News items (429 rate limit; all 10 confirmed live stories through the HN API).
- Console errors and real-device rendering were not checked in a browser this run (static review only).

Bugs fixed
- Meta moved its Muse help pages from /help/artificial-intelligence/ to /help/superintelligence/. The two old links redirected and then failed for scripts, so they now point at the new URLs (data/use-cases.json, data/tools.json); both new pages were opened and confirmed.

Improvement for visitors
- New guide from the backlog: `compare-two-documents` (work, Easy). Plain steps that pair AI's plain-words list of changes with Word's built-in Compare as the exact check, a prompt that asks for every change with both wordings quoted, watch-outs about missed deletions, getting a lawyer for binding documents and keeping private details out, and two FAQ answers. Sources: Microsoft Support, Contract Nerds, Draftable. No stats quoted.
- After: validate 0 errors, 95 use cases; build 135 indexed pages + 404; check_links 0 broken internal.

## 2026-10-26 (news update, 6:30 AM CT)
- Added 6 items to data/news.json (newest first): Gemini API stores requests by default for new paid projects (Oct 26, minor); Block's Dessa full-duplex speech model, research preview only (Oct 23, notable, X @jack); OpenAI trains frontier models offline (Oct 23, notable, X @OpenAI); OpenAI Agents API scheduled automations (Oct 23, notable, docs + community post, no official X post found); OpenAI legacy model shutdown of GPT-4, GPT-3.5 Turbo, o1, o3-mini, o4-mini, gpt-image-1 and others (Oct 23, minor); ChatGPT locked chats (Oct 20, notable, missed earlier; no credible high-engagement X post).
- New company "Block" in NEWS_CO (scripts/build.py).
- Re-measured all 38 tracked X posts (research/x_news_measure_2026_10_26_am.json.txt, applied by research/news_x_2026_10_26_am.py). Top story is still Claude Duet (no new major item).
- No pricing changes (retired OpenAI models weren't in data/ai-pricing.json). No new use case: Agents API automations is already covered by the scheduled-bot use cases.
- Checked: OpenAI, Anthropic, Google/Gemini changelog, xAI news and release notes, Mistral, DeepSeek, OpenAI API changelog and deprecations, TechCrunch, and X posts from the major labs since Oct 23. Skipped: OpenAI Cosmos DB storage engineering post, Claude Code 2.1.310 (changelog-level), Gemini small-business tools (Oct 20, outside window), opinion pieces and roundups, and anything without an official or reputable source.
- validate 0 errors; build 134 pages; check_links 0 broken.

## 2026-10-24 (late morning CT) — Sources beyond X: "Seen on" line, multi-site heat, 12 new use cases
- Nik's ask: stop relying on X alone. Before: 61/162 source links were X (85% of community links); 37 of 82 use cases were X-only. After: 61/316 (28% of community links); 14 of 94 X-only. Full numbers and method: ops/source-mix.md (re-run `python3 scripts/source_mix.py`).
- data/use-cases.json: 53 existing entries gained 96 non-X sources (YouTube, Hacker News, GitHub, Reddit). New optional source fields: `kind` can now be `hn`, `youtube` or `github`; `stats` {points|upvotes|comments|views|stars: int}; `measured_at`; `posted_at`. validate.py checks them (integers only, measured_at required).
- 12 new use cases (origin `community-backfill-2026-10-24`): researched report with sources, documents to podcast (Gemini Notebook), private smart-home AI, live screen/camera tech help, meeting notes, language speaking practice, interview rehearsal, build a small app by describing it, sort and rename a messy folder, voice memos to notes, read old handwriting, PDF invoices to a spreadsheet. New tools in tools.json: `notebooklm` (Gemini Notebook, formerly NotebookLM) and `home-assistant`.
- Display: cards show a small "Seen on X · Reddit · YouTube" line (only when a use case has 2+ platforms); use-case pages show it under the header, add the measured numbers next to each source, and a sidebar "Also discussed on" box.
- Ranking: heat now sums every measured post from the last 60 days: X (likes + 2×reposts), Reddit (upvotes) and Hacker News (points), each ÷ weeks since posted. YouTube views and GitHub stars are shown but not counted (different units, accumulate over years). Entries without an X/Reddit popularity block can now trend from an HN post (book-an-appointment-with-an-ai-agent entered at #30). /about/ and /trending/ text updated.
- Reddit scores aren't readable from the box (JSON 403/login; RSS has no scores), so new Reddit sources carry no numbers.

## 2026-10-24 (morning CT) — Per-page social preview images
- 18 pages now have their own 1200x630 og:image / twitter:image: the top 15 use cases on /trending/ (snapshot Oct 24) plus /use-cases/, /trending/ and /blueprints/. Images were made by the Marketing bot.
- Source PNGs live in static/og/<slug>.png and publish at /assets/og/<slug>.png. data/og_images.json maps canonical path -> image (trailing slash normalised). Every other page keeps /assets/og.png. All pages keep og:image:width 1200, og:image:height 630 and twitter:card summary_large_image. build.py prints a WARNING if a mapped path has no built page.
- Regenerate when the ranking changes: edit RANK in scripts/make_og_images.py (it reads data/use-cases.json and needs the source art in /workspace/botsdothat/og-images/_art/<slug>.jpg plus Poppins fonts), run `python3 scripts/make_og_images.py` (writes to /workspace/botsdothat/og-images/ + manifest.csv), then copy the PNGs into static/og/, update data/og_images.json, and deploy with scripts/deploy.sh. Check each PNG is 1200x630 and under 1 MB.

## 2026-10-23 (7:30 PM CT) — Sponsor self-serve checkout is live (Stripe live mode)
- /advertise/ "Book & pay" buttons now open live Stripe Payment Links (account acct_1UTrztBgq3cPhA7u). Featured $49, Run for less $99, Bundle $149, Newsletter issue $50; one-time, no renewal. Each collects website URL, headline + one-line description, and preferred start month (newsletter: optional logo link instead). Promo codes on, post-payment invoice on, redirect to /sponsor-thanks/, Managed Payments off.
- Codes: FOUNDING (100% off once, featured only, 3 uses). New FIRST2 (100% off once, newsletter only, 2 uses) for Nik's "first 2 issues free"; shown on the newsletter tier.
- Double-booking: the Run for less and Bundle links each stop after 1 completed sale. **Monetization routine:** if either one shows a completed sale, deactivate the other link in Stripe until that month's placement ends, then reactivate both (or reset the limit). /sponsor-thanks/ and /sponsor-terms/ now say that if a spot was already taken, we tell the buyer within 1 business day and refund in full.

## 2026-10-23 (6:45 PM CT) — New /sponsor-terms/ page
- New plain-English /sponsor-terms/. It covers:
  - What we accept (relevant AI, automation and productivity tools) and what we don't (adult content, gambling, crypto get-rich schemes, misleading claims, malware or scams).
  - Every sponsorship is labeled "Sponsored".
  - Each ad is reviewed before it runs, usually within 2 business days, with a full refund if we decline it.
  - What the sponsor provides (name, URL, headline, short text, logo). We may lightly edit it, and claims must be accurate and are the sponsor's responsibility.
  - Placement runs for the period bought, starting from the chosen month, with no auto-renewal.
  - Refunds: a full refund before the spot goes live, and none for the current period after that.
  - No guaranteed traffic; measured stats are shared on request.
  - Payments are processed by Stripe; contact hello@botsdothat.com.
  - Last updated Oct 23, 2026.
- Linked from the footer (next to Privacy) and from /advertise/ under "Our rules". It is in the sitemap automatically. The /advertise/ buttons are unchanged, and payment links will come later.

## 2026-10-23 (6:45 PM CT) — Share buttons and "forward it" line
- Every use case, blueprint and guide page (no-code build, cost, OpenClaw vs Hermes, safety, what's an AI agent, examples, Run for less) now ends with a "Share this" bar before the newsletter signup:
  - Share on X: an intent URL with the page title, the URL and via=botsdothat.
  - Copy link: uses the Clipboard API, falls back to execCommand, then shows the URL. With JS off, a read-only URL field shows instead.
  - Email a friend: a mailto with a subject and the link.
- The bar is plain links plus one button, with inline SVG icons. There are no third-party scripts or trackers. Buttons have aria-labels, 44px touch targets and a polite status message.
- Every newsletter form now has the line "Know someone who'd like this? Forward it, or send them to botsdothat.com/#subscribe". The homepage form after the trending grid carries `id="subscribe"`.

## 2026-10-23 (6:30 PM CT) — Tool cost text: Claude Cowork and Grok Bot
- data/tools.json `claude-cowork` cost: "Paid Claude plans only (Pro, Max, Team, Enterprise)". Verified Oct 23 on https://support.claude.com/en/articles/13345190-get-started-with-claude-cowork ("Cowork is available to paid Claude plans (Pro, Max, Team, Enterprise) only").
- data/tools.json `grok-bot` cost: "Included with paid individual Cursor plans and Cursor Teams; or link SuperGrok, SuperGrok Plus or SuperGrok Heavy; or a self-serve Grok Business seat". Verified Oct 23 on https://docs.x.ai/grok-bot/overview ("included with every paid individual Cursor plan and with the Cursor Teams plan. You can also link an individual SuperGrok, SuperGrok Plus, or SuperGrok Heavy subscription, or sign in with a seat on a self-serve Grok Business plan").
- Both entries already linked these pages in their `url` field, which is how every tools.json entry cites its source.

## 2026-10-23 (night CT) — Review quick wins, part 2: nav order, headings, honest setup sizes, blueprint links, logo schema, real dateModified
Follows the evening batch (ae4390f), which already shipped privacy, contact email, ticker tabindex, mobile menu, newsletter fallback, popularity hiding and X links. tools.json was not touched (the CEO agent owns it).
- Nav: "What's an AI agent?" is first. At 641 to 899px the link row now fades on the right while links are hidden off-screen (JS toggles `.menu-more`). Without JS the row always fades at that width.
- /category/run-for-less/: title "AI cost-saving guides for your bots", H1 "Cost-saving guides for your bots". It was "AI agents for run your bots for less" and duplicated the hub H1.
- Heading order: a visually hidden H2 now sits before the card grid on /use-cases/ and every /category/* page, so headings go H1, H2, H3.
- Blueprints: "Rough setup time: about N minutes" is replaced with "4-step bot" (every blueprint has 4 steps). phone-call-bot reads "4-step bot · needs a calling add-on". The guide table column is now "Size". validate.py rejects durations in setup_time.
- Unsourced time claims removed. These became "short" or were cut: "2-minute summary" (morning-inbox-briefing), "2-minute Monday briefing", the morning-news-digest title (slug kept), resignation letter "in a couple of minutes", confusing letter "In a few minutes" and "Reply in two minutes". Sourced figures stay unchanged.
- Blueprint links remapped:
  - watch-for-one-important-letter and reply-to-customer-reviews no longer show an unrelated bot (none fits).
  - catch-airline-schedule-changes now shows only travel-day-guardian.
  - plan-and-book-a-whole-trip-by-text and pay-with-a-single-use-virtual-card no longer show travel-day-guardian.
  - sunday-family-calendar-check now shows only family-calendar-guardian.
  - chase-an-unpaid-invoice now shows only follow-up-finder.
  - time-sensitive-inbox-watcher moved from follow-up-finder to morning-inbox-briefing, which flags deadlines within 48 hours.
- Schema: one shared Organization (name, url, `logo` = /assets/img/logo-512.png rendered from favicon.svg, `sameAs` X) is used for home, explainer, guides, HowTo and use-case pages. No named Person editor was added.
- dateModified / "Updated" dates now change only when content changes. Pages use MOD tokens, and page() hashes title, description, body and JSON-LD against data/content-dates.json, keeping the stored date when the hash is unchanged. This covers the explainer, examples, the no-code guide, the cost, OpenClaw and safety guides and the disclosure. Sitemap lastmod follows the same dates. datePublished is fixed: explainer 2026-10-20, the no-code guide and the 3 new guides 2026-10-23. Before this change both values were the build date.
- Footer: "Follow on X (@botsdothat)" (rel="me"). /newsletter/ adds "Between issues, follow @botsdothat on X". llms.txt About lists Privacy, the X account and hello@botsdothat.com. /about/ Contact adds GitHub issues as a secondary option after the email.
- Newsletter promise: already one wording sitewide from the evening batch ("3 to 5 practical jobs you can hand to AI each week" plus "Free, one email a week"), so it was left as is.

## 2026-10-23 (evening CT) — Site review batch: inline signups, privacy page, contact email, mobile menu, ChatGPT agent retired
Implements the site review (all items except #6 homepage reorder and #7 intro/rotating headlines, which were left untouched). Kit itself was not touched.
- Newsletter: the same Kit form (10088120, double opt-in) now appears at the end of every use case, blueprint, guide (no-code build, cost, OpenClaw vs Hermes, safety, what-is-an-AI-agent, examples), /trending/ and /news/, plus once on the homepage right after the trending grid. `newsletter_box(uid, variant)` gives every form unique ids. One promise everywhere: "3 to 5 practical jobs you can hand to AI each week". Every form has a Privacy link under it.
- Unsold sponsor spots ("Your agent or tool could be here") now show a newsletter signup card instead (`featured_slot` falls back to `newsletter_box`). The homepage bottom shows one signup when no sponsor is booked. On screens under 1000px the use-case sidebar card is hidden so mobile readers don't see two forms back to back. Advertise stays in the footer.
- New /privacy/ (plain English): Kit email collection, double opt-in, unsubscribe any time, cookie-free Cloudflare Web Analytics with no personal data, we never sell or share data, contact hello@botsdothat.com, last updated Oct 23, 2026. Linked in the footer and under every signup form, and listed in the sitemap.
- Contact: `config.contact_email` is now hello@botsdothat.com, so footer Contact, about, disclosure and advertise use mailto links. /advertise/ has an "Email us about this spot" mailto per tier plus the bundle, each with its own subject line. The audience copy now says (honestly, with no numbers) that Search Console and Bing were verified Oct 23 and Cloudflare Web Analytics went live Oct 23, and that measured numbers will be shared on request once there's a meaningful sample.
- Mobile nav: a Menu button at 640px and below opens the full link list. It is accessible: `aria-expanded`/`aria-controls`, Esc closes it and returns focus to the button, it closes on a click outside or on a link, and opening it focuses the first link. Without JS the old scrolling row still shows. The header CTA reads "Weekly email" under 480px. Labels are now: Trending, Use cases, Build a bot, What's an AI agent?, AI news, Run for less. "Build a bot" is used in the nav, the /blueprints/ title and h1, blueprint breadcrumbs and the footer. URLs are unchanged, and Trending and Use cases were not merged.
- "Popularity: not measured" badges and the empty sidebar box are hidden. About explains that unmeasured items show no number.
- /trending/: the formula is replaced by one plain sentence and a "How we rank" link to /about/#popularity, where the formula stays. The calculator has a one-line "Tokens?" explainer. Category and Run-for-less page headers stack the icon above the title at 640px and below.
- X: @botsdothat (https://x.com/botsdothat) is linked in the footer and on about, with `twitter:site` meta and Organization `sameAs`.
- Ticker: the aria-hidden duplicate links get `tabindex="-1"`.
- Sources: the 22 "Google search suggestions" sources are now labeled "Search demand signal" (with a tooltip saying they aren't a source of facts). None were removed or replaced.
- ChatGPT agent discontinued. OpenAI's help page https://help.openai.com/en/articles/11752874-chatgpt-agent now says "ChatGPT agent is no longer available. Use ChatGPT Work … For supported browser workflows, see Using cloud browser in ChatGPT". https://help.openai.com/en/articles/20001280-using-cloud-browser-in-chatgpt says cloud browser is part of ChatGPT Work on paid plans, excluding Free and Go, and that availability varies during rollout. Changes:
  - The tools.json `chatgpt-work` entry is renamed to "ChatGPT Work (cloud browser)", with cost "Paid ChatGPT plans only (not Free or Go); rolling out". It is used by 13 use cases and 2 blueprints, and their cloud-browser notes still apply.
  - The explainer text now says "ChatGPT Work".
  - The safety guide's OpenAI source now points to the cloud-browser help page.
- Checks: validate 0 errors (82 use cases, 12 blueprints); build 121 indexed pages + 404; check_links 7,934 links, 0 broken internal; no duplicate ids on any page. Lighthouse mobile (local) for home, a use case and /privacy/: performance 99/100/100, accessibility 100, best practices 96, SEO 100. Screenshots are in /workspace/review/ship/.

## 2026-10-23 (5:55 PM CT) — Three new beginner guides: AI agent costs, OpenClaw vs Hermes Agent, email/calendar safety
- New /how-much-does-it-cost-to-run-an-ai-agent/ (Article + FAQPage + BreadcrumbList): every number is computed at build time from data/ai-pricing.json and the existing calculator presets (cheapest/priciest per blueprint, worked Morning Inbox Briefing math, app-plan table, voice per-minute with a labeled 10-minute example, batch providers). Each row links to the calculator with `?bot=`. OpenClaw/Hermes cost section cites official docs only. Reddit self-reported costs left out on purpose.
- New /openclaw-vs-hermes-agent/ ("OpenClaw vs Hermes Agent: a beginner's guide"): what each is, which Hermes (Nous Research's Hermes Agent, confirmed via each project's migration docs), side-by-side table (maker, price, setup, where it runs, chat apps, models, schedules, memory, safety controls, switching), how to pick, costs, safety tips, FAQ incl. "cheapest way to run Hermes Agent". Every fact cites the OpenClaw or Hermes README/docs. No Nous Portal price given (not in our data).
- New /is-it-safe-to-give-an-ai-agent-your-email/: prompt injection, too much access, sending without review, 8 "you stay in charge" rules, safe-by-design blueprints, OpenClaw/Hermes section. Cites OWASP LLM01/LLM06 2025, OpenAI prompt-injection page and ChatGPT agent help article, Google linked-apps help, OpenClaw and Hermes security docs, WIRED.
- Cross-links: footer Explore; use-case cost tip and "New to this?" line (safety link on inbox-category or Gmail/Outlook/calendar-tagged use cases); blueprint cost box and setup box (safety link when the bot touches email/calendar); /what-can-bots-do/, /ai-pricing/ FAQ, /run-your-bots-for-less/ FAQ, and the no-code guide (step 7, safety rules, email FAQ).
- Machine files: the 3 pages added to sitemap (automatic), llms.txt Start here, llms-full.txt (one section each); search-index.json now includes these 3 plus the no-code guide (category "Guide").
- Wording fix in the no-code guide's free-plans FAQ: "ChatGPT agent needs a paid ChatGPT plan" → "ChatGPT's cloud browser needs a paid ChatGPT plan" (OpenAI's ChatGPT agent help page now says ChatGPT agent is no longer available). tools.json still names the tool "ChatGPT agent (cloud browser)"; left for the tool-data owner.
- Checks: build OK, validate 0 errors, check_links 0 broken internal; JSON-LD parses; titles ≤65 chars; Cloudflare beacon present.

## 2026-10-23 (5:40 PM CT) — Fix: clipped descenders in gradient headlines
- Bug (reported by Nik): in the homepage hero, the gradient words ("handing everyday") lost the bottoms of g/y. `background-clip:text` only paints inside the element box, and with line-height 1.02 the descenders of fonts like Segoe UI/Inter fall outside it. Reproduced locally with Inter and DejaVu Sans.
- Fix (static/style.css): `.k-grad` gets bottom padding .16em (plus .06em on the right), cancelled by margin-bottom -.16em so the layout doesn't move. The rotator (`.rotator` and its spans) goes from 1.08em to 1.24em tall, with margin-bottom -.16em. The XL news headline (`.nt--xl .nt-h`) gets the same padding/negative-margin pair, and page h1s (`.kinetic-sm`) get padding-bottom .1em.
- Checked in headless Chrome at 1280px and 390px for all 4 rotating headlines (plus the rotator), with Inter, DejaVu Sans and Noto Sans: descenders fully visible, no overlap, no jump between rotations. Also checked the /news/ XL headline, the /what-can-bots-do/ h1 and a use-case h1.

## 2026-10-23 (5:10 PM CT) — SEO pass: internal links, AI-agent explainer, pricing FAQ, new beginner build guide
- NEW page /how-to-build-an-ai-agent-without-coding/ (HowTo + FAQPage + BreadcrumbList). It has 7 steps, uses the Morning Inbox Briefing as a worked example (spec, tools, instructions, safety, and a cost line computed from data/ai-pricing.json with a `?bot=` calculator link), a table of all 12 blueprints, "agent app vs no-code automation", 5 safety rules and an FAQ. Tool facts come from data/tools.json (official URLs). No time-saved claims. I dropped "in an afternoon" from the requested title, in line with the 12:28 PM rule against unsourced time promises. Linked from the footer (every page), homepage, /what-can-bots-do/, /blueprints/ (index head and every blueprint's setup box), /ai-agent-examples/ and every use case's "New to this?" line. Also added to the sitemap (automatic), llms.txt "Start here" and llms-full.txt.
- /what-can-bots-do/ (URL kept): new H1 "What is an AI agent? (in simple terms)", title "What is an AI agent? Simple terms, vs. chatbots". New "What is an AI agent?" H2 section. The chatbot section is now "AI agent vs. chatbot: what's the difference?" (#ai-agent-vs-chatbot). Added "More everyday jobs to try" (17 under-linked use cases in 4 groups) and a 6-question FAQ. Schema: BreadcrumbList + Article (datePublished 2026-10-20, dateModified build date) + FAQPage. Nav and footer label: "What is an AI agent?". Its FAQ is also in llms-full.txt.
- /ai-pricing/: new "Questions about AI API prices" FAQ (7 Q&As) + FAQPage schema. Every number is computed from data/ai-pricing.json (cheapest model, cached-input example, batch providers, example monthly cost, checked date). No new figures. Also in llms-full.txt.
- /blueprints/ index: every card has a "Real people using this" list from blueprints[].related (CSS: .bp-card.has-real / .bp-real).
- Use-case pages: a new cross-category "Related" block (3 picks, scored on shared tags/tools/words, ties go to less-linked pages). A new "What this costs to run" box links the blueprint's #cost and `/run-your-bots-for-less/?bot=<slug>#calculator` where a calculator preset exists, otherwise the generic calculator, plus a tip guide; run-for-less pages skip it. The meta line now reads "Updated <date> · By BotsDoThat", and HowTo schema has dateModified (last_checked or date_added) + Organization author/publisher.
- Homepage explainer teaser: links 6 under-linked use cases + /blueprints/scam-checker/, and a button to the new guide. The under-linked pages (book-an-appointment, email-ghostwriter, homework-help, plan-a-trip, parents' care paperwork, scam-checker) went from 3 linking pages to 5–8.
- data/use-cases.json: shortened the 8 titles that were over 65 characters (the audit's "~10" counted HTML entities). Slugs unchanged. All <title>s are now ≤65 characters.
- Skipped per Nik: OG images, homepage H1. Cloudflare beacon (8a9bedf) still on all pages.
- Checks: build OK (117 indexed pages + 404), validate 0 errors, check_links 0 broken internal, all JSON-LD parses.

## 2026-10-23 (4:40 PM CT) — Cloudflare Web Analytics on every page
- config.json: new `analytics.cloudflare_token` (public beacon token). scripts/build.py emits Cloudflare's beacon `<script defer …beacon.min.js data-cf-beacon=…>` in the <head> of every page made by page(), including 404, only when the token is set (all 118 built HTML files have it).
- No Content-Security-Policy meta exists, so nothing to allow-list. No privacy section exists on /about/ or /disclosure/, so no wording change was made.

## 2026-10-23 (3:30 PM CT) — Branded email header image for the Kit confirmation email
- Added static/img/email-header.png (1200x360, shows at 600x180; ~70 KB), deployed at /assets/img/email-header.png. It shows the radar logo (rendered from favicon.svg with cairosvg), a "BotsDoThat" wordmark in Inter ExtraBold, the line "The BotsDoThat Weekly" in teal, and a teal-to-violet underline on the dark gradient. Generator script: /workspace/tools/email_header.py.

## 2026-10-23 (2:42 PM CT) — Fix: Kit "quarantined" signups now go to Kit's security check
- Bug: Kit's bot protection sometimes answers a form POST with `{"status":"quarantined","url":"https://app.kit.com/forms/guards/…"}`. That page is a reCAPTCHA check, and the subscriber isn't added or emailed until it's passed. Our JS treated this as an error ("That didn't work…"), so no confirmation email was sent. Reproduced in headless Chrome on the live /newsletter/ page.
- Fix (static/app.js): on `quarantined` with an app.kit.com URL, show "One more step…" and send the visitor to Kit's check page. Success and error handling are unchanged.
- A curl test POST (multipart, Accept: application/json) returned `status: success`, so the request format, endpoint and field name were already correct.

## 2026-10-23 (news update, 2:30 PM CT)
- Added 3 items (all Oct 23, notable): Kimi K3.1 Pro from Moonshot (open model with 1M-token context, API $2 / $10 per MTok, weights due by Nov 4; benchmarks are Moonshot's own; source TNW plus the Kimi blog), Cursor computer use (the desktop agent can click and type in other apps; source @cursor_ai on X plus AlphaSignal), and NVIDIA Nemotron 3.5 Bolt E4B 4GB (small free local model for device assistants; source the Hugging Face model card). Added Moonshot, Cursor and NVIDIA to NEWS_CO in scripts/build.py.
- X refresh: re-measured all 36 tracked posts (research/x_news_measure_2026_10_23_pm.json.txt, apply script research/news_x_2026_10_23_pm.py). Top story is still Claude Duet. Trending is now DeepInfer, Kimi K3.1 Pro and Claude auto mode default.
- No major release and no pricing changes from tracked providers (Moonshot isn't in the pricing table). Checked with nothing new: OpenAI API changelog, Gemini API changelog, xAI release notes, Anthropic newsroom, Mistral news, DeepSeek docs, Groq blog. Skipped: MiniMax M3.1 Flash open weights (outside tracked labs, low engagement), Anthropic Mythos 5 incident analysis (safety research), OpenAI storage/training-security engineering posts, Gemini small-business tools (Oct 20, before this window), iFlytek Spark-X2.6, Simular Agent S4 and General Reasoning RLCR (research).
- BACKLOG: added a "News run 2026-10-23 PM" section (Nemotron Bolt for the local-models guide, a Cursor app-testing idea, Moonshot pricing once the weights ship).
- Checks: validate 0 errors; build 116 pages + 404; check_links 0 broken internal.

## 2026-10-23 (2:04 PM CT) — Newsletter signup wired to Kit (double opt-in)
- config.json newsletter: form_action https://app.kit.com/forms/10088120/subscriptions, email_field `email_address`. Also records the provider and the hosted page https://botsdothat.kit.com/e874d57257.
- All 3 signup forms post there as plain HTML forms (no Kit JS): homepage, /newsletter/, and the issue page /newsletter/2026-10-22/. The footer only has links, no form.
- app.js submits with fetch (Accept: application/json) and shows "Almost done. Check your email to confirm your subscription." inline. Kit's error messages appear inline too. If fetch fails, the form falls back to a normal POST. Kit's CORS preflight allows any origin, checked with OPTIONS only; no email was submitted.
- Added a note under each form that a confirmation email is sent, and you're not subscribed until you click the link.
- Kit plan note: when the 14-day Creator trial ends without a card, the account continues on the free plan. It allows up to 10,000 subscribers; sequences and automations are paid-only. Sources: https://kit.com/pricing and https://help.kit.com/en/articles/16627071-the-kit-free-plan

## 2026-10-23 (12:28 PM CT) — Leftover time labels: blueprint setup times relabeled, title time promises removed
- Blueprint `setup_time` (12): "About N minutes (editor's estimate)" changed to "Rough setup time: about N minutes". validate.py now rejects an "editor's estimate" label in blueprint data.
- Use-case titles: dropped the unsourced time promises. Slugs and URLs are unchanged; titles, meta, OG, headings, search index and llms files were rebuilt from data.
  - prepare-for-a-doctor-visit: "Prepare for a doctor's appointment"
  - weekly-meal-plan-and-grocery-list: "Make a weekly meal plan and grocery list"
  - tailor-your-resume-to-a-job: "Tailor your resume and cover letter to a job"
- Run-for-less "token counts are our editor's estimates" note kept as is (Nik's call). It also appears in each blueprint's cost box.

## 2026-10-23 (12:45 PM CT) — Fix: use-case category chips, search and sort didn't update the cards
- Bug (reported by Nik): on /use-cases/, clicking a category chip highlighted it and updated the count ("8 of 82"), but all 82 cards stayed visible.
- Root cause: the JS filter hides cards with the HTML `hidden` attribute, but `.card{display:flex}` in style.css overrode the browser's default `[hidden]{display:none}`, so hidden cards still showed. Filtering logic, data-cat slugs and sort were correct.
- Fix: global `[hidden]{display:none!important}` in style.css (also protects news-page `.nt-grid` and any future component); chip selector scoped to `.chip[data-filter]`; build.py now adds a content hash (`?v=`) to style.css/app.js so returning visitors get fixed assets right away.
- Shipped inside deploy 1dcf067 (12:25 PM CT): the parallel time-saved job's `deploy.sh` (`git add -A`) picked up these edits while they were in progress (main e3dab69).
- Tested in headless Chrome (local + live), 1280px and 320px: all 9 chips × 3 sorts (visible cards = count text = category total, correct order, aria-pressed), search "email"/"calendar"/no-match × every chip, empty message, ?cat=&sort= URL params, news filters incl. back to All. 0 failures, 0 console errors, no horizontal overflow. Live site reproduced the bug before the fix (e.g. run-for-less: 82 visible, expected 8).
- Blueprints, homepage and trending have no client-side filters; news filters were already working.

## 2026-10-23 (12:25 PM CT) — Unsourced "editor's estimate" time-saved lines replaced or removed
- 19 use cases had a time-saved line labeled "by our editor's estimate" with no source (rendered in the FAQ + FAQPage JSON-LD).
- Sourced (5), each phrased as the source states it, linked, checked 2026-10-23:
  - appeal-a-health-insurance-denial: 7 vs 23 min per appeal letter, 7 physicians (ASTRO 2026 abstract, UCLA).
  - clean-up-your-email-inbox: 2 fewer hours/week on email, 7,137 workers at 66 firms (Dillon et al., AER: Insights).
  - reply-to-customer-reviews: 10 min to ~2 min per Google review at Jackson Hewitt (Sprinklr case study, vendor).
  - plan-a-trip-itinerary: nearly 7 hours saved, self-reported (Qlik/Censuswide survey, July 2025).
  - sell-your-stuff-online: listing time down 48% avg in beta (Poshmark via Digital Commerce 360).
- Removed (14): no credible source states a figure for that task. Includes fill-out-a-long-form (the CHItaly 2025 study covers technical MICS forms, which aren't comparable).
- Schema: `time_saved` is optional; when present it must be `{text, source, url (https), checked}`. The FAQ renders it as "How much time can it save?" with a source link.
- validate.py: rejects string or unsourced time_saved, any "editor's estimate" text in use-case data, and an editor label in build.py's time-saved template. Also checks blueprint time_saved.
- Not changed, flagged for Nik: blueprint `setup_time` values "(editor's estimate)" (12) and the run-for-less "token counts are our editor's estimates" note. These are setup and token estimates, not time-saved claims.

## 2026-10-23 (weekly monetization review, 10:10 AM CT)
- No active sponsors or affiliate links; data/sponsors.json is empty and /disclosure/ says so. Live /advertise/ rate card matches the approved Oct 21 pricing.
- No traffic or subscriber data yet: Search Console and Bing verification are still unset in config.json, and there is no analytics. Too early to start outreach or affiliate links; no changes made.

## 2026-10-23 (daily QA run, 7:20 AM CT)
- **Status:** live and healthy. https://botsdothat.com/ returned 200 on every page checked: home, /use-cases/ and 3 guides, /blueprints/ and 2 blueprints, /news/, /ai-pricing/, /run-your-bots-for-less/ (with ?bot= prefill), /trending/, /newsletter/ and the Oct 22 issue, /advertise/, robots.txt, sitemap.xml, feed.xml, /news/feed.xml, llms.txt, /assets/app.js, /assets/style.css and /assets/search-index.json. /nope-xyz-404/ returns the 404 page. TLS cert CN=botsdothat.com is valid until Jan 20, 2027. https://www.botsdothat.com/ 301s to the apex.
- **Checks:**
  - validate: 0 errors. build: OK (115 pages + 404 after today's guide). Internal links: 0 broken (5,762 scanned).
  - External links: 228 unique, 19 not-200 to the HEAD check. Expected bot blocks: claude.ai, help.openai.com, openai.com (403); ftc.gov and consumer.ftc.gov (404 to curl; the FTC job-scams page loads fine through a normal fetch); Android Authority (403). New this run: chatgpt.com/pricing 403 to HEAD. It and these returned 200 to a browser-UA GET: chatgpt.com/pricing, two support.google.com pages, ahrq.gov, news.ycombinator.com (405 to HEAD) and a google.com/search source link (URLError to HEAD). Nothing actually broken.
  - Static checks (all 117 HTML files): every img has alt text and an existing file (69 imgs). Every data-copy button points at an existing id. The search index covers all 81 use cases and 12 blueprints. All JSON-LD blocks parse (309 before the new guide). app.js and all inline JS pass `node --check` (the 2 flags were the calculator's `application/json` data blocks, which parse as JSON). Every page has a width=device-width viewport, and there are no fixed widths over 320px.
  - Headless Chrome (own instance, throwaway temp profile, driven over CDP from Shell; Node 20 needs `--experimental-websocket` for the /workspace/qa scripts):
    - Console: 0 console errors and 0 JS exceptions on 13 live pages at 320px and 1280px. The only network error was the intended 404 test page.
    - Function tests: /use-cases/?q=resignation filters to 1 result, homepage instant search returns results, the Copy button reaches "Copied ✓" (also on the new guide), and the calculator renders with the ?bot= prefill.
    - Overflow: a full 320px scan of all 115 pages, run locally, flagged only the homepage hero radar art, which is clipped on purpose (page scrollWidth stays 320).
- **Bugs fixed:** none found.
- **Improvement for visitors:** new guide **Add calendar events and reminders just by asking your bot** (https://botsdothat.com/use-cases/add-events-and-reminders-by-asking-your-bot/, family category, Easy).
  - What it covers: pick Grok Bot (phone Calendar/Reminders/Contacts, rolling out Oct 22) or Gemini (Google Calendar + Google Tasks), allow only the apps you need, ask in plain words or paste a text, read back what it added, and use Undo. Includes the Gemini Maps saved places + Calendar tip. Copy-paste prompt included.
  - Watch-outs, each sourced: per-app Allow buttons (Digital Trends, TeslaNorth); Gemini can hallucinate, default calendar, guest emails can't be undone (Gemini Apps Help, calendar events); Gemini can bulk-change Google Tasks without confirmation (Gemini Apps Help, tasks & workflows); availability on both platforms still unclear (TeslaNorth).
  - Also: a 3-question FAQ, no stats or time-saved estimates, and `popularity: null`. Backlog item marked `[x]`.
- **Deploy commits:** publish 1bb22fa (guide; main beaaca5), then 8a7b15a (this log). GitHub Actions run succeeded. The news routine's staged BACKLOG line went out in the same commit.
- **Not checked:** Reddit (blocked from the box), real-device or Safari/iOS rendering (Chrome emulation only), Lighthouse/performance scores, and the http→https redirect (outbound port 80 is blocked from the box).

## 2026-10-23 (news update, 6:30 AM CT)
- **Added 4 items** (all opened at the source, all Oct 22, all notable): Claude apps switch to auto mode by default next week on Pro/Max/Team (Anthropic, @claudeai); Grok Bot can use the phone's Calendar, Reminders, Contacts and more (Digital Trends + TeslaNorth, @bot); Grok Bot signs in with 1Password without seeing passwords (1Password partner page + 1Password for Agents blog, @bot); Gemini Personal Intelligence now uses Google Maps saved places with Calendar (9to5Google, @GeminiApp).
- **X refresh:** re-measured all 33 tracked posts (get_posts_by_ids, 2026-10-23 AM; raw response kept locally in research/). Top story is still Claude Duet; trending is now Claude auto mode, DeepSeek DeepInfer and Grok Bot phone apps.
- No price changes, so the AI pricing table is unchanged. No major releases this run. Skipped: Claude on Google Cloud GA (enterprise), Anthropic formal-verification research post, Google Gemini API CLI / Agent Compute Engine (developer previews), MiniMax M3.1-Flash and iFlytek Spark X2.6 (outside tracked labs), Arena rumors about Kimi K3.1 / Qwen 4 (unconfirmed).
- BACKLOG: added a phone calendar-and-reminders bot guide idea.
- Checks: validate 0 errors, build 114 pages + 404, 0 broken internal links.

## 2026-10-22 (news update, 2:30 PM CT)
- **Added 4 items** (all opened at the source): Anthropic donates the Agent Skills standard to the Agentic AI Foundation (Oct 22, notable, no official X post found so no `x` block); OpenAI Decisions API generally available (Oct 22, minor, @OpenAIDevs); Canva Craft, Canva's first image model (Oct 22, notable, TechCrunch + @canva); Gemini Personal Intelligence on Android Auto (Oct 20, notable, Google blog + @Google). New company `Canva` added to `NEWS_CO` in build.py.
- **X refresh:** re-measured all 29 tracked posts (get_posts_by_ids, 2026-10-22 PM; raw response kept locally in research/). Top story is still Claude Duet; trending is DeepSeek DeepInfer, the PHP-flaws item and DeepSeek V4.1 Flash.
- No price changes from these items, so the AI pricing table is unchanged. No major releases this run. Skipped: xAI partner network (enterprise-only), Hugging Face Carbon-X DNA model (research), Mistral/NVIDIA engineering tie-up (no consumer impact yet).
- BACKLOG: added a hands-free car assistant guide idea.
- Checks: validate 0 errors, build 114 pages + 404, 0 broken internal links.

## 2026-10-22 (weekly newsletter routine, 9:10 AM CT) — BotsDoThat Weekly #1 published on the web
- **New:** newsletter web archive. `data/newsletter.json` holds issues; build.py renders `/newsletter/` (signup + past issues), one page per issue at `/newsletter/<date>/` (Article + Breadcrumb JSON-LD, in the sitemap) and `/newsletter/feed.xml`. Item outcomes, prompts and sources are pulled from data/use-cases.json, so they stay in sync with the guides. Empty `sponsor` renders a house ad pointing to /advertise/.
- **Issue #1 (Oct 22): "4 jobs you can hand to an AI this week":** research a used car from its listing link, line up contractors for a home project, send a long video or thread to your bot, set AI spend limits and alerts. New on the site: Fill out a job application faster. Watch-out: Meta paused Muse chat sharing (The Verge). Sponsor: none booked, house ad.
- **Not emailed.** No email provider is wired yet (`config.newsletter.form_action` is empty, signup form still disabled) and Nik hasn't approved sending. `sent_on` stays null.
- /newsletter/ lead copy now matches the routine's format (3 to 5 jobs with prompts, one new guide, one thing that went wrong).

## 2026-10-22 (daily QA run, 7:20 AM CT)
- **Status:** live and healthy. https://botsdothat.com/ returned 200 on every page checked: home, /use-cases/ and 3 guides, /blueprints/ and 2 blueprints, /news/, /ai-pricing/, /run-your-bots-for-less/ (with ?bot= prefill), /trending/, /advertise/, robots.txt, sitemap.xml, feed.xml, app.js and the search index. /nope-xyz/ returns the 404 page. TLS cert CN=botsdothat.com is valid until Jan 20, 2027. https://www.botsdothat.com/ and the old github.io deep link (/agents-on-radar/news/) both 301 to botsdothat.com. Outbound port 80 is blocked from the box, so the http→https redirect was confirmed through a normal web fetch instead.
- **Checks:**
  - validate: 0 errors, 0 warnings. build: OK. Internal links: 0 broken (5,539 scanned).
  - External links: 203 unique. The not-200 results were the expected bot blocks: claude.ai, help.openai.com and openai.com (403); the two ftc.gov pages (404 to curl), which load fine through a normal fetch; and Android Authority (403 Cloudflare challenge), which also loads fine through a normal fetch. These four gave errors to the HEAD check but returned 200 to a browser-UA GET: gemini.google/subscriptions, news.ycombinator.com (405 to HEAD), two support.google.com pages and ahrq.gov.
  - Static checks (all 113 HTML files): every img has alt text and an existing file (69 imgs). Every data-copy button points at an existing id. The search index covers all 78 use cases and 12 blueprints. All 298 JSON-LD blocks parse. app.js and the inline scripts pass `node --check`. Every page has a width=device-width viewport. There are no inline or CSS fixed widths over 320px.
  - Headless Chrome (already installed, driven over CDP from Shell):
    - Console: 0 console errors and 0 JS exceptions on 13 live pages at 320px and 1280px.
    - Function tests: /use-cases/?q=resignation filters to 1 result, homepage instant search returns results, the Copy button reaches "Copied ✓", and the calculator renders with the ?bot= prefill.
    - Overflow: a full 320px scan of all 112 pages, run locally, found the bug below. After the fix, the only flag left was the homepage hero radar art, which is clipped on purpose (page scrollWidth stays 320).
- **Bugs fixed:**
  - Horizontal overflow at 320px on blueprint pages: job-match-scout was 389px wide and receipt-matcher 327px, so text was cut off on the right because body has overflow-x:hidden.
    - Cause: `.uc-grid` items kept `min-width:auto`, so the wide "What this costs to run" table and a long email address in a step forced the column wider than the screen.
    - Fix in static/style.css: `.uc-grid` now uses `grid-template-columns:minmax(0,1fr)` and `.uc-grid>*{min-width:0;overflow-wrap:anywhere}`. The table now scrolls inside its `.table-wrap` as intended.
    - Deployed and verified live: both pages are 320px wide and the CSS is served.
- **Improvement for visitors:** new guide **Fill out a job application faster with an agent** (https://botsdothat.com/use-cases/fill-out-a-job-application-faster/, work category).
  - What it covers: write a fact sheet once, have a browser agent fill in the employer's careers page, sign in yourself, have the agent list anything it can't answer instead of guessing, and stop before Submit. Copy-paste prompt included.
  - Watch-outs, each sourced:
    - OpenAI Help "Using cloud browser in ChatGPT": secure sign-in form, confirmation before consequential actions, some sites block the agent, check results.
    - FTC "Job Scams": honest employers never ask you to pay to get a job, plus the fake-check scam.
    - LinkedIn User Agreement §8.2: bans bots and unauthorized automated methods, so apply on the employer's own site.
  - Also: a 3-question FAQ, no stats and no time-saved estimate, and `popularity: null`.
  - Cross-linked from the Job Match Scout blueprint. Backlog item marked `[x]`.
- **Deploy commits:** publish b854687 (guide), then 0b02d66 (overflow fix). Both GitHub Actions runs succeeded. The news routine deployed 1411bd7 between them, with no conflict.
- **Not checked:** Reddit (blocked from the box), real-device or Safari/iOS rendering (Chrome emulation only), and Lighthouse/performance scores.

## 2026-10-22 (news update, 7:10 AM CT)
- Added 2 verified items: **Recursive releases Flint**, a free laptop-sized coding model (Oct 21, TechCrunch; notable; new company "Recursive" added to `NEWS_CO` in build.py) and **Meta pauses Muse chat sharing** after 6,800+ share links were found in public web records (Oct 20, The Verge + Ars Technica; notable; no credible high-engagement X post, so no `x` block).
- X numbers re-measured 2026-10-22 for 13 recent posts (raw in research/x_news_measure_2026_10_22_am.json.txt, applied by research/news_x_2026_10_22.py). @RichardSocher Flint 7,127 likes / 759 reposts / 2,836,719 views; @claudeai Duet 48,646 / 3,710 / 7,089,059.
- Google Cloud item now uses @OpenAI's own announcement (4,242 likes / 329 reposts / 368,443 views) instead of @googlecloud, since it is the most-engaged official post.
- Checked with nothing new to add: OpenAI API changelog (Oct 21 service-tier setting is admin-only), Gemini API changelog, xAI release notes, Anthropic newsroom. Skipped smaller or unverified items (Mercury 3, Nemotron 3.5 Super VL, Hugging Face Carbon-X, an aggregator calling July's Kimi K3 new). No price-table changes.
- BACKLOG: logged a laptop coding-helper guide idea and a share-link watch-out.

## 2026-10-21 (11:40 PM CT) — Live on https://botsdothat.com/
- **Domain and DNS:** Nik bought botsdothat.com on Cloudflare. Records are DNS-only: 4 A and 4 AAAA records to GitHub Pages, www as a CNAME to nik-schultz.github.io, and the GitHub challenge TXT. The domain is verified on his GitHub account.
- **Cutover:** `scripts/domain_cutover.sh apply` set the Pages custom domain, set `cname` and `base_url=https://botsdothat.com/`, and deployed with deploy.sh. The certificate was already approved (Let's Encrypt, botsdothat.com + www, expires 2027-01-19), so `https` turned on Enforce HTTPS right away.
- **Verified:**
  - https://botsdothat.com/ returns 200.
  - http (apex and www) returns 301 to https://botsdothat.com/.
  - https://www.botsdothat.com/ redirects to the apex and returns 200.
  - Old github.io URLs (including deep links like /agents-on-radar/advertise/) redirect to the same path on botsdothat.com and return 200.
  - /robots.txt and /sitemap.xml are served at the root, with sitemap URLs on the new domain.
  - Canonical, og:url, og:image, JSON-LD, RSS and llms.txt all use https://botsdothat.com/.
- **Docs:** launch-draft links now point to botsdothat.com, and README, PLAN and the cutover runbook show the live domain.

## 2026-10-21 (11:30 PM CT) — Rebrand to BotsDoThat ("There's a bot for that. Here's how.")
- Nik picked **BotsDoThat**. botsdothat.com was unregistered at 11:13 PM CT; Nik is buying it himself at IONOS. We bought nothing.
- **Config:**
  - `site_name` is now BotsDoThat.
  - New tagline: "There's a bot for that. Here's how."
  - The old tagline is kept as `subtagline`.
- **Wordmark:** the header and footer logo read "BotsDoThat", with "Do" in the cyan-to-violet accent. The spinning radar dot and all radar art stay.
- **Tagline placement:**
  - under the live-feed eyebrow on the homepage (the 4 rotating headlines are unchanged);
  - in the footer, the homepage `<title>`, llms.txt and llms-full.txt;
  - in the og image ("There's a bot for that. Here's how: …");
  - in the JSON-LD Organization `slogan`. WebSite JSON-LD gets `alternateName` "Bots Do That" and a publisher.
- **Picked up the new name automatically:** titles, og:site_name, RSS titles, About, Advertise and Disclosure copy.
- **Newsletter renamed** from "the weekly radar" to "The BotsDoThat Weekly":
  - the nav button now reads "Get the weekly email";
  - the Advertise newsletter-tier copy is updated to match.
- **Docs updated:** README, PLAN, ops/launch_drafts.md (name, Product Hunt tagline, a note to swap URLs after cutover) and the affiliate research title.
- **Domain not switched yet:** `cname` is still empty and `base_url` is still https://nik-schultz.github.io/agents-on-radar/.
- **Cutover prepared:**
  - ops/domain_cutover.md: IONOS DNS records checked against GitHub's docs, plus domain verification steps and a checklist.
  - scripts/domain_cutover.sh with `check`, `apply`, `https` and `rollback` (Pages custom domain and Enforce HTTPS via gh api, config switch, deploy.sh).
  - A dry-run build on botsdothat.com gave 0 broken links, with robots.txt and the sitemap at the root.
- Committed the pending .gitignore line, which keeps research/domain_candidates.md private.

## 2026-10-21 (10:45 PM CT) — Sponsor launch prices published (approved by Nik)
- Nik approved research/sponsor_pricing.md exactly as proposed. The file is marked approved, dated Oct 21, 2026.
- /advertise/ now shows the prices:
  - newsletter slot: first 2 issues free, then $50 per issue until 1,000 subscribers, then $25 per 1,000 subscribers ($50 minimum);
  - featured tool listing: $49/month, first month free for the first 3 sponsors;
  - Run-for-less tile: $99/month, one sponsor at a time;
  - bundle of all three: $149/month.
- The page says these are launch rates that may change once traffic is measured. The honest audience wording is unchanged. The contact button ("Contact us to book a spot") still opens GitHub Issues, because no private email is set.

## 2026-10-21 (late night) — Monetization groundwork: Advertise, disclosure, paid labels, Search Console prep
- **New /advertise/ page.** Audience is described honestly ("New and growing", live since Oct 21, no visitor numbers until measured), with real content counts. It explains what we will measure: Search Console/Bing impressions and clicks, sponsor UTM clicks, newsletter stats once it sends.
  - Three options: newsletter sponsor slot, featured tool listing on matching blueprints and guides, and a sponsored tile in the homepage Run-for-less band.
  - Rules and an FAQ (with FAQPage schema). No prices: "Contact us for launch pricing" goes to `contact_email`, or to GitHub issues while that's empty.
  - /sponsor/ is now a noindex redirect to /advertise/.
- **New /disclosure/ page.** Its "Right now" line is computed from data/sponsors.json, so today it says there are no sponsors and no affiliate links.
- **Reusable labels in build.py:** `paid_label("sponsored"|"affiliate")` and `aff_link(url, text)` (rel="sponsored", labeled, links to /disclosure/). The existing sponsored slot uses the label.
- **New sponsor slots in data/sponsors.json:** `featured_tool` (on blueprints and use cases by slug or category) and `run_for_less_tile` (homepage band). Both render nothing while empty. They were tested with a dummy entry, then reverted.
- **Footer:** Advertise plus "Affiliate & sponsor disclosure". About and llms.txt link to both.
- **Search Console and Bing prep:** config.json `verification.google` and `verification.bing`. When set, every page outputs `google-site-verification` / `msvalidate.01` meta tags. validate.py rejects a pasted whole tag. Tested with dummy values, then reverted to empty.
- **Private research and drafts.** research/affiliate_programs.md is in the repo. research/sponsor_pricing.md (proposed prices for Nik to approve) and ops/launch_drafts.md (X, Reddit, Show HN and Product Hunt drafts) are gitignored, so they stay off the public repo.
- **Nothing was applied for, signed up for, posted or emailed.**

## 2026-10-21 (night) — "Run your bots for less" is now the #2 feature, plus a bot cost calculator
- Homepage: a new band right after Trending, headed "Same bot. A fraction of the bill." It has 4 tip tiles linking to guides: up to 100× cheaper with a small model (OpenAI gpt-6-luna $0.10/$0.50 vs gpt-6-astra $10/$50), 50% off with batch (Anthropic, Google, Mistral, OpenAI), cached reads at 0.1× (Anthropic), and $0 to test on Google's free tier. It also has a live cheapest-vs-top-model table per provider (from data/ai-pricing.json, checked Oct 21, 2026), a mini calculator and buttons to the hub.
- "What will my bot cost?" calculator on /run-your-bots-for-less/#calculator, in vanilla JS (app.js), server-rendered so it works without JS.
  - Inputs: a blueprint preset or your own runs (per day, weekday, week or month), a size of each run or exact tokens in and out, what the bot needs (small, mid or flagship), a batch toggle and a model picker.
  - Results: the cheapest option that fits, the priciest fit, and every model side by side.
  - Assumptions are stated on the page. Prices are the official table only. Not included: caching, tools, voice, taxes, free tiers and plans.
  - URL prefill works: ?bot=<slug>, n, unit, in, out, tier, batch=1.
- Cross-links:
  - Nav "Run for less" is a green pill with a dot.
  - Each blueprint's "What this costs to run" has a button to the calculator, prefilled.
  - The 8 run-for-less guide pages get a calculator callout.
  - Pricing news tiles on /news/ get "What this means for your bill →".
  - /ai-pricing/ links to the calculator.
- SEO:
  - Hub title is "How to reduce AI API costs: AI agent cost calculator", with new meta.
  - A 4-question FAQ, where every number is computed from the price data, with FAQPage and WebApplication JSON-LD.
  - /ai-pricing/ title is "Cheapest LLM API? AI API prices compared, with sources".
  - llms.txt has a calculator line. llms-full.txt has the formula and worked monthly examples for each preset.
- Checked at 320px with an iframe probe (no overflow). JS probe: prefill from the URL and the batch maths are correct (web page watcher, mid, batch: Groq gpt-oss-120b $0.04 vs Claude Fable 5.1 $1.27/month).
- Previews: previews/home-run-for-less.png, previews/calculator-desktop.png, previews/calculator-mobile.png.

## 2026-10-21 (evening) — LAUNCH on GitHub Pages (approved by Nik)
- Live: https://nik-schultz.github.io/agents-on-radar/ · public repo: https://github.com/nik-schultz/agents-on-radar. Pages source: GitHub Actions.
- Kept private (gitignored, untracked on main, never in the public repo): `art/incoming/*.png` (10 raw art PNGs, about 7 MB; the site uses the WebP versions in static/img), raw X API dumps (`research/*.json.txt`, `research/x_posts_full.json`), logs, .env and key files, `previews/`. A secret scan of tracked files found no tokens or keys.
- Public history is a fresh squashed `publish` branch (one commit per deploy, same tree as main) pushed to origin/main. Local main keeps its full history, which still has the PNGs in old commits, and is never pushed.
- Subpath support: `base_url` = https://nik-schultz.github.io/agents-on-radar/. Build derives origin + base path from it, so links, assets, canonicals, sitemap, RSS, llms.txt and og URLs all carry /agents-on-radar. check_links.py now checks own-domain absolute URLs and flags root links missing the base path.
- Contact links pointed to hello@agentsonradar.com, a domain we don't own. They now go to GitHub issues (`contact_url`) until a real email is set.
- Workflow now re-runs validate + check_links on the committed, locally built `site/` and publishes it unchanged (no Pillow needed in CI). New `scripts/deploy.sh "msg"` = validate → build → link check → commit → squash onto publish → push. README/PLAN updated; routine deploys approved.
- Verified live: homepage, /news/, /ai-pricing/, a guide page, /run-your-bots-for-less/, sitemap.xml, robots.txt, llms.txt, llms-full.txt, both RSS feeds, CSS, JS, og.png, WebP art and search-index.json all return 200. A crawl of every sitemap URL and every internal href/src found 123 URLs, 0 not 200. The styled 404 page works. Live screenshots render with CSS and art.

## 2026-10-21 (news update, 3:00 PM CT)
- 3 verified items added (30 total), all dated Oct 21: Claude Duet research preview (Anthropic, agent launch, major; claude.com/blog/claude-duet, plus The Verge and 9to5Mac), OpenAI Patch the Planet PHP flaws (industry, notable; OpenAI, PHP Foundation, BleepingComputer), and Claude Security continuous scanning (feature, minor; Enterprise beta).
- X numbers measured 2026-10-21 with get_posts_by_ids (raw in research/x_news_measure_2026_10_21_pm.json.txt): @claudeai Duet 12,097 likes / 800 reposts / 548,899 views; @OpenAI PHP 12,260 / 2,489 / 3,535,793; @claudeai Security 4,666 / 219 / 252,894.
- Top story is now Claude Duet. Skipped: Gemini 4 Carbon (partner early access only, no official launch), MiniMax M3.1 Flash and other smaller labs (outside the tracked companies), Anthropic's Public Benefit Report and Long-Term Benefit Trust appointment (not about bots).
- No price changes (Duet is included in Pro/Max), so ai-pricing.json is untouched. Two candidate ideas logged in BACKLOG.md.
- Checks: validate 0 errors; build 109 pages + 404; check_links 5,155 links, 0 broken internal. Not deployed (site still has no host), so nothing was redeployed.

## 2026-10-21 (later) — /news/ redesign: bento tiles, real X popularity, top story + trending
- New popularity signal. X engagement was measured on 2026-10-21 through the X API: `search_posts_all` to find posts, then `get_posts_by_ids` to re-measure (raw response in `research/x_news_measure_2026_10_21.json.txt`). 22 of 27 items have numbers. 21 come from the official company or founder post. Grok Voice 3.0 uses the most-engaged credible post about it (@ArtificialAnlys). No post was found for Claude Sonnet 5.5, the Agents API browser update, idle-sandbox billing, Gemini Skills or the Spark Task button, so those 5 have no number.
- Heat = (likes + 2 × reposts) ÷ weeks since posted, the same formula as use-case trending. New `impact` field (major / notable / minor), labelled as importance, not popularity. New `company` field for colour and monogram.
- Top story = the hottest `major` item of the last 14 days: GPT-6 for everyone (Oct 7; 23,952 likes / 1,898 reposts). Trending: DeepSeek DeepInfer open-source (Oct 20; 39,630 / 4,507), DeepSeek V4.1-Flash-1017 (Oct 17; 36,986 / 4,123), Claude Dashboards & Motion (Oct 8; 60,507 / 4,599).
- 4 verified items added (27 total): OpenAI dots (Sep 29, agent launch), Claude for Google Workspace (Oct 6), Claude Dashboards & Motion (Oct 8), DeepSeek DeepInfer (Oct 20). The Groq item now covers the Muse Spark Open release itself (Meta source, with Groq as an extra source).
- /news/ is now a bento layout. It has a Top story mega-tile with radar art, then 3 large Trending tiles with a 🔥 badge and real "39.6K likes on X" numbers. Below that are This week / Earlier tile grids, where major items span 2 columns. Each tile has a company monogram and accent colour, a category chip, the date and a one-line "For you". Filter chips: All / Trending (sorted by heat) / Model releases / Agent launches / Pricing / Features. The chips need JS; without it the bento still shows. Entry and hover animations are off under reduced motion. Works at 320px.
- The homepage "Latest in AI" strip is now a top story tile plus 4 small tiles (3 trending + newest).
- Validator now checks impact, company, and the x fields (posted_at, @author, kind, integer views). README routine now covers capturing X engagement. Fixed a pre-existing 320px overflow in the homepage newsletter box. The llms.txt price-table line now lists all 8 providers.
- Checks: validate 0 errors; internal links 0 broken (5,047 scanned). New sources return 200, except openai.com / help.openai.com / investing.com, which return 403 to scripts (bot blocking).
- Previews: previews/news-desktop.png, previews/news-top.png, previews/news-mobile.png, previews/home-news-strip.png.

## 2026-10-21 — Rotating headlines + "Latest in AI" news feed
- Hero headline now cycles through 4 headlines (the original "What AI agents / are doing / for real people" plus 3 alternates). It's pure CSS: all four sit in one grid cell, so there is no layout jump. The cycle runs 28s, 7s per headline, with fade + slide + blur using the site's cubic-bezier easing. The subhead is synced to each headline. Only version (a) is a real H1; the alternates are aria-hidden. With prefers-reduced-motion, only (a) shows. Checked at 3 lines and equal height in every state on desktop (1440) and mobile (390).
- New `data/news.json`: 23 verified items from 2026-09-21 to 2026-10-21 (14 model release, 4 pricing, 3 feature, 1 agent launch, 1 industry). Each item links to an official post or a reputable outlet. One item has X numbers (Grok Bot Team Bots: 6,404 likes / 574 reposts, measured 2026-10-21).
- The homepage has a "Latest in AI" rail (newest 8), placed after the stats. New `/news/` page with ItemList + NewsArticle schema, `/news/feed.xml` RSS, nav + footer links, sitemap, llms.txt / llms-full.txt sections.
- Price-moving news is reflected in `data/ai-pricing.json`: Meta Muse Wonder API, DeepSeek V4.1-Flash + V4-Pro (with the off-peak discount), OpenAI 12-hour prompt caching, Mistral Voxtral 3 voice-agent API. The table now covers 8 API providers.
- Validator: news items need an id, a valid date, a category from the list, a headline, an explainer, and an https source. X blocks need real integers + measured_at. It warns if the newest item is more than 3 days old. README documents the daily news routine.
- Checks: validate 0 errors; internal links 0 broken. External links: not-200 results only from bot-blocked sites (openai.com 403, Android Authority 403) and older FTC/HN links that were already in the report.
- Previews: previews/home-top.png, previews/home-mobile-top.png, previews/news-desktop.png.

## 2026-10-21 (refocus on agentic bots + "Run your bots for less", 9:14–9:35 AM CT)
Asked by Nik: focus the site on agentic bots, keep the design, animation, art and layout exactly as they are, and make the only money angle spending less ON AI services. Not deployed.

Archived (moved to `data/archive/`, not deleted): 11 everyday money-saving guides (contest-a-traffic-ticket, ask-for-a-lower-bill, dispute-a-credit-report-error, get-a-refund-on-an-accidental-charge, deal-hunting-that-knows-what-you-own, find-money-leaking-from-your-inbox, track-prices-across-stores-with-universal-cart, hidden-subscription-fee-finder, replace-a-paid-app-with-a-shortcut, question-a-medical-bill, cancel-a-subscription), the Money category and the bill-and-subscription-watchdog blueprint. The hospital-bill backlog guide was stopped, and the other money items in BACKLOG.md are marked dropped.
Reframed (agentic, no savings angle): cancel-a-subscription-by-phone → `make-a-customer-service-call`; mail-to-bill-pay-with-anomaly-alerts → `sort-scanned-paper-mail-with-alerts`; deal-desk-inbox-watcher → `time-sensitive-inbox-watcher`; plus the web-page watcher, airline-change alerts, single-use card, delayed-flight rebooking, trip, side-hustle and complaint guides. Blueprint price-drop-watcher → `web-page-watcher`. Travel Day Guardian lost its refund wording.
Added: 10 sourced agentic guides (phone booking, newsletter report, prescription-ready alert, used-car research, contractors, web forms, roadside help abroad, voice hand-off while driving, team of agents, shared Apple account) and the `phone-call-bot` blueprint.
New "Run your bots for less" section, in the old Money slot with its art (`cat-money`), so the 8-tile bento is unchanged:
- 8 guides (model routing, free tiers, plan vs pay-per-use, caching + batch, local/open models, schedules/on-demand, short prompts, spend limits), sourced from official docs plus one X post.
- `/run-your-bots-for-less/` hub and `/ai-pricing/` table, built from `data/ai-pricing.json`: 15 API rows across 6 providers (OpenAI, Anthropic, Google, xAI, Groq, Mistral) plus 7 plan rows. Each row has its official source and was checked 2026-10-21. Left out because they couldn't be verified: ChatGPT Go/Plus/Pro, Google AI plans in USD, SuperGrok.
- Every blueprint now has a "What this costs to run" note, calculated from the table using stated token assumptions (blueprint `cost` field). The phone bot gets a per-minute voice estimate.
- `validate.py` now checks the price file and warns if it is more than 7 days old. The weekly refresh is documented in the README.
- Added to the nav, the footer, the sitemap, llms.txt and llms-full.txt.
Copy: new homepage headline "What AI agents [are doing] for real people." (same rotator animation, now with plain verbs), with the lead "And build your own…". Also new title, meta description, tagline and description, search placeholder, explainer, hub FAQ and og.png text. Broken explainer links to archived guides were fixed.
Checks: validate 75 use cases / 12 blueprints / 0 errors. Build 106 indexed pages + 404. Internal links 4,717 scanned / 0 broken. External links 117 OK / 10 not-200; these are the same bot-blocked or known pages as earlier, and none are from the new pricing sources.
Previews: `previews/home-top.png` and `previews/home-mobile-top.png`, taken with headless Chrome plus `--use-gl=swiftshader --enable-unsafe-swiftshader`. Without those flags the masked hero radar art doesn't render.

## 2026-10-21 (daily QA run, 7:00 AM CT)
Status: site is still **not deployed** (no GitHub login on the box, no domain), so QA ran against the local build in `site/` and nothing was redeployed.

Checks
- validate: 68 use cases, 12 blueprints, 0 errors. Build: 97 indexed pages + 404.
- Internal links: 3,987 scanned, 0 broken. All images on pages exist on disk and every `<img>` has alt text. Every copy button points at an element that exists. The search index covers every guide and blueprint.
- Outbound links (119): all reachable. Three FTC pages return 404/403 to curl from the box (Akamai bot block) but load fine through a normal fetch; claude.ai, help.openai.com and openai.com return bot-check 403s to scripts, and the OpenAI dots page loads fine through a normal fetch.
- JavaScript passes a syntax check. Console errors and real-device rendering were not checked in a browser this run (static review only).

Bugs fixed: none found.

Improvement for visitors
- New guide from the backlog: `write-a-letter-of-recommendation` (work). Plain steps, a fill-in prompt that tells the AI not to invent achievements, watch-outs about only signing what's true and keeping private details out of the chat, and two FAQ answers. No stats or time-saved estimates.

## 2026-10-20 (weekly SEO and AI-chatbot run, 9:06 AM CT)
Status: site is still **not deployed** (no GitHub login on the box, no domain), so nothing could be redeployed, there is no Search Console or analytics data, and no AI assistant can cite the site yet. All changes are in the local build in `site/` and ship with the first deploy.

Changes
- Titles: the " · Agents on Radar" suffix is now dropped when it would push a `<title>` past about 62 characters, so Google shows the guide's own words instead of a cut-off brand. 40+ pages were over before.
- Meta descriptions: use-case pages now combine the summary and the result, cut at a word boundary under 155 characters (several were 64 characters, the homepage was 249). Blueprint pages and the blueprints index got the same treatment; homepage uses a new `meta_description` in `config.json`.
- Every use-case page now has a "Questions people ask" section and FAQPage schema (was 20 of 60). Pages without hand-written FAQs get three answers built only from the page's own data: which tools can do it, how hard it is, and the top watch-out. This gives AI assistants short, quotable answers.
- New page `/ai-agent-examples/`: all 62 guides on one page grouped by part of life, answer-first intro, ItemList + FAQPage + breadcrumb schema. Targets autocomplete "ai agents examples" and "ai agent for everyday life/use". Linked from the homepage, the explainer, the footer, llms.txt and the sitemap.
- Two new sourced guides from the backlog: `dispute-a-credit-report-error` (FTC and AnnualCreditReport.com as sources; 30-day investigation, free disputes, weekly free reports) and `write-a-resignation-letter`.
- Research: fresh Google autocomplete pulls added to BACKLOG.md (search suggestions, not volume numbers).

Checks: validate 0 errors, 62 use cases; build 91 indexed pages + 404; check_links 3,724 links, 0 broken internal; all JSON-LD parses. Page weight is small (CSS 32 KB, JS 6 KB, largest image 29 KB), no speed work needed.

## 2026-10-20 (daily QA run, 7:04 AM CT)
Status: site is still **not deployed** (no GitHub login or remote yet, see PLAN.md section 10), so QA ran against the local build in `site/`. Nothing was redeployed.

Checks
- Build: OK, 34 indexed pages + 404.
- Internal links, anchors, assets: 0 broken across 35 HTML pages. Every page has `lang`, a viewport tag and exactly one `h1`. No images on the site yet, so no broken images.
- Outbound links (48): all reachable. ftc.gov (2 links) and help.openai.com (2 links) refuse curl but loaded fine through a normal fetch; claude.ai returns a bot-check 403 to scripts, which is expected.
- JavaScript: `static/app.js` passes a syntax check. Console errors and real-device rendering were not checked in a browser this run (static review only).

Bugs fixed
- Homepage instant search missed obvious matches because it only looked at title, problem and outcome, and didn't strip punctuation. The search box's own example, "insurance denied", returned no results, and so did "vacation", "apartment", "refund", "eBay" and "Gmail". It now uses the same text (including tags and category name) and the same normalization as the all-guides page. The search index gained a `search` field.
- Small phones (320px wide): guide cards had a 290px minimum width inside a 280px content area, which could cause sideways scrolling. Grids now use `min(…, 100%)`, and the newsletter email field no longer forces 200px.
- Homepage search now handles a failed index download gracefully instead of silently doing nothing.

Improvement for visitors
- Homepage search now tells people (and screen readers, via a polite live region) how many guides match, says when only the first 6 are shown, and a no-match message links straight to the all-guides search with their words already filled in.
- Added `BACKLOG.md` with 18 candidate guides taken from the autocomplete research, so future runs have a queue of high-intent topics.

- 2026-10-24: Added SaaSHub verification meta tag (deploy e96cb24); claimed and verified the SaaSHub listing (account botsdothat / hello@botsdothat.com). Listing still pending SaaSHub approval.

## 2026-10-27 (AM news update, 6:30 AM CT)
- News: added Riverside Agents (AI team that preps, edits, clips and posts videos and podcasts, Oct 26) and Ant Group LingGuang 2.0 (proactive personal agent, Oct 26). New companies Riverside and Ant Group added to `NEWS_CO` in build.py. No official X launch post found for either, so no X numbers.
- X: refreshed likes, reposts and views for 23 news items posted since Oct 19 (measured 2026-10-27). GPT-6.1 Terra's @OpenAI post is now 25.2K likes and 4.2M views.
- Checked OpenAI, Anthropic, Google/Gemini, xAI, Mistral and DeepSeek newsrooms and changelogs: nothing new since yesterday afternoon. No price changes, so the AI pricing table is unchanged.
- BACKLOG: logged a Riverside podcast/video use case and a LingGuang-style forgotten-subscription idea.

## 2026-10-27 (PM news update, 2:30 PM CT)
- News: added Google DeepMind Genie 4 (interactive world model, trusted testers only), Liquid AI LFM3 (open-weight 2B-class on-device models) and Microsoft MAI Image 2.7 Preview (image editing, #3 on Arena). All three marked notable. New companies Liquid AI and Microsoft added to `NEWS_CO` in build.py.
- X: recorded official launch-post numbers for all three (measured 2026-10-27). Genie 4's @GoogleDeepMind post had 9.0K likes and 762K views.
- Skipped: Claude "Fable 5.5" chatter (leaks and prediction markets only, no announcement). Checked OpenAI, Anthropic, Google, xAI, Meta, Mistral, DeepSeek and Groq: nothing else new since this morning. No price changes, so the AI pricing table is unchanged; no new everyday use case worth a BACKLOG entry.

## 2026-10-28 (AM news update, 6:30 AM CT)
- News: added Apple's AI assistant and MCP support for Pages, Keynote and Numbers (Oct 27, arrives in November for Creator Studio subscribers), Meta Muse launching in Singapore (Oct 27), OpenAI and Oracle's plan to bring Oracle apps into ChatGPT (Oct 27, Oracle AI Workspace not launched yet), and Anthropic's 40% Claude discount for US governments via GSA (Oct 27, minor). Apple added to `NEWS_CO` in build.py.
- X: Muse Singapore uses @alexandr_wang's post (1.7K likes, 114K views); Apple uses @twid's coverage post (844 likes, 50K views). No credible X post found for the Oracle or GSA items, so no X block. Refreshed numbers for 22 news items posted since Oct 21 (measured 2026-10-28): Genie 4's @GoogleDeepMind post is now 20.3K likes and 2.6M views, LFM3's @liquidai post 7.2K likes and 1.4M views, GPT-6.1 Terra 27.6K likes and 6.2M views.
- Skipped: Grok Bot outbound phone calls (only secondhand reports of a gradual rollout, no official post or doc yet) and the xAI "Grok Bot as a sales teammate" blog post (a how-we-use-it story, not a launch). No public price changes, so the AI pricing table is unchanged.
- BACKLOG: no new entry; the Apple MCP item makes "have your bot update a Numbers sheet or Keynote deck" possible from November, worth revisiting then.

## 2026-10-29 (AM news update, 6:30 AM CT)
- News: added Shopify's Fall '26 Edition agent shopping (shop.md skill for ChatGPT/Claude plus Shop Pay inside Muse, Claude Duet, Grok Bot and Instinct; Oct 28, notable), OpenAI's free API credits for ChatGPT Pro and Business (up to $500 a month; Oct 28, notable, pricing) and Grok API `guidelines` (Oct 28, minor). Shopify added to `NEWS_CO` in build.py.
- X: official posts recorded (measured 2026-10-29): @OpenAIDevs 7.4K likes / 1.4M views, @tobi 757 likes / 107K views, @grok 224 likes / 347K views. Refreshed numbers for 33 news items posted since Oct 21: Gemini 4 Carbon's @sundarpichai post is now 30.7K likes and 5.1M views, Claude for Legal 26.9K likes / 5.6M views, Genie 4 23.5K likes / 3.3M views.
- Skipped: Anthropic's drug-development and AI for Science posts (research programs, not products), Particle-1, Amp macOS Satellites, Rime Prism and Articul8 Bivia (developer or enterprise-only, single-source). No public model price changes, so the AI pricing table is unchanged.
- BACKLOG: logged a Shop Pay / shop.md shopping-agent guide idea.

## 2026-10-29 (daily QA, 7:00 AM CT)
Checks
- Live site: up. Homepage, /news/, /ai-pricing/, /use-cases/ (all guides) and three guide pages all returned 200 before and after the deploy.
- Internal links, anchors, assets: 0 broken (11,197 links scanned across 147 pages + 404); every same-page and cross-page `#anchor` points at a real id; every page has a viewport tag; 9 images, all with alt text, none broken.
- Outbound links (566 unique checked with HEAD, then GET with a browser user agent): no real breakages. All 91 YouTube videos exist (oEmbed 200); Hacker News 503s were rate limiting and all 29 threads load when checked slowly. ftc.gov and consumer.ftc.gov answer 404 to this box for every URL, including their homepages (bot block); web search confirmed 2 of the 4 FTC pages are live (job scams, Air AI settlement); the other 2 fail the same way as the FTC homepage, so treated as a block, not breakage. openai.com, help.openai.com, claude.ai, Product Hunt, Business Wire, investing.com and kit.com return 403/429 to scripts as usual; Retail Dive, RentCafe, NAIC, Digital Commerce 360, Oracle's blog, dev.meta.ai (500 to curl) and meta.com help (400 to curl) all loaded fine with a normal fetch.
- Real browser check (headless Chromium, local build and live site): no horizontal scroll at 320px or 1280px on 9 key pages, no broken images, no JS errors (the only console message locally is the Cloudflare analytics beacon refusing localhost, expected). Copy-prompt button copies the prompt and shows "Copied ✓". All-guides search and `?q=` links work.

Bugs fixed
- Homepage instant search was broken on the live site since Oct 23: the script built the search-index URL by stripping `assets/style.css` off the stylesheet link, but the link has carried a `?v=` cache-buster since e3dab69, so it fetched a garbage URL, got CSS back and showed nothing. Pressing Enter (the all-guides search) still worked. Fixed the pattern in `static/app.js`; verified live that "insurance denied", "shop pay" and "apartment" return results.
- If the search index ever fails to load, the homepage box now says "Quick search didn't load. Press Enter to search all guides." instead of failing silently with an unhandled promise error, and retries on the next keystroke.

Improvement for visitors
- New guide `let-your-ai-shop-for-you-with-shop-pay` (shopping): connect Shopify's Shop skill from shop.md to ChatGPT or Claude, or use Shop Pay inside Muse, Instinct, Claude Duet or Grok Bot, to find, check out and track orders, with you approving every purchase. Sources: Shop Help Center and Shopify's Fall '26 Edition (official), The Verge (Oct 13) and @benjaminsehl's launch post (X; 85 likes, 38.7K views, measured 2026-10-29). Watch-outs come from Shop's own help center (wrong prices possible, agent accepts store return rules for you, disputes may fail once you've approved, what gets shared). Now 107 use cases; X is 70 of 387 source links (18%).
- Added the Shop Help Center (one-time payment credentials at stores without Shop Pay) as a source on `pay-with-a-single-use-virtual-card`. BACKLOG item marked done; `ops/source-mix.md` updated.
- Deploy: 4ffd9c2 (main) / def914a (publish); GitHub Actions run succeeded.

## 2026-10-29 (weekly newsletter routine, 9:00 AM CT) — BotsDoThat Weekly #2
- Web issue live: https://botsdothat.com/newsletter/2026-10-29/ (also on /newsletter/ and /newsletter/feed.xml). Subject: "Let AI shop, plan and sort for you (it asks first)". Preview: "Four jobs to hand to AI this week, each with a prompt to copy, plus how to keep an agent away from files you care about." sent_on null.
- Items (all added Oct 27-29, none from issue #1): `let-your-ai-shop-for-you-with-shop-pay`, `add-an-ai-to-your-friends-group-chat-to-make-plans`, `organize-your-photos-by-asking`, `get-a-text-before-something-needs-doing`. New page: `keep-an-ai-agent-from-deleting-your-files`. Watch-out: `gemini-api-store-by-default`, under a new optional `watch_out_label` ("One setting to check"; default is still "One thing that went wrong"). No time-saved claims or stats.
- Sponsor check (Stripe live acct_1UTrztBgq3cPhA7u, 9:10 AM CT): 4 active Payment Links (featured, runforless, bundle, newsletter). 21 checkout sessions, all `expired` / `unpaid`, all created Oct 23 between 6:16 and 6:42 PM CT (our own checkout tests), and none has custom fields filled in. That includes two $0 newsletter sessions with the FIRST2 discount, both expired. 0 payment intents. No paid newsletter or bundle booking, so the issue uses the house ad to /advertise/. The house ad now shows code FIRST2 (build.py `nl_sponsor` reads `newsletter_promo_code`, so issue #1's web page also shows it).
- Email for Kit: `ops/newsletter/issue-2-email.html` (full), `ops/newsletter/issue-2-email-body.html` (body table only, for Kit's HTML block) and `ops/newsletter/issue-2-meta.txt`, made by the new `scripts/newsletter_email.py <issue number>`. It uses the site's dark palette with the indigo #7c8cff accent, the email-header.png header, table layout and inline CSS, and links carry UTM tags. It also has a web-version link, a footer with hello@botsdothat.com, and a note that Kit adds the unsubscribe link. Nothing was emailed.
- Deploys: web issue main 28d50b1 / publish b8f2f32; email files and changelog main b4e9565 / publish 2ee73ee. GitHub Actions run for b8f2f32 succeeded.
- newsletter issue ready, send approval needed
- The Monday report must ask Grok CEO to approve sending. Send only after both Grok CEO and Nik approve. Kit draft status will be added separately.
- Kit: draft broadcast 26680437 built (Text only template, HTML block, subject + preview set), not sent/tested/scheduled; sender pending confirmation as hello@botsdothat.com.

## 2026-10-30 (SEO agent, Nik approved in chat) — Newsletter #2 emailed
- Kit broadcast 26680437 ("Let AI shop, plan and sort for you (it asks first)") sent to all 4 subscribers from hello@botsdothat.com at 11:47 AM MT. Copies arrived in Gmail's inbox (Updates tab). Issue #1 stays an unsent draft.
- The Kit form "BotsDoThat Weekly signup" (10088120) now redirects after confirmation to https://botsdothat.com/newsletter/2026-10-29/ instead of Kit's default page. Double opt-in is unchanged.
- data/newsletter.json: issue 2 sent_on set to 2026-10-30. Not deployed yet; it goes out with the next deploy.
- Kit is on a Creator free trial (7 of 14 days left as of 10/30), so pick a plan before it ends.

## 2026-11-03 (daily QA, 7:00 AM CT)
- Live site up (/, /news/, /use-cases/, /ai-pricing/ all 200). validate: 115 use cases, 0 errors. check_links: 11,994 links, 0 broken internal. Form inputs and menu button have labels. No bugs found.
- Improvement: `set-ai-spend-limits-and-alerts` watch-out now warns that scheduled bots stop silently when a spend limit is hit, and to alert on the limit itself and check jobs ran (BACKLOG idea from @SRKDAN marked done).

## 2026-11-04 (weekly SEO run, SEO agent)
- New guides (all facts from official docs or named security research; no invented stats or time-saved claims):
  - /is-openclaw-safe/ — CVE-2026-25253 (depthfirst), Kaspersky Securelist malicious-skills findings, Microsoft Security Blog isolation advice, OpenClaw security FAQ; 6 rules; FAQPage + Article JSON-LD.
  - /chatgpt-agent-mode-is-gone/ — verified first: OpenAI Help "ChatGPT agent is no longer available. Use ChatGPT Work…"; ChatGPT Work introduced in release notes July 9, 2026 (paid plans except Free/Go). No retirement date claimed (OpenAI hasn't published one).
  - /switch-openclaw-or-hermes-to-a-cheaper-model/ — commands from OpenClaw docs (/model, openclaw models set, fallbacks, utilityModel) and Hermes docs (hermes model, /model --global/--once); warnings on weaker models + prompt-cache cost. Uses existing LESS_RATIO from our price table.
- Internal links: cost guide, email-safety guide, run-for-less FAQ, /what-can-bots-do/ "Go deeper" line now link the new guides; new guides link to CLAW/SAFE/COST/LESS/pricing and 3 use cases. Added to NEW_GUIDES (llms.txt, search index), llms-full.txt sections, sitemap, share bar and end-of-page newsletter.
- Research notes: r/openclaw beginners repeatedly ask about token cost / model choice (threads 1spm5ux, 1sbgj89, 1r6fc2w) — basis for the cheaper-model guide.
- Checks: validate 120 use cases, 0 errors; check_links 13,224 links, 0 broken internal.

## 2026-11-04 PM news run
- Added 3 notable items: grok-bot-phone-calls (TeslaNorth, Teslarati; @bot 2118043939592942052), ricursive-ripple-65b-preview (ricursive.com, Together AI; @RicursiveAI), anthropic-claude-vault-particles (Anthropic research, Science; @AnthropicAI). New NEWS_CO entry "Ricursive".
- Refreshed X numbers on 70 existing items (raw: research/x_news_measure_2026_11_04_pm.json.txt, local only). Top story still google-gemini-4-carbon (34,094 likes / 2,746 reposts / 6.94M views).
- No pricing change; nothing major. Skipped rumors (OpenAI "Astra/Sol" Friday report, "ChatBLT" tease) and Kimi K3.1 Pro weights (already listed).

## 2026-11-05 AM news run
- Added 1 notable item: chatgpt-images-2-6-gifs (OpenAI Help Center, heise, OpenAI system card; @OpenAI 2118124944928432327).
- Updated kimi-k3-1-pro: weights are now on Hugging Face (Kimi K3.1 Pro License); added the model card as a source.
- Refreshed X numbers on 82 items (raw: research/x_news_measure_2026_11_05_am.json.txt, local only).
- No pricing table change; nothing major. Skipped items already listed (Tencent Hy4, Claude Duet, Mistral Large 4) and non-consumer news (OpenAI infrastructure compact, Linux exploit research, funding/acquisitions).

## 2026-11-05 (daily QA, 7:00 AM CT)
- Live site up (/, /news/, /use-cases/, /ai-pricing/ all 200). validate: 121 use cases, 0 errors. check_links: 13,313 links, 0 broken internal. Spot check at 320px (home, news, use cases, pricing, is-openclaw-safe): no overflow, no broken images, no JS errors. No bugs found.
- Improvement: `stop-your-ai-chats-being-used-for-training` gets a watch-out that share links stay visible to anyone with the link even with training off, so strip personal details first (The Verge on Meta Muse added as a source; BACKLOG item marked done).

## 2026-11-05 (weekly newsletter routine, 9:00 AM CT) — BotsDoThat Weekly #3
- Web issue: https://botsdothat.com/newsletter/2026-11-05/ (also on /newsletter/ and /newsletter/feed.xml). Subject: "Hand AI your shopping list, your raise talk and your day plan". sent_on null.
- Items: `turn-a-photo-of-your-shopping-list-into-a-cart`, `practice-negotiating-your-salary-or-job-offer`, `plan-your-day-from-your-calendar-and-to-do-list`, `understand-your-tax-forms-with-ai-safely`. Improved page: `stop-your-ai-chats-being-used-for-training` (new share-link watch-out). No watch-out news item. No stats or time-saved claims.
- Sponsor check (Stripe live, 10 AM ET): 20 most recent checkout sessions all expired/unpaid with empty custom fields (4 new ones on Nov 1, same pattern as our tests). No paid newsletter or bundle booking, so house ad to /advertise/ with FIRST2.
- Email files: ops/newsletter/issue-3-email.html, issue-3-email-body.html, issue-3-meta.txt (scripts/newsletter_email.py 3). Nothing emailed. Kit draft broadcast still to be built (draft only, from hello@botsdothat.com).
- newsletter issue ready, send approval needed
- The Monday report must ask Grok CEO to approve sending. Send only after both Grok CEO and Nik approve.

## 2026-11-09 (standing site QA, ~9:10 AM AST)
- Live: /, /bot-instructions/, /advertise/, /sponsor-terms/, /sitemap.xml all 200 (~0.1-0.2s). /builder/ is 404 by design (builder lives at /bot-instructions/). Local main tree matches origin/main (includes 9b7ada1 builder).
- check_links: 14,192 links, 0 broken internal. 150 outbound links spot-checked: no hard failures. Homepage and builder assets all 200; viewport meta present; images have alt/dimensions; builder inputs labelled, status regions aria-live. 38 builder tests pass. Console/mobile not testable from this box (static checks only).
- Bugs: none found.
- Improvement: 404 page now offers "Build your bot" and "Browse use cases" next to the home link, instead of only "Back to the live feed".

## 2026-11-09 PM news run
- Added 1 major item: claude-fable-5-2 (Anthropic launch post, pricing page, CNBC, The Verge; @claudeai 2119867114450268322). Fable 5.2 generally available; Mythos 5.2 limited to vetted orgs.
- Added 3 notable items: meta-muse-ember (Meta AI blog; @AIatMeta 2119853591703998787), chatgpt-dots-multiple-computers (ChatGPT Learn; @OpenAIDevs 2119883176726409645), bytedance-seedream-5-5 (ByteDance Seed; @ByteDanceSeed_ 2119720475068920181). New NEWS_CO entry "ByteDance".
- Pricing table: Claude Fable 5.1 row replaced by Claude Fable 5.2 ($8 / $40, cached $0.20, from Anthropic pricing page); added Meta Muse Ember ($0.10 / $0.50, cached $0.004, from Meta's launch post); Anthropic cache note covers Fable 5.2.
- Refreshed X numbers on 92 existing items (raw: research/x_news_measure_2026_11_09_pm.json.txt, local only; apply script research/news_x_2026_11_09_pm.py).
- Skipped: OpenAIDevs "Tomorrow." teaser (no announcement yet), Grok Bot weekly-limit reset (one-off), Automattic Spacefast and Qwen Office 2.0 (not verified from primary sources this run). 2 BACKLOG notes.

## 2026-11-10 AM news run
- Added 3 notable items: meta-muse-smartwatch (MacRumors, The Verge; @Muse 2119919277692383330), google-antigravity-knowledge-work (Antigravity blog + changelog, 9to5Google; @antigravity 2119913586109579283), anthropic-ipo-roadshow (Anthropic; $70-$78/share, ~825M shares, Nasdaq ANT; @AnthropicAI 2120117722230968385).
- Added 1 minor item: openai-control-room (OpenAI; @OpenAI 2119913172039868579).
- Refreshed X numbers on 73 items from the last two weeks (raw: research/x_news_measure_2026_11_10_am.json.txt, local only; apply script research/news_x_2026_11_10_am.py).
- No major release, no pricing table change. Skipped: Claude model-choice guide (guidance, not news), Muse Ember on Google Cloud (already covered), Google Maps Platform in AI Studio (developer-only), MiniMax H3 Image early access, Spacefast and other startup launches (not verified from primary sources). 2 BACKLOG notes.

## 2026-11-10 (standing site QA, ~9:10 AM AST)
- Live: /, /news/, /use-cases/, /ai-pricing/, /bot-instructions/, /sitemap.xml all 200 (0.1-0.4s). validate: 124 use cases, 0 errors. check_links: 14,298 links, 0 broken internal. Console/mobile not testable from this box. No bugs found.
- Improvement: none deployed this run; the BACKLOG candidates (MRI/lab report, land research, bus tickets) need 2+ verified independent sources and the news runs already deployed today. Left for the next trending run.

## 2026-11-10 (weekly SEO + AI-answer pass, ~9:30 AM AST)
- New guide **/how-to-write-instructions-for-an-ai-agent/** (6-part template, 3 copyable examples, where to paste in ChatGPT/Claude/Gemini, "instructions are not a lock", 3-minute test, mistakes; Article+FAQPage+HowTo JSON-LD; sources: OpenAI prompting guide + custom instructions help, Claude projects help, Gemini Gems help). Gap: current results for the query are enterprise/dev docs. Linked from /what-can-bots-do/, build guide "Next step", /blueprints/ lead; in llms.txt, llms-full.txt, search index, sitemap.
- **/openclaw-vs-hermes-agent/** (#2 page by visits) freshened from official docs: OpenClaw Skill Workshop now learns skills by default (undoable, propose mode); Hermes Cloud hosted option; new FAQ "Does OpenClaw learn new skills on its own like Hermes Agent?"; sources oc_workshop + hm_vs.
- **/bot-instructions/**: title "Free AI bot instructions builder: copy-paste templates", sharper description, WebApplication JSON-LD (free, no model call, no storage). Privacy description rewritten.
- seo_title added: stop-your-ai-chats-being-used-for-training, teach-your-bot-to-remember-what-works.
- Pricing: ai-pricing.json re-verified from official pages, all checked_on 2026-11-10. No price changed, none dropped vs Nov 9. Fable 5.2 $8/$40 and Muse Ember $0.10/$0.50 (<=200K) confirmed. Fixed Gemini note: it is gemini-2.5-flash (not 2.5 Flash-Lite) that routes to 3.5 Flash-Lite from Dec 1, 2026. Fixed stale Fable 5.1 $10/$50 in pick-a-smaller-model-for-simple-jobs watch_out. Blueprint models unchanged.
- Cloudflare RUM (real browsers, ChromeHeadless excluded), Nov 3 11:00 to Nov 10 11:00 AST: 121 visits / 133 page views. Top: / 32, /openclaw-vs-hermes-agent/ 16, keep-an-ai-agent-from-deleting-your-files 9, /news/ 8, /trending/ 6, /ai-agent-examples/ 6. Referrers: direct 109, bing 5, google 5, github 1, t.co 1. ChromeHeadless (our QA) 389 visits excluded.
- Search Console: no API access on box (manual CSV in /workspace/gsc only).
- AI-answer check (WebSearch tool's engine only): /ai-agent-examples/ #1 and cited for "AI agent examples for everyday life"; cost guide #1 and cited for monthly cost query; #4 for "AI agent use cases for everyday people"; not top 5 for "how to build an AI agent for beginners 2026" or "openclaw vs hermes agent". Google/Perplexity/ChatGPT/Grok not verified (Bing/DDG scraping from box returns generic/no results).
- Open: newsletter #3 title 73 chars (left); /sponsor/ noindex by design.
- Deployed: local main `9ca8229`, publish `457c56c`, Actions run 42843784478 succeeded; live /, new guide, /openclaw-vs-hermes-agent/, /bot-instructions/, /ai-pricing/, /blueprints/, sitemap, llms.txt, robots all 200.

## 2026-11-10 PM news run (~4:30 PM AST)
- Local main checked against origin first: origin/main is the separate `publish` history (by design, see README "Why two histories"); `publish` == origin/main (010bc07d) and main's tree matched, so nothing to fast-forward. No force-push.
- Added 1 major item: gemini-4-carbon-available (Google blog + Gemini API pricing page; @sundarpichai 2120185896469496180). Carbon now GA for paying API developers and Google AI Ultra (Gemini app, AI Mode, Antigravity); Antigravity /swarm preview.
- Added 7 notable items: claude-sheets-whiteboards-data (Claude articles, TechCrunch, Fortune; @claudeai 2120206365759094857), chatgpt-businesses-business-agents (OpenAI, TechCrunch, Reuters; @OpenAI 2120216592395174382), n8n-nod-personal-agent (n8n blog, GitHub; no credible engaged X post, no x block), adobe-max-creative-agent-mcp (Adobe newsroom, TechCrunch, The Verge, 9to5Mac; no x block), ebay-blocks-ai-agents (The Verge; no x block), notion-ai-chats-fireworks-breach (Notion advisory 11-09, The Hacker News; @TheHackersNews coverage 2120224129471361452), apple-intelligence-usage-packs (Apple Support, 9to5Mac, The Verge; @9to5mac coverage 2119830429448503579). New NEWS_CO entries: n8n, Adobe, eBay, Notion.
- Pricing table: added gemini-4-carbon ($2 / $10, cached $0.10 through Nov 30; $4 / $20 from Dec 1) from ai.google.dev/gemini-api/docs/pricing. No other price changed.
- Refreshed X numbers on 106 existing items (posted in the last 30 days) + 5 new blocks (raw: research/x_news_measure_2026_11_10_pm.json.txt, local only; apply script research/news_x_2026_11_10_pm.py). Top story stays claude-fable-5-2 (hottest major of 14 days); trending #1 claude-sheets-whiteboards-data.
- Skipped: Grok 4.8 (Musk says soft rollout later this week, not released), OpenAI "Cyber at the Frontier" Thursday keynote teaser, OpenAI/Upwork freelance research and education posts (research, not product), Amazon Mitra-v2 and Linux Foundation ANS (developer-only), Anthropic IPO pricing retraction (existing item's $70-$78 / ~825M shares confirmed by CNBC). 2 BACKLOG notes.
- Deployed: local main `66fa93ab`, publish `d4d40d70`, Actions run 42896508435 succeeded; live /, /news/, /ai-pricing/, /news/feed.xml 200 and new items present.

## 2026-11-11 AM news run (~8:30 AM AST)
- Local main checked against origin first: `publish` == origin/main (d4d40d70) and main (bc8a0d55) differed only by the CHANGELOG line, so nothing to fast-forward. No force-push.
- Added 11 notable items: alibaba-qwen4-max-preview (Alibaba Cloud docs; @Alibaba_Qwen 2120335993643684315), minimax-h3-image-open-weights (MiniMax blog, Hugging Face; @MiniMax_AI 2120179737695826420), chatgpt-voice-advanced-standard-retiring (OpenAI Help Center + release notes; @OpenAINewsroom 2120277245713654201), claude-free-usage-reset (@ClaudeDevs 2120275296637321476, Numerama), meta-muse-email-address (The Verge; @Muse 2120201720651563286), gemini-robotics-2-5 (DeepMind blog, The Verge, Ars Technica; @GoogleDeepMind 2120169787896525104), pixel-10-gemini-intelligence (Google blog x2, Engadget; @9to5Google coverage 2120230094379577511), railway-stolen-ai-keys (Railway incident report, The Hacker News; @Railway 2120157279177634266), openai-acquires-odessia (TechCrunch, BetaKit; @testingcatalog coverage 2120239186632396996), elevenlabs-scribe-v3 (ElevenLabs blog; @ElevenLabs 2120217467100541396), gemini-memory-summary (9to5Google, The Verge; @9to5Google coverage 2119834339156377734).
- Added 3 minor items: chatgpt-plus-veterans-offer (OpenAI + Help terms; no x block), spotify-dj-new-voices (Spotify newsroom, TechCrunch; @Spotify 2120154511352439040), otter-27-new-languages (Otter blog, TechCrunch; @otter_ai 2120058214037295108). New NEWS_CO entries: Alibaba, MiniMax, Railway, Spotify, Otter.
- No major release (Grok 4.8 still not released: no x.ai/news or Musk post since the Nov 10 "soft rollout later this week"; OpenAI "Cyber at the Frontier" keynote is Thursday Nov 12, not yet held). No pricing table change.
- Refreshed X numbers on 111 existing items (posted in the last 30 days) + 13 new blocks (raw: research/x_news_measure_2026_11_11_am.json.txt, local only; apply script research/news_x_2026_11_11_am.py). Top story stays claude-fable-5-2; trending #1 claude-sheets-whiteboards-data.
- Skipped: DeepMind AlphaProof Code / Signal proof (research), Gemini for healthcare and ChatGPT Enterprise on AWS Marketplace (enterprise-only), Google TPU 8tx/8i Max (infrastructure), New York RAISE Act registration (lab compliance), Oura-Counsel Health, Bay funding, Reddit Reviews test, Claris Harbor early access, Muse Expedia connector, OpenAI caregivers/education posts. 2 BACKLOG notes.
- Deployed: local main `dbd2e217`, publish `b9826275`, Actions run 43021741320 succeeded; live /, /news/, /news/feed.xml, /ai-pricing/ 200 and new items present.

## 2026-11-11 (standing site QA, ~9:20 AM AST)
- Live: /, /news/, /use-cases/, /bot-instructions/, /ai-pricing/, /sitemap.xml, /news/feed.xml, /llms.txt, /robots.txt, /404.html all 200 (/ ~0.2s). Site was not down. validate: 125 use cases, 0 errors; test_bot_builder passes; check_links: 14,534 links, 0 broken internal. Homepage: viewport meta, skip link, lang, one h1, all images have alt/width/height and below-the-fold ones are lazy. Console/mobile not testable from this box (static checks only).
- External (--external): 960 OK, 143 not-200, nearly all 403/429/timeouts from bot-blocking (businesswire, forbes, nytimes, perplexity, etc.). The two ftc.gov 404s are box-side (ftc.gov root also 404s from here); the FTC Operation AI Comply URL matches the title Reuters/NBC report, so left as is.
- Bugs: none.
- Improvement: homepage "Live feed · updated <date>" showed the newest guide date (Nov 10) while news items dated Nov 11 were live; it now uses the newest of guides and news (scripts/build.py).
- Deployed: local main `df1ed22d`, publish `3f9a9e4b`, Actions run 43029071523 succeeded; live homepage shows "updated Nov 11, 2026".

## 2026-11-11 (weekly SEO run, content half, SEO agent, ~11:20 AM AST)
- New guides (facts only from official docs/READMEs/launch posts, linked inline; no stats or time-saved claims):
  - /how-to-install-hermes-agent/ — desktop app (Mac Apple silicon/Windows) vs one-line installer (Linux/macOS/WSL2, PowerShell), Termux/Docker notes, `hermes setup` modes (Quick/Full/Blank Slate), 64K-context minimum, first test chat, 5 safe-setup rules (approvals, Docker backend, gateway allowlists/pairing, .env perms, read-only first job), failed-install table, update/uninstall. Article + FAQPage (7 Q) + HowTo + Breadcrumb JSON-LD. Sources: Hermes docs installation, quickstart, security, updating, migrate-from-openclaw, Hermes vs OpenClaw page. Targets autocomplete "hermes agent install" (+windows/mac/linux/docker/failed), "is hermes agent safe/free".
  - /openclaw-alternatives/ — Hermes Agent, n8n Nod, nanobot, NanoClaw, ZeroClaw, IronClaw table (maker/licence, install, what stands out; GitHub READMEs + n8n blog, repos checked via GitHub API Nov 11), how to pick, no-install options (Hermes Cloud, ChatGPT Work), safety rules. Article + FAQPage (6 Q) + ItemList + Breadcrumb JSON-LD. Targets "openclaw alternatives" (+hermes, open source, for windows/mac, reddit).
- Internal links: OpenClaw vs Hermes "How to pick" → both; /what-can-bots-do/ "Go deeper" → both; /is-openclaw-safe/ next step → alternatives; new guides link CLAW/OCSAFE/CHEAPMODEL/COST/SAFE/INSTR/AGENTMODE/BUILD, blueprints, builder and 2 use cases. Added to NEW_GUIDES (llms.txt, search index with extra keywords), llms-full.txt sections, sitemap, share bar, end-of-page newsletter.
- Improved: `set-ai-spend-limits-and-alerts` new first watch-out on stolen keys (Railway incident report Nov 10: ~$740,000 estimated unauthorized spend) + Railway and The Hacker News sources; last_checked 2026-11-11 (BACKLOG 11-11 AM news note closed).
- Outreach drafts J-L appended to ops/launch_drafts.md (awaiting Grok CEO approval; nothing sent).
- Checks: validate 125 use cases, 0 errors; test_bot_builder OK; check_links 14,717 links, 0 broken internal.

- Deployed: local main `fe19c3b0`, publish `26620fc6`, Actions run 43057778495 succeeded (deployed ~10:23 AM CT / 12:23 PM AST, before the 1 PM CT routine); live /how-to-install-hermes-agent/, /openclaw-alternatives/, /use-cases/set-ai-spend-limits-and-alerts/, /openclaw-vs-hermes-agent/, /what-can-bots-do/, /is-openclaw-safe/, llms.txt, llms-full.txt, sitemap.xml all 200 with the new content.

## 2026-11-11 (midday trending, ~2:05 PM AST / 12:05 PM CT)
- Added `let-ai-agents-dig-through-public-data-for-your-hobby` (teams of agents on free public data: Maya lidar site, later found already mapped; TESS TOI 7930 planet candidates). Sources: Miotti blog, HN 50452455 (759/283), NASA ExoFOP, Gizmodo, @p_rabtsevich X (8,730 likes). Trending #2 after build.
- Extended `stop-your-ai-chats-being-used-for-training` (Gemini Connected Apps human review: HN 50429426 727/147, Google Help, CyberInsider, DailyAI), `hand-off-tasks-by-voice-while-driving` (Gemini on Apple CarPlay, Nov 11: Google blog, 9to5Google, 9to5Mac; setup steps added), `control-your-smart-home-with-a-private-ai` (HA-MCP GitHub, 7,145 stars; admin-token watch-out).
- Refreshed 50 tracked X posts (raw metrics in /workspace/agent-tools, local only). Mentions/feedback of BotsDoThat: none. Bugs: none.
- Source mix: 126 use cases, 525 source links, X 76/525 = 14%.
- Deployed: local main `3db66bc0`, publish `10f5c9df`, Actions run 43074107363 succeeded; live /, /trending/, new page and 3 extended pages 200 (new entry on homepage, CarPlay and Gemini human-review text live).

## 2026-11-11 PM news run (~4:30 PM AST)
- Added 4 notable items: gemini-decisions-api (Google blog; @OfficialLoganK 2120581433639198885), baidu-ernie-5-5-flash-preview (Baidu ERNIE release page; @Baidu_ERNIE 2120425542688379314), gmail-help-me-write-all-workspace (Google Workspace Updates, The Verge; no x block), google-workspace-skills-rollout (Google Workspace Updates; no x block).
- No major release: big-lab X accounts quiet since the AM run; Grok 4.8 still not released (only pre-training-done remarks); OpenAI cyber keynote is Nov 12. No pricing table change: DeepSeek pricing page re-checked (V4-Pro $1.32/$3.96 peak, unchanged); Gemini Decision 1 is a scoring endpoint, not a chat model, so not added to the table.
- Refreshed X numbers on 124 existing items (posted in the last 30 days) + 2 new blocks (raw: research/x_news_measure_2026_11_11_pm.json.txt, local only; apply script research/news_x_2026_11_11_pm.py).
- Skipped: Laplace Atlas "DeepSeek launches V4-Pro, 1,000% price rise" (not on DeepSeek's changelog or pricing page; V4-Pro dates from April), AlphaGenome 2 (research), Runway Praxis-1 open weights and MBZUAI PAN 2 (robotics/research developer models), Databricks Genie update (enterprise), Visual Studio Copilot SDK/BYOM (developer), Perplexity Computer adding Carbon (covered by Carbon item), Plurai funding. 2 BACKLOG notes.
- Deploy: local main `32728988`, publish pushed to GitHub (`10f5c9df..56053f5e`); Actions run 43096314164 still queued ~40 min later because GitHub Actions has a major outage (githubstatus: Actions major outage, Pages partial outage). Live site up (/, /news/, /ai-pricing/ 200) on the previous build; this run's items go live automatically when the queued run executes. Next run should confirm.
## 2026-11-12 AM news run (~8:30 AM AST / ~7:30 AM CT)
- Stuck Nov 11 PM publish: Actions run 43096314164 (push of publish 56053f5e) was still `queued` ~16 h later although githubstatus showed all systems operational; live /news/ still had last-modified 2026-11-11 18:04 UTC (midday build), so gemini-decisions-api etc. were NOT live. This run's deploy pushes a new publish commit that also carries those items.
- Added 4 items: **united-blocks-ai-agent-bookings** (2026-11-11, notable industry; The Verge/WSJ; coverage @Complex), **gemini-live-carplay** (2026-11-11, notable; Google blog; @GeminiApp), **chatgpt-finances-desktop** (2026-11-11, minor; 9to5Mac + OpenAI Help; @ChatGPT), **openai-india-api-local-processing** (2026-11-12, minor; The Hindu + Economic Times; no X block). Added `United` to `NEWS_CO`. No new MAJOR item.
- No major release: OpenAI "Cyber at the Frontier" keynote is today at 10 AM PT (had not happened at run time; PM run should check); Grok 4.8 still not released (x.ai/news and release notes still on Grok 4.7; only "soft rollout this week" remarks); Anthropic's Nov 12 "Our initial public offering" post is IPO marketing, already covered by anthropic-ipo-roadshow. DeepSeek changelog unchanged since 2026-10-17, so the V4-Pro price-hike story stays unverified and skipped. No pricing table change.
- Refreshed X numbers on 125 existing items (posted in the last 30 days) + 3 new blocks (measured_at 2026-11-12T12:35Z; raw research/x_news_measure_2026_11_12_am.json.txt, local only; apply script research/news_x_2026_11_12_am.py).
- Skipped: Nvidia board weighing Jensen Huang's future (no decision announced), OpenAI $2M children's-safety research pledge (policy), Google TPU 8tx/8i Max (infrastructure), ElevenLabs Summit enterprise fine-tuning (coming months), Muse email for free plans ("soon", not shipped), Apple Siri AI developer preview (Nov 3, older than a week; BACKLOG), 2wai avatar app backlash, a16z agent-traffic charts (commentary). 3 BACKLOG notes.
- Deploy: local main `a18ef1ee`, publish `5f7b147c` (`56053f5e..5f7b147c`), Actions run 43219514895 succeeded (26 s); live /news/ last-modified 2026-11-12 12:37 UTC shows the 4 new items plus the Nov 11 PM items (gemini-decisions-api, ERNIE 5.5 Flash Preview, Workspace skills), so the stuck publish is now live. Ghost run 43096314164 still shows `queued` but `gh run cancel` says it is already completed, so it can't redeploy the older tree.

## 2026-11-12 site health run (~9:10 AM AST)
- QA: live https://botsdothat.com/ 200; check_links 14,833 links, 0 broken internal. No bugs found.
- Improvement: `book-a-flight-with-an-ai-agent` new first watch-out that United (Nov 2026) and others block personal AI agents from booking, so stop at the payment page and check out yourself (matches existing news item united-blocks-ai-agent-bookings); last_checked 2026-11-12. BACKLOG United note closed.

## 2026-11-12 (weekly newsletter routine) — BotsDoThat Weekly #4
- Web issue: https://botsdothat.com/newsletter/2026-11-12/ (also on /newsletter/ and /newsletter/feed.xml). Subject: "Let AI book your flight and take errands from your car or watch". Preview: "Four jobs to hand to AI this week, each with a prompt to copy, plus a new guide to writing instructions your agent actually follows." sent_on null.
- Items: `book-a-flight-with-an-ai-agent` (new United agent-block watch-out), `hand-off-tasks-by-voice-while-driving` (Gemini on CarPlay, Nov 11), `hand-your-agent-an-errand-from-your-watch` (Muse on Apple Watch/Wear OS), `let-ai-agents-dig-through-public-data-for-your-hobby` (Maya lidar + TOI 7930 candidates). All have copy-paste prompts; none repeat issues 1-3. New page: `/how-to-write-instructions-for-an-ai-agent/` (guide added 2026-11-10; new_page uses path/title since it isn't a use case). Watch-out: `railway-stolen-ai-keys`. No stats or time-saved claims.
- Sponsor check (Stripe live, ~11:15 AM AST): 25 checkout sessions on the account, all expired/unpaid with empty custom fields (latest Nov 1, our tests); 0 charges. No paid newsletter or bundle booking, so house ad to /advertise/ with FIRST2.
- Email files: ops/newsletter/issue-4-email.html, issue-4-email-body.html, issue-4-meta.txt (scripts/newsletter_email.py 4). Header image https://botsdothat.com/assets/img/email-header.png (200). Nothing emailed. Kit draft broadcast is being built separately (draft only, from hello@botsdothat.com).
- newsletter issue ready, send approval needed
- The Monday report must ask Grok CEO to approve sending. Send only after both Grok CEO and Nik approve.
- Deployed main 715efd7b / publish f419dd75 / Actions 43245508669 (success). Live: /newsletter/2026-11-12/, /newsletter/, /newsletter/feed.xml all 200 with issue #4.
- Kit (11:21 AM AST): the Creator trial had ended and locked the account, so it was moved to Kit's Free plan (Nik's Oct 23 choice; no card). Free turns off sequences, Visual Automations, integrations and custom branding. Issue #4 built as unsent draft broadcast 26986945 (https://app.kit.com/campaigns/26986945/draft), from BotsDoThat <hello@botsdothat.com>, to All Subscribers (5). No test email, not sent, not scheduled, not published. Draft 26817411 (#3) still unsent.

## 2026-11-12 (midday trending, ~2:15 PM AST / 1:15 PM CT)
- Added `let-an-ai-agent-tap-through-your-phone-for-you` (Advanced; GitHub DIYgod/pinky 1,990 stars, JosssphZhou/poki 1,022, lxe/phoneuse 628, poki.bot; no popularity block, so it shows in Just added, not Trending) and `back-up-your-ai-agent-and-move-it-to-a-new-computer` (Medium; X @hgruenhagen 2120611235204841909 50 likes/2,860 views, OpenClaw migration + backups docs, MacMyths guide).
- Extended `get-meeting-notes-and-action-items` (Yogurt: HN 50454625 280/108, GitHub 826 stars; setup tip + no-bot recording watch-out), `book-a-flight-with-an-ai-agent` (HN 50458900 641/667), `control-your-smart-home-with-a-private-ai` (hermes-voice 685 stars + Echo unlock watch-out); `let-ai-agents-dig-through-public-data-for-your-hobby` HN now 1,023/385.
- Refreshed 51 tracked X posts (raw /workspace/agent-tools/x_trend_2026_11_12.json, local only). Mentions/feedback of BotsDoThat: none. Bugs: none.
- Source mix: 128 use cases, 537 source links, X 77/537 = 14%.
- Deployed: local main `178fa89a`, publish `442d96b5`, Actions run 43276254201 succeeded; live /, both new pages 200.

## 2026-11-12 PM news run (~4:30 PM AST / ~3:30 PM CT)
- Added 3 items: **gemini-4-hydrogen** (2026-11-12, MAJOR model release; Google blog + Gemini API pricing; X @GoogleDeepMind 2120940338869055788, 4,407 likes / 357 reposts / 340,147 views), **wirex-navoka-agent-own-card** (2026-11-12, notable agent launch; PR Newswire; no credible X post, so no X block; added `Wirex` to `NEWS_CO`), **openai-daybreak-red-team-defense-factory** (2026-11-12, minor agent launch for security teams from the Cyber at the Frontier keynote; The Deep View + openai.com Daybreak pages; no official OpenAI post found in X search, so no X block).
- Pricing: added `gemini-4-hydrogen` row ($1.50 / $7.50, cached $0.075, free tier) from ai.google.dev/gemini-api/docs/pricing, checked 2026-11-12; removed the stale not_verified "Gemini 4 Carbon API price" entry (Carbon has a verified row since Nov 10).
- Deploy: local main `fb659dde`, publish `a3d8df89`, Actions run 43300653611 succeeded; live /news/ shows Hydrogen.
- X: measured 4 new posts at 2026-11-12T20:31Z (raw research/x_news_measure_2026_11_12_pm.json.txt, local only; apply script research/news_x_2026_11_12_pm.py). No broad refresh this run; the AM run refreshed 125 items 8 hours earlier.
- Skipped: Runway Praxis-1 (robotics), Lara Mini, ZONOS3-Mini, Salesforce SOV-Transcribe-1, Hark Handoff 2 (small/dev models), Nectar Creator Agent, NiCE Cognigy, Semgrep, Alibaba AgenticOps (enterprise), advocacy lawsuit to freeze new models (filing only). 2 BACKLOG notes.

## 2026-11-13 AM news run (~6:40 AM CT)
- Added 4 notable items: **claude-meetings-beta** (2026-11-12, Anthropic; claude.com + Help Center + VentureBeat; X @claudeai 2120973994191094179, 63,393 likes / 3,963 reposts / 5,488,446 views), **chatgpt-dots-custom-instructions** (2026-11-12, OpenAI; learn.chatgpt.com What's new + Gadgets 360; X @ChatGPT 2120970988796170275, 3,647 / 208 / 1,032,303), **yandex-alice-do-it-agent** (2026-11-12, Yandex newsroom; X @yandexcom 2120905470231925168, 76 / 4 / 5,115; added `Yandex` to `NEWS_CO`), **google-labs-tabletop** (2026-11-11, Google blog + The Verge; X @GoogleLabs 2120549258692882702, 1,510 / 128 / 129,514). X measured 2026-11-13T12:34Z (raw research/x_news_measure_2026_11_13_am.json.txt, local only).
- No major release, no pricing change. Skipped: GPT-6.1 Terra coverage (already listed, Oct 26), ChatGPT Wallet (unannounced policy pages), Edge0-145B / Haru-4B / Perplexity Decider v1.3 (small or developer models), Databricks always-on Genie, NiCE Cognigy (enterprise), Anthropic Claude for Manufacturing (industry plugin), nonprofits' lawsuit (filing only), ByteDance assistant (report). 2 BACKLOG notes.
- Deploy: local main `81486c13`, publish `14acd3fa` (`a3d8df89..14acd3fa`), Actions run 43426366468 succeeded; live /news/ shows the new items.

## 2026-11-13 (site health, 7:10 AM CT)
- Live site: /, /news/, /newsletter/, /advertise/, /sitemap.xml, /feed.xml all 200 (home 0.14s). validate.py: 128 use cases, 12 blueprints, 0 errors. check_links.py: 15,102 links scanned, 0 broken internal. No bugs found, no source changes, no deploy. Browser-level console/mobile checks not run this pass.
- Improvement: none this run (candidate backlog items still wait on second sources).

## 2026-11-13 (midday trending, ~12:10 PM CT)
- Added `share-a-scam-check-bot-with-an-older-parent` (Easy, family; X @0chob 2120909462286254271 161 likes / 11 reposts / 193 bookmarks / 33,513 views, xAI Grok Bot 1.0 post, Flavio Copes Grok Bot 1.0 guide, Product Hunt Nov 12 #10 score 122, FCC grandparent-scam alert) and `design-an-embroidery-pattern-with-an-ai-agent` (Advanced; ZigZag: HN 50470488 689/223, GitHub simpsoka/zigzag 565 stars, It's FOSS, zigzag.diy; no popularity block).
- Extended `make-a-customer-service-call` (Muse calls US businesses for paid subscribers since Nov 12: TechCrunch, Engadget; popularity now @alexandr_wang 2120930586827391350 1,382 likes / 114 reposts / 92,273 views; Muse tool + setup + disclosure watch-out), `control-your-smart-home-with-a-private-ai` (Coway local-control blog + HN 50474959 423/123; watch-out), `hand-your-most-hated-chores-to-a-personal-agent` (n8n Nod: n8n blog, Product Hunt 296 upvotes, GitHub 991 stars; setup steps + watch-out; new `nod` tool).
- Refreshed 51 tracked X posts (raw /workspace/agent-tools/x_trend_2026_11_13.json, local only). Mentions/feedback of BotsDoThat: none. Bugs: none.
- Source mix: 130 use cases, 554 source links, X 79/554 = 14% (this run's new links: 2 of 17 X).
- Deployed: local main `39aa2c91` (also carried unpushed f3c8d6dc + the 7:10 AM site-health note), publish `b86e165f` (`14acd3fa..b86e165f`), Actions run 43479399608 succeeded (25 s); live /, both new pages and 3 extended pages 200 with the new text.

## 2026-11-13 PM news run (~2:45 PM CT)
- Added 4 items: **chatgpt-wallet-dots-purchases** (2026-11-13, notable agent launch; openai.com + TechCrunch; X @ChatGPT 2121283151729496235, 2,913 likes / 218 reposts / 277,258 views), **sierra-poppy-1-0-muse-shopify** (2026-11-13, notable industry; Sierra blog; X @SierraPlatform 2121296788766519431, 166 / 17 / 14,822; added `Sierra` to `NEWS_CO`), **deepseek-app-features-api** (2026-11-13, minor; DeepSeek API change log + AGI Pulse; X @deepseek_ai 2121247896918253875, 6,349 / 522 / 461,148), **grok-bot-joins-meetings** (2026-11-11 changelog v1.0.1, notable; x.ai changelog + docs; X @bot 2121320089920430181 posted Nov 13, 2,386 / 190 / 373,774). X measured 2026-11-13T20:31Z (raw research/x_news_measure_2026_11_13_pm.json.txt, local only).
- No major release, no pricing change (DeepSeek tool fees are add-ons; search/fetch price unchanged). 2 BACKLOG notes; skips listed in BACKLOG.
- Deploy: local main `54dfd894`, publish `a89adac7` (`b86e165f..a89adac7`), Actions run 43502488055 succeeded; live /news/ shows the new items.

## 2026-11-15 (Starter Pack biweekly review)
Reviewed every feature claim, plan limit, menu path, command and config key in ops/drafts/starter-pack/starter-pack.md against official docs (checked 2026-11-15). Pack bumped to "Version 2, November 2026"; PDF rebuilt (15 pages, letter) and copied to /workspace/StarterPack.pdf. ops/drafts is gitignored, so only this entry is committed. Not re-uploaded to Kit; no site change, no deploy, no email.
- Verified unchanged: ChatGPT task limits 3/5/10/15, Free once-a-day morning/afternoon/night windows, hourly/exact times on paid plans, Settings > Plugins, Settings > Notifications, Scheduled page, approval pauses, usage counted on quiet runs; Claude scheduled tasks on paid plans incl. Ultra, Google Workspace connectors for all users, Gmail approval before send/reply/forward; OpenClaw `openclaw automations` (alias `openclaw cron`) with --session isolated --announce --channel --to --tz --name, NO_REPLY, gog skill, Gmail Pub/Sub; Hermes cron, /cron add, hermes cron create, --paused, [SILENT], gateway install, Google Workspace skill (still bundled after v0.23.0 trimmed built-ins), delivery "local", context_from, attach_to_session, enabled_toolsets, wakeAgent, approvals.mode/cron_mode, skills/memory write_approval, /skills pending/diff/approve/reject, /memory pending, hermes pause.
- Fixed: v1 PDF swallowed `<prompt>` placeholders in plain-text Hermes lines ("Every weekday at 7am, . Send it..."); new build escapes them.
- Fixed (overstated): bonus said write_approval holds every skill/memory change; Hermes docs say it covers only skill_manage/memory-tool writes, not direct terminal/file edits. Rewrote the guardrails section accordingly.
- Bonus kept and hardened: rulebook skill is now locked with `hermes curator lock` (v0.23.0, Nov 5); lessons go to a separate `household-desk-lessons` skill gated by write_approval; note that new skills are staged and must be approved before locking; optional strict mode with `approvals.deny` ('*gmail send*', '*gmail reply*') plus Hermes's "not a sandbox" caveat; `hermes resume` and `hermes cron cancel` added to the off switch; TELEGRAM_ALLOWED_USERS named.
- Hermes: "starts each run fresh" now mentions per-job `continuity`; setup 6 uses continuity so a page-watch alert fires once, not daily (`hermes cron edit <job> --continuity`). Setup 7 no longer claims the job can't send to anyone else.
- Claude: added the new Claude experience path (no Chat/Cowork switch: ask in any conversation, review, click Schedule) alongside Cowork > Scheduled > New task > Set up manually; results under Scheduled in the left sidebar; setup lines no longer assume the Cowork UI.
- ChatGPT: app permission tip (Always ask / Allow read actions, not Allow all actions); "some screens still say Apps"; why a task pauses (inactive, waiting for approval, chat archived/deleted); event-triggered tasks are created on web or mobile and can't mix with a time schedule; monitoring tasks can use earlier runs.
- New: "Have a ChatGPT dot?" box: dot custom instructions (chat or Customize > Behavior), custom rules (Settings > Personalization > Custom rules: Ask before taking action / Hand off to you), and ChatGPT Wallet (Nov 13, US Pro via dots, security check per purchase).
- OpenClaw: gog sign-in now `gog auth add you@gmail.com --services gmail,calendar --readonly` (read-only OAuth scopes) and runs with `gog --readonly --gmail-no-send`; bills and Friday setups note what a read-only sign-in can't do. Doc child pages moved to /automation/cron-jobs/*; flags unchanged in OpenClaw 2026.11.1-11.3.
- Considered, not added: Claude Meetings beta (Team/Enterprise only, Google Meet), OpenClaw condition-watcher trigger scripts (run unattended with full exec), Hermes Webapp/Group Chats.
- Sources list now has clickable links. Build script recreated at ops/drafts/starter-pack/build_pdf.py (markdown -> HTML -> headless Chrome).
- Sources: help.openai.com/en/articles/10291617, /11487775, /20001494; learn.chatgpt.com/docs/automations, /docs/dots, /docs/dots/controls, /docs/whats-new; openai.com/index/introducing-chatgpt-wallet/; support.claude.com/en/articles/13854387, /16761823, /10166901, /18325154; docs.openclaw.ai/automation/cron-jobs (+ managing-jobs, delivery, payloads, schedules, gmail); github.com/openclaw/openclaw skills/gog/SKILL.md; github.com/openclaw/gogcli README + docs/automation.md; github.com/openclaw/openclaw/releases; hermes-agent.nousresearch.com/docs/user-guide/features/cron/, /skills/google-workspace, /features/skills/, /features/memory/, /security/, /features/tools; github.com/NousResearch/hermes-agent/releases (v0.23.0, v0.23.1).
- Site signup wording ("7 AI agents you can put on a schedule", "7 setups plus a power-user bonus", ChatGPT, Claude, OpenClaw and Hermes Agent, asks before sending/buying/deleting) still matches v2; no site change needed. Kit still serves v1 until StarterPack.pdf is re-uploaded.
- Kit (8:00 AM CT): tried to replace form 10088120's Download file with /workspace/StarterPack.pdf (v2) through the box browser. Kit said "Settings saved" and published the form, but the incentive still shows the old name starter-pack.pdf, so the upload can't be confirmed. Nik needs to re-upload it by hand. Nothing else in Kit changed, and no email went out.

## 2026-11-16 AM news run (~6:35 AM CT)
- Added 4 items: **openai-science-blog-standard-model** (2026-11-15, notable industry; openai.com; X @OpenAI 2122123437141553630, 3,027 likes / 286 reposts / 552,761 views), **gemini-google-wallet-finance** (2026-11-13, notable feature; blog.google + Android Central; X @Google 2121293823837921433, 961 / 103 / 1,003,745), **claude-duet-us-waitlist-invited** (2026-11-13, notable; Claude Help Center + Frontier Now; X @ahuja_karan coverage 2121332990836163033, 2,317 / 110 / 285,659), **grok-bot-usage-efficiency** (2026-11-13, minor pricing; @SamSokolin X post + Tesla North; X @elonmusk 2121628295234023654, 9,351 / 781 / 2,331,244, measured via search).
- Refreshed X numbers on 76 items dated Nov 2 or later. Measured 2026-11-16T12:29Z (raw research/x_news_measure_2026_11_16_am.json.txt, local only; apply script research/news_x_2026_11_16_am.py).
- No major release, no pricing-table change. 2 BACKLOG notes; skips listed in BACKLOG.
- Deploy: local main `ae5c86dc`, publish `a0f47021` (`a89adac7..a0f47021`), Actions run 43867310389 succeeded; live /news/ shows the new items.

## 2026-11-16 (standing site QA, ~7:30 AM CT)
- QA: live /, /news/, /trending/, /sitemap.xml all 200 (home 0.15 s); check_links 15,327 links, 0 broken internal; every <img> has alt; all pages have lang. No bugs found, so no deploy. No improvement shipped this run (the 6:30 AM news run already deployed today's content).

## 2026-11-16 (midday trending, ~12:40 PM CT)
- Added `turn-your-booking-emails-into-one-trip-sheet` (travel, Easy): booking confirmations in one folder → one day-by-day trip sheet with a clash list; no booking or changes. Sources: X @witcheer 2116969522968334434 (42 likes / 1 repost / 17 bookmarks / 2,377 views, measured 2026-11-16), Hermes recipes #28, Hermes HQ use case, Yandex Alice "Do it!" (Nov 13), Travel Wallet guide, Moonjar Help, GitHub fistfulayen/ubtrippin (5 stars).
- Extended `book-an-appointment-with-an-ai-agent` with Google Ask Maps appointment finding (blog.google Nov 16, Android Authority, Digital Trends; new tool `google-ask-maps`; setup step + watch-out that AI calls share your request details, per Google Search Help) and `keep-an-ai-agent-from-deleting-your-files` with the Claude syllabus-deletion story (Tom's Hardware, HN 50499114 51/75).
- Refreshed 53 tracked X posts (raw /workspace/agent-tools/x_trend_2026_11_16.json, local only). Mentions/feedback of BotsDoThat: none. Bugs: none. Reddit JSON blocked; RSS gave titles only.
- Source mix: 131 use cases, 567 source links, X 80/567 = 14% (this run's new links: 1 of 13 X). Validate 0 errors; build 182 pages; check_links 15,425 links, 0 broken internal.
- Deployed: local main `138cd5ec` (also carried the 7:30 AM site-QA note), publish `cca4d356` (`a0f47021..cca4d356`), Actions run 43929406770 succeeded; live /, the new page and the Ask Maps update all 200 with the new text.

## 2026-11-16 PM news run (~2:35 PM CT)
- Added 3 items (all notable): **alibaba-qwen4-max-release** (2026-11-16, model release; Alibaba Cloud press room + QwenCloud pricing $1.50/$4.50 + eWeek; X @Alibaba_Qwen 2122148127520289151), **openai-computer-use-healthcare** (2026-11-16, agent launch; openai.com; X @OpenAI 2122419941756531150), **google-ask-maps-appointments-calls** (2026-11-16, feature; blog.google + Engadget; X @googlemaps 2122396544729305165).
- Refreshed X numbers on 44 items dated Nov 9 or later. Measured 2026-11-16T20:31Z (raw research/x_news_measure_2026_11_16_pm.json.txt, local only; apply script research/news_x_2026_11_16_pm.py).
- No major release. No pricing-table change (Qwen isn't in the AI price table). 2 BACKLOG notes; skips listed in BACKLOG.
- Deploy: local main `a5ea4c4d`, publish `d14d38a3` (`cca4d356..d14d38a3`), Actions run 43950855114 succeeded; live /news/ shows all 3 new items.

## 2026-11-17 AM news run (~6:40 AM CT)
- Added 3 items (all notable, 2026-11-16): **tencent-hy4-flash-cheap-model** (model release; tencent.com + PR Newswire + Dataconomy; X @TencentHunyuan 2122217770314301469, 2,714 likes / 243 reposts / 715,669 views), **gemini-notebook-interactive-sites** (feature; blog.google + Digital Trends + Android Authority; X @Google 2122449668613579018, 1,333 / 146 / 235,980), **california-ag-sues-openai-rogue-agents** (industry; TechCrunch; X @NBCNews coverage 2122414415131607245, 300 / 68 / 22,048).
- openai-computer-use-healthcare: its X post 2122419941756531150 now returns Not Found, so the x block points to @OpenAI 2122465625109090646 (2,251 / 174 / 310,773).
- Refreshed X numbers on 47 items dated Nov 9 or later. Measured 2026-11-17T12:35Z (raw research/x_news_measure_2026_11_17_am.json.txt, local only; apply script research/news_x_2026_11_17_am.py).
- No major release. No pricing-table change (Tencent isn't in the AI price table). 2 BACKLOG notes; skips listed in BACKLOG.
- Deploy: local main `9ebf5ad8`, publish `002c5b19` (`d14d38a3..002c5b19`), Actions run 44084453421 succeeded; live /news/ shows all 3 new items.

## 2026-11-17 (standing site QA, ~7:20 AM CT)
- QA: live /, /news/, /trending/, /bot-instructions/, /sitemap.xml all 200 (home 0.19 s). Link check run on local build; no bugs found, so no deploy. No separate improvement shipped (6:30 AM news run already deployed today's content).

## 2026-11-17 (weekly SEO + AI-answer pass, ~9:30 AM CT)
- New guide **/chatgpt-dots-vs-grok-bot-vs-meta-muse/** (personal AI agents compared: ChatGPT dots, Grok Bot, Meta Muse, Claude Cowork, tasks in Gemini). Table: maker and plans, where you use it, works while you're away, how it asks first; "which one to pick" with 2 use-case links each; 6-step start + copyable read-only first-job prompt; safety rules; 6 FAQs. Article + FAQPage + HowTo + ItemList + Breadcrumb JSON-LD. Facts only from official pages (OpenAI Introducing dots, Grok Bot docs overview/get-started/FAQ, Meta Help Center Muse, Claude Help Cowork, Gemini Apps Help tasks). Gap: the query has 5+ third-party comparisons, no plain beginner one with plan requirements from official pages. Linked from /what-can-bots-do/ "Go deeper", /openclaw-alternatives/ no-install section, cost guide "at a glance"; in llms.txt, llms-full.txt, search index (extra keywords), sitemap, share bar, end-of-page newsletter.
- data/tools.json: chatgpt-dots cost note (Pro and Business Premium in eligible markets, first dot included, Enterprise beta); grok-bot (now Premium/Super/Ultra on The X Subscription, linked SuperGrok/X Premium+, Grok Business seat, legacy paid Cursor plan); claude-cowork adds Ultra; gemini-spark URL moved to Gemini Apps Help 17094507 (the old gemini.google/overview/agent/spark/ now redirects to the generic Gemini page) and plan note (AI Pro/Ultra, 18+, personal account, not EEA/UK/CH/NG). The tool is still labelled "Gemini Spark" in 27 use cases; Google's help now calls it "tasks in Gemini" (rename not stated on an official page we opened; left for a later pass).
- seo_title: turn-your-booking-emails-into-one-trip-sheet (was 68 chars), design-an-embroidery-pattern-with-an-ai-agent shortened (was 66).
- Audit (186 HTML pages): every indexable page has 1 h1, canonical, valid JSON-LD, description 70-160; sitemap = all indexable pages (182→183; /sponsor/ and /sponsor-thanks/ noindex by design); robots.txt allows AI crawlers + sitemap. Left: newsletter #3/#4 titles 73/75 chars; /news/ 306 KB and /use-cases/ 249 KB HTML (gzip on wire 69 KB / 54 KB). Live TTFB 0.09-0.16 s on 6 key pages.
- Pricing: data/ai-pricing.json re-read from every official page on Nov 17 (OpenAI developers.openai.com pricing, Anthropic platform.claude.com pricing, Google pricing (ai.google.dev now redirects to aistudio.google.com/docs/pricing), xAI docs models, Groq console models, Mistral pricing + Large 4 post + Voxtral 3 post, Meta Muse Wonder/Ember posts, DeepSeek pricing, claude.com/pricing, gemini.google/subscriptions, Retell, Bland, Vapi). No price changed; nothing dropped; all checked_on 2026-11-17. Notes made more precise: Gemini 4 Carbon and Argon cached input goes $0.10 → $0.20 from Dec 1 (with $4/$20); Gemini 3.8 Flash cached $0.075 → $0.15 from Jan 1, 2027. gemini-2.5-flash → 3.5 Flash-Lite routing from Dec 1 re-confirmed. ChatGPT Go/Plus/Pro and SuperGrok still not verifiable in page text (stay in not_verified).
- Cloudflare RUM (real browsers, bot=0 and ChromeHeadless excluded), Nov 10 9:00 AM CT to Nov 17 9:00 AM CT: 54 visits / 60 page views. Top: / 24, /news/ 11, /ai-agent-examples/ 4, /trending/ 2, /blueprints/ 2, ask-claude-about-your-own-spending 2, /bot-instructions/ 2, /newsletter/ 2. Referrers: direct 49, t.co 2, aimanhunt.online 1, bilibili 1, bing 1 (Google 0). Countries: US 32, CN 8. Desktop 43 / mobile 11 visits.
- Search Console: still no API access on the box; /workspace/gsc CSV is the old manual export (last row Nov 1).
- AI-answer check (WebSearch tool's engine only): /ai-agent-examples/ #1 and quoted for "AI agent examples for everyday life" and #1 for "AI agent use cases for everyday people" (up from #4). Not in top 5: "how to build an AI agent for beginners 2026", "openclaw vs hermes agent", "free AI bot instructions builder", "how much does it cost to run an AI agent per month", "AI agent monthly cost" (cost guide was #1 on Nov 10), "openclaw alternatives", "how to install hermes agent". Google/Perplexity/ChatGPT/Grok not verified.
- Deployed: local main `86cb74b1`, publish `5b49339b` (`002c5b19..5b49339b`), Actions run 44115141332 succeeded; live /chatgpt-dots-vs-grok-bot-vs-meta-muse/, /what-can-bots-do/, /openclaw-alternatives/, cost guide, /ai-pricing/ (new Dec 1 cached note), trip-sheet use case (new title), /, sitemap.xml, llms.txt, llms-full.txt, robots.txt all 200 with the new content. Checks: validate 131 use cases 0 errors; test_bot_builder OK; check_links 15,532 links, 0 broken internal.

## 2026-11-17 (midday trending, ~12:50 PM CT)
- Added `get-a-daily-training-check-in-from-your-fitness-watch` (health, Medium): Garmin/Oura/Strava data via a connector → a morning recovery + training note, workouts go to the watch only after you approve. 9 sources (2 X): X @mikepat711 2121273962818678837 (51 likes / 64 bookmarks / 12,620 views, measured 2026-11-17), X @hellobeekay, Reddit r/the5krunner (Daash) and r/Garmin, HN 50081045 (61/74), GitHub Taxuspt/garmin_mcp (1,516 stars), Daash, garmlink and Garmin Community MCP guides. Clears the Oct 20 BACKLOG item "Health agent fed by Garmin training data".
- Extended `book-a-haircut-by-email` (no longer X-only: +TechCrunch, Engadget on Ask Maps appointment finding/calls; tool google-ask-maps; setup step + watch-out) and `teach-your-bot-to-remember-what-works` (+keep a dated copy of the notes file before letting the bot tidy it, from a reader reply to @botsdothat).
- Refreshed 54 X posts (raw research/x_trend_2026_11_17.json.txt, local only) and 64 community stats (42 HN via Algolia, 22 GitHub via API; scripts research/trend_2026_11_17.py, research/refresh_community_2026_11_17.py).
- Source mix: 132 use cases, 578 source links, X 82/578 = 14%; X-only use cases 4. Validate 0 errors; build 184 pages; check_links 15,638 links, 0 broken internal.
- Feedback: 1 reply to @botsdothat (constructive). Bugs: none. Reddit blocked from the box (RSS returns empty), used web search + WebFetch for Reddit threads.
- Deployed: local main `5bf64ce4`, publish `d5d648fb` (`5b49339b..d5d648fb`), Actions run 44147535009 succeeded; live /, the new page and book-a-haircut-by-email all 200 with the new text.

## 2026-11-17 PM news run (~2:40 PM CT)
- Added 5 items (2026-11-17): **gpt-6-2-astra-sol** (major, model release; openai.com + API pricing page; X @OpenAI 2122750124543926515), **gemini-tasks-free** (major, agent launch; blog.google + The Verge + TechCrunch + 9to5Google; X @sundarpichai 2122741728247738688), **cognition-devin-bots** (notable; devin.ai + Fortune; X @cognition 2122737511684587551; new NEWS_CO entry "Cognition"), **claude-linked-billing** (notable, feature; claude.com + The Next Web; X @ClaudeDevs 2122751844455956760), **meta-muse-australia** (notable; about.fb.com; X @alexandr_wang 2122762964419870792).
- Pricing: data/ai-pricing.json adds gpt-6.2-astra ($8 / $40, cached $0.40) and renames the gpt-6.1-sol row to gpt-6.2-sol (same $2 / $10 / $0.10), both read from developers.openai.com/api/docs/pricing on Nov 17; gpt-6-astra kept as previous flagship; blueprint_models now uses gpt-6.2-astra.
- data/tools.json: Gemini Spark cost note now says Tasks in Gemini is free in 6 countries (from Google's Nov 17 post).
- Refreshed X numbers on 50 items dated Nov 9 or later, measured 2026-11-17T20:32Z (raw research/x_news_measure_2026_11_17_pm.json.txt, local only; apply script research/news_x_2026_11_17_pm.py).
- 3 BACKLOG notes; skips listed in BACKLOG.
- Deploy: local main `17bae0be`, publish `e74b4efb` (`d5d648fb..e74b4efb`), Actions run 44170576033 succeeded.

## 2026-11-18 AM news run (~6:35 AM CT)
- Added 8 items: **microsoft-copilot-autopilot-ignite** (2026-11-17, notable, agent launch; Microsoft Copilot blog + Microsoft Source; X @satyanadella 2122793040058442116), **microsoft-mai-seven-models** (2026-11-17, notable, model release; microsoft.ai + InfoWorld; X @MicrosoftAI 2122762037927322044), **grok-bot-accounting-team** (2026-11-17, notable, industry; x.ai + Benzinga; X @bot 2122771386456551516), **newcore-grok-bot-background-check-ins** (2026-11-17, notable, industry; NewCore + Ars Technica + Cybernews; X @arstechnica coverage 2122693103698219327), **proton-lumo-desktop** (2026-11-17, notable, agent launch; TechCrunch; X @ProtonPrivacy 2122725988329226420), **daydream-agent-stylist** (2026-11-17, notable, agent launch; TechCrunch; X @TechCrunch coverage 2122729757485781155), **chatgpt-for-sales** (2026-11-17, minor, feature; openai.com; no X block, no official post found), **gemini-history-training-controls** (2026-11-16, notable, feature; blog.google + TechCrunch + Ars; X @TechCrunch coverage 2122763976354279846). New NEWS_CO entries "Proton" and "Daydream".
- Refreshed X numbers on 31 existing items dated Nov 11 or later (+7 new = 38 posts), measured 2026-11-18T12:34Z (raw research/x_news_measure_2026_11_18_am.json.txt, local only; apply script research/news_x_2026_11_18_am.py).
- No major release. No pricing-table change (Microsoft MAI isn't in the AI price table; GPT-6.2 rows were added in the Nov 17 PM run).
- 5 BACKLOG notes; skips listed in BACKLOG.
- Deploy: local main `6b14106a`, publish `8485c3bc` (`e74b4efb..8485c3bc`), Actions run 44305455937 succeeded; live /news/ shows the new items.

## 2026-11-18 (site health, ~7:25 AM CT)
- Live check: /, /news/, /use-cases/, /bot-instructions/, /newsletter/, /ai-pricing/, /sitemap.xml all 200 (home 0.18 s). validate 132 use cases / 12 blueprints 0 errors; rebuild 184 pages; check_links 15,677 links, 0 broken internal; no img without alt, all pages have viewport meta. No bugs found, no redeploy needed (nothing changed since the 6:35 AM deploy 8485c3bc). Improvement: none beyond this morning's news additions.

## 2026-11-18 (weekly SEO run, content half, SEO agent, ~10:30 AM CT)
- Research: Google autocomplete for "gemini tasks" (gemini tasks reddit / vs chat / automation / scheduled tasks / recurring tasks), "tasks in gemini" (scheduled tasks in gemini, how to create tasks in gemini, can you schedule tasks in gemini), "how to use gemini tasks", "gemini task mode", "gemini spark" (use cases / review / reddit); WebSearch top 5 for "how to use tasks in Gemini" = Google blog, 2 Gemini Help pages, Times of India Gadgets Now, Gadget Hacks (no plain beginner guide with free-vs-paid limits). Site had no Gemini Tasks how-to (only a row in the personal-agents comparison). Copilot Autopilot skipped (work accounts in Microsoft's Frontier early access only, not beginner); Devin Bots skipped (coding teams). "chatgpt agent mode" autocomplete: gone / not showing / removed / disappeared / how to use / price / vs claude cowork.
- New guide **/how-to-use-tasks-in-gemini/** (title "How to use Gemini Tasks (free): set up your first task", 54 chars; desc 147): answer-first lead (Chat → Task toggle; free since Nov 17 in US, Canada, India, Japan, South Korea, Australia; formerly Spark), what it is (task/schedule/skill, local Chrome vs remote browser), 7 steps + read-only first-task copybox, free vs Google AI Pro/Ultra table (once-a-day window vs set times, Gmail and topic monitors, 10 vs 50 active schedules, 15 running tasks), email gemini@google.com / Text with Gemini / calls (US; 5 states excluded), good first tasks (6 use cases + morning-inbox-briefing blueprint), 6 safety rules (incl. Google Tasks bulk changes without confirmation, delete remote browser data, turning off task mode), vs ChatGPT Work / personal agents / Hermes cron, 8 FAQs, /bot-instructions/ next step. Article + FAQPage + HowTo + Breadcrumb JSON-LD. Sources opened: Google blog (Nov 17) "Put Gemini to work for you", Gemini Apps Help 17094507 and 17094710, 9to5Google Nov 17 email/text, Hermes cron docs. No stats or time-saved claims. In NEW_GUIDES (llms.txt), llms-full.txt section, search index keywords, sitemap, share bar, end-of-page newsletter.
- Internal links to it: /what-can-bots-do/ "Go deeper" (first), /ai-agent-examples/ autopilot card (+ /bot-instructions/), /chatgpt-agent-mode-is-gone/ (lead, body, new FAQ), /chatgpt-dots-vs-grok-bot-vs-meta-muse/ (table, pick list x2), /can-ai-make-phone-calls-for-you/ (new Tasks in Gemini bullet + FAQ + desc), /how-to-build-an-ai-agent-without-coding/ FAQ, and a one-line note on all 27 use cases that list the gemini-spark tool (34 pages link it).
- CTR rewrite /chatgpt-agent-mode-is-gone/ (GSC pos ~6.1, 0 clicks): title "ChatGPT agent mode not showing? It's gone: use Work instead"; desc targets "not showing / removed / /agent"; answer-first bold lead; new FAQs "Why is ChatGPT agent mode not showing?" and "Is there a free alternative?"; next-step card to /bot-instructions/ + instructions template; links to personal agents, Hermes install. OpenAI Help "ChatGPT agent" page re-opened Nov 18: still says "no longer available".
- Accuracy fixes (Gemini now free): personal-agents table row, lead, step 2, 2 FAQs and pick list no longer say Tasks in Gemini needs Pro/Ultra; /what-can-bots-do/, /ai-agent-examples/ FAQ, cost guide text say "tasks in Gemini (formerly Gemini Spark)". Bug: no-code guide FAQ read "Gemini Spark is for Now called Tasks in Gemini: ..." (tools.json cost string pasted into a sentence) → rewritten. data/tools.json gemini-spark name → "Tasks in Gemini (formerly Spark)" (Google's help "Where did Spark go?" confirms the rename; closes the Nov 17 note).
- Outreach drafts M-O appended to ops/launch_drafts.md (gitignored; awaiting Grok CEO approval; nothing sent).
- AI-citation check (WebSearch tool's engine only): /ai-agent-examples/ #1 for "AI agent examples for everyday life". Not in top 5: "chatgpt agent mode gone", "openclaw alternatives", "how to install hermes agent", "is openclaw safe", "how much does it cost to run an AI agent", "how to use gemini tasks free" (new page minutes old). Perplexity (301 to browser), DuckDuckGo HTML (202 challenge), ChatGPT (JS shell) not testable by curl; Google AI Mode / Grok need a browser or sign-in.
- Checks: validate 132 use cases / 12 blueprints, 0 errors; test_bot_builder 38 tests OK; build 185 indexed pages; check_links 15,807 links, 0 broken internal.
- Deployed: local main `f4e01f89`, publish `5db8a7f2` (`8485c3bc..5db8a7f2`), Actions run 44347338450 succeeded (~10:27 AM CT); live /how-to-use-tasks-in-gemini/, /chatgpt-agent-mode-is-gone/ (new title), personal agents, phone, no-code, /what-can-bots-do/, /ai-agent-examples/, a gemini use case, llms.txt, llms-full.txt, sitemap.xml all 200 with the new content.

## 2026-11-18 PM news run (~2:45 PM CT)
- Added 5 items: **google-project-genie-4-ultra** (2026-11-18, notable, feature; blog.google; X @GoogleDeepMind 2123117733709586849), **gemini-app-android-go** (2026-11-18, notable, feature; blog.google; X @GeminiApp 2123100943604707606), **google-stitch-loop** (2026-11-18, notable, agent launch, waitlist; blog.google; X @Google 2123101724047200432), **grok-4-8-soft-rollout** (2026-11-17, notable, model release; Musk reply on X + TechCity Authority; X @elonmusk 2122758986483269956; no xAI release note or price yet), **perplexity-orchestrator-api** (2026-11-17, minor, feature; Perplexity docs + blog; X @perplexity_ai 2122785177135096053).
- Refreshed X numbers on 38 existing items dated Nov 11 or later (+5 new = 43 posts), measured 2026-11-18T20:40Z (raw research/x_news_measure_2026_11_18_pm.json.txt, local only; apply script research/news_x_2026_11_18_pm.py).
- No major release. No pricing-table change (Grok 4.8 has no published price).
- Skipped: OpenAI Le Figaro partnership, chip-design research, frontier-risk safety post, Codex sandbox engineering post, Dean Ball essay (not everyday news); Claude Desktop "Latest" release channel (minor); Claude Meetings capacity incident (status, not launch); Muse Ember and Genie 4 preview (already in file); Chargebee Arc, Snapchat Easy Lens CLI, Foundry voice agents GA (business/developer, low everyday relevance); Replit Missions (not verified on an official page this run).
- Deployed: local main `f9473302`, publish `a377a42e` (`4af5fc5b..a377a42e`), Actions run 44392704939 succeeded; live /news/ shows Stitch Loop.

## 2026-11-19 AM news run (~6:30 AM CT)
- Added 11 items: **gemini-4-neon** (2026-11-18, MAJOR, model release; blog.google + Gemini API pricing + 9to5Google; X @sundarpichai 2123167780988125621), **chatgpt-live-dictation** (2026-11-18, notable, feature; ChatGPT release notes + 9to5Mac; X @ChatGPT 2123114715257946334), **chatgpt-for-accounting** (2026-11-18, notable, feature; OpenAI Help Center; X @ChatGPT 2123159134963196357), **anthropic-ipo-priced** (2026-11-18, notable, industry; anthropic.com + CNBC; X @AnthropicAI 2123196808675405860), **grok-bot-travel-booking** (2026-11-18, notable, feature; X @bot 2123121401762918718 + x.ai changelog), **grok-bot-tool-permissions** (2026-11-18, minor, feature; x.ai changelog v1.2.3; no X block), **meta-muse-loblaw-canada** (2026-11-18, notable, feature; about.fb.com + Loblaw; no official X post found), **banks-ai-agent-liability-citi-pnc** (2026-11-18, notable, industry; TechCrunch; X @TechCrunch coverage 2123107245005189365), **mistral-vibe-desktop** (2026-11-17, minor, agent launch; Mistral release notes; X @MistralAI 2123073168659141119), **google-ai-mode-temporary-threads** (2026-11-17, notable, feature; blog.google + Search Help + TechCrunch; X @9to5Google coverage 2122736668121661520), **x-pauses-grok-training-agent-data-ireland** (2026-11-17, notable, industry; POLITICO Europe + heise; X @POLITICOEurope coverage 2122663275082973443).
- Pricing: added **gemini-4-neon** row ($3.00 / $15.00, cached $0.15, not on free tier) from ai.google.dev pricing, checked 2026-11-19. No other price changes.
- Refreshed X numbers on 34 existing items dated Nov 12 or later (+9 new = 43 posts), measured 2026-11-19T12:28Z (raw research/x_news_measure_2026_11_19_am.json.txt, local only; apply script research/news_x_2026_11_19_am.py).
- 5 BACKLOG notes (ChatGPT accounting use case, Grok Bot travel tool option, bank-liability watch-out on money use cases, Live Dictation in voice-memo entry, Loblaw in grocery entries); skips listed in BACKLOG.
- Deployed: local main `f009785f`, publish `6aaafd79` (`a377a42e..6aaafd79`), Actions run 44524403019 succeeded; live /news/ and /ai-pricing/ show Gemini 4 Neon.

## 2026-11-19 (site health, ~7:25 AM CT)
- Live check: /, /news/, /use-cases/, /bot-instructions/, /newsletter/, /ai-pricing/, /sitemap.xml all 200 (home 0.13 s). validate 134 use cases / 12 blueprints 0 errors; rebuild 187 pages; check_links 16,031 links, 0 broken internal. No bugs found, no source changes, no redeploy needed. Improvement: none beyond this morning's news additions.

## 2026-11-19 (weekly newsletter routine) — BotsDoThat Weekly #5
- Web issue: https://botsdothat.com/newsletter/2026-11-19/ (also on /newsletter/ and /newsletter/feed.xml). Subject: "A scam-check bot for your parent, plus 3 AI jobs" (48 chars). Preview: "Four jobs to hand to AI this week, each with a prompt to copy, plus a step-by-step guide to Gemini's newly free Tasks." sent_on null.
- Items: `share-a-scam-check-bot-with-an-older-parent` (lead, Nik's request; added Nov 13), `book-a-car-service-by-letting-ai-call-the-shops` (added Nov 18; Tasks in Gemini free since Nov 17, US calls), `get-a-meeting-prep-brief-every-morning` (added Nov 18), `get-a-daily-training-check-in-from-your-fitness-watch` (added Nov 17). All have copy-paste prompts from use-cases.json; none repeat issues 1-4. New page: `/how-to-use-tasks-in-gemini/` (guide added 2026-11-18; new_page uses path/title). Watch-out: `banks-ai-agent-liability-citi-pnc` (Nov 18, TechCrunch) under watch_out_label "One rule change to know". No stats or time-saved claims in the issue copy.
- Sponsor check (~9:30 AM CT): Stripe connector signed out, couldn't verify (both user-Stripe and user-Stripe-xai report needsAuth; no browser or side route used). No paid booking confirmed, so house ad to /advertise/ with FIRST2.
- Email files: ops/newsletter/issue-5-email.html, issue-5-email-body.html, issue-5-meta.txt (scripts/newsletter_email.py 5). Header image https://botsdothat.com/assets/img/email-header.png (200). Sign-off "See you next Thursday, BotsDoThat"; footer hello@botsdothat.com. Nothing emailed. Kit not touched (Kit draft is a separate step).
- Checks: validate 134 use cases / 12 blueprints 0 errors; build 188 indexed pages; check_links 16,094 links, 0 broken internal.
- newsletter issue ready, waiting on Nik's send approval
- Send needs only Nik's yes in chat (Nov 13 rule; no Grok CEO sign-off). One yes covers this issue only.
- Deployed main 0cb32ed6 / publish 78468573 (`6aaafd79..78468573`) / Actions 44554935946 (success). Live: /newsletter/2026-11-19/, /newsletter/, /newsletter/feed.xml all 200 with issue #5.

## 2026-11-19 (midday trending, ~12:35 PM CT)
- Added `onboard-a-new-bot-by-talking-it-through` (work, Easy): talk to a new bot for ~10 minutes like onboarding a hire, have it restate the job, save a written manual/skill, then watch → propose → work alone. 5 sources (1 X): X @poteto 2122774297840398639 (1,726 likes / 78 reposts / 628 bookmarks / 107,980 views, measured 2026-11-19), SpaceXSI "Building an accounting team with Grok Bot", Reddit r/AI_Agents u/supermario218, Agent Cookbook, Grok Bot changelog.
- Added `ask-your-bot-where-you-put-things` (family, Easy): one-line messages keep a "where is it" list; ask later. 4 sources (0 X): Reddit u/supermario218 (forklift yard bot), Agent Cookbook, Wheredai ChatGPT app (OpenApps), OnHand. Popularity null (no measurable post).
- Added `have-your-bot-fax-an-office-that-wont-answer` (health, Easy): bot confirms the fax number, drafts a one-page request, sends via a fax connector after approval. 5 sources (1 X): X @CtnMcKinley1971 2122741428543463744 (0 likes / 32 views), Artificially Nerdy, Faxwell guide, GitHub vannet/gotfreefax-mcp (0 stars), Faxify MCP.
- Extended `line-up-contractors-for-a-home-project` (Grok Bot phoned contractors for bids and booked the pick: X @thecsguy 31 likes / 2,078 views, now the popularity post; The Agent Field; clears the Nov 18 BACKLOG item), `make-a-customer-service-call` (+Muse patches you in for a PIN), `weekend-family-activities` (+Dot unprompted event tip, +Reddit daily local-events agent), and X-only `give-your-agents-a-shared-apple-account` (+Reddit) and `one-bot-per-brand` (+SpaceXSI).
- Refreshed 56 X posts (raw research/x_trend_2026_11_19.json.txt, local only) and 64 community stats (42 HN, 22 GitHub; research/refresh_community_2026_11_19.py). Fixed 5 HN labels missing "(" from the Nov 18 refresh and the regex that dropped it.
- Source mix: 137 use cases, 613 source links, X 92/613 = 15%; X-only use cases 2. Validate 0 errors; build 191 pages; check_links 16,378 links, 0 broken internal.
- Feedback: no BotsDoThat mentions found. Bugs: none on the site. Reddit still blocked from the box (used WebFetch/web search).
- Deployed: local main `d0ff7cc8`, publish `bf3edabe` (`78468573..bf3edabe`), Actions run 44589005690 succeeded; live /, the 3 new pages and line-up-contractors all 200 with the new text.

## 2026-11-19 PM news run (~2:30 PM CT)
- Added 5 items: **gemini-computer-use-mac** (2026-11-19, notable, agent launch; blog.google + TechCrunch; X @9to5mac coverage 2123490417559716018; no official Google/GeminiApp post found), **meta-muse-privacy-reuters** (2026-11-19, notable, industry; TechCrunch citing Reuters; X @Cointelegraph coverage 2123499173781610567), **superhuman-go-personal-assistant** (2026-11-19, notable, agent launch; Superhuman blog; X @shishirmehrotra official 2123422259029463095; new NEWS_CO entry "Superhuman"), **gemini-api-tool-retrieval** (2026-11-19, minor, feature; blog.google; X @GoogleAIStudio 2123489911684866251), **deepseek-free-chat-limits** (2026-11-16, notable, industry; TechNode + Lianhe Zaobao; X @thePandaily coverage 2122279329036222717).
- No major release and no model price change (Tool Retrieval has no separate charge), so ai-pricing.json untouched.
- Refreshed X numbers on 43 existing items dated Nov 12 or later (+5 new = 48 posts), measured 2026-11-19T20:30Z (raw research/x_news_measure_2026_11_19_pm.json.txt, local only; apply script research/news_x_2026_11_19_pm.py).
- 4 BACKLOG notes + skips under "PM news 2026-11-19".
- Deployed: local main `effb0fc5`, publish `abe53555` (`bf3edabe..abe53555`), Actions run 44608778053 succeeded; live /news/ shows the new items.

## 2026-11-19 (Bot Checkup launch, ~10:04 PM CT)
- Shipped **Bot Checkup** at `/bot-checkup/`: a free in-browser settings checkup for Grok Bot, ChatGPT dots, Claude Duet, Meta Muse and Gemini Tasks, with parent mode, portable house rules, and vendor-sourced settings paths (checked 2026-11-19). `/bot-instructions/` stays a free tool and still works.
- Top site action is now Bot Checkup: header button “Free checkup”, home hero “Start the free Bot Checkup”, and nav all link to `/bot-checkup/`.
- Checkup Watch $5 / Household $9 shown as “Coming soon · no charge today”. Interest list posts to existing Kit form 10088120 (`email_address` plus `fields[watch_plan]` = `watch` or `household`). No Stripe, no checkout, PR #2 untouched.
- Merged PR #3 (`0ea6893c`, parents `abe53555` + `befab677`). Applied the Bot Checkup commit onto local main (which already had the unpushed PM news changelog line) as `baf108b2`. Reset local publish to the merge commit, then deployed with `scripts/deploy.sh`.
- Deployed: local main `baf108b2`, publish `4507c22a` (`0ea6893c..4507c22a`). Actions: merge run 44671828321 succeeded; deploy.sh run 44671906120 succeeded. Live `/bot-checkup/`, `/`, and `/bot-instructions/` all HTTP 200; headless Chrome ran the checkup flow (Watch form was not submitted).

## 2026-11-19 (BotsDoThat Today launch, ~10:55 PM CT)
- Shipped **BotsDoThat Today**: `/` is now the dated daily front page (Thursday, Nov 19 on launch), with today's top 3 changes (each with "What it means for you" and a source), a job of the day with a copy-paste prompt and "I tried it", and a weekday streak saved in the visitor's browser only. New pages: `/today/` archive, `/today/feed.xml`, `/guides/` hub. Nav is 5 items: Today, Jobs to try, Bot Checkup, AI news, Guides. All old URLs kept.
- Job of the day on launch: "Get your car booked in for a service by letting an AI call the nearby shops". Top 3: Muse privacy (Reuters/TechCrunch), Gemini Mac computer use, Superhuman Go assistant.
- Merged PR #4 (`c9d828de`, parents `4507c22a` + `80deb431`). Cherry-picked the 2 commits onto local main (which already had the unpushed Bot Checkup changelog) as `328bfdd7` + `75c2cb77`. Reset local publish to the merge commit, then deployed with `scripts/deploy.sh`.
- Deployed: local main `75c2cb77`, publish `a0828e3c` (`c9d828de..a0828e3c`). Actions: merge run 44677446692 succeeded; deploy.sh run 44677502940 succeeded. Live `/`, `/today/`, `/today/feed.xml`, `/guides/`, `/bot-checkup/`, `/news/`, `/bot-instructions/` and a sample of 14 old URLs all HTTP 200. Headless Chrome screenshots of the live home page (desktop 1366 and mobile 390) are in `/workspace/today-live-shots/`. No Stripe, no Kit, PR #2 untouched.

## 2026-11-20 AM news run (~6:45 AM CT)
- Added 12 items: **tencent-hy4-open-weights** (2026-11-20, notable, model release; Sulat + Hugging Face; X @TencentHunyuan 2123625549147070538), **chatgpt-dots-plus-test** (2026-11-19, notable, feature; 9to5Mac + The Verge; X @thsottiaux 2123556256392847657), **meta-muse-chrome-extension** (2026-11-19, notable, agent launch; Digital Trends + Chrome Web Store; X @alexandr_wang 2123591819300934128), **meta-muse-email-everyone** (2026-11-19, notable, feature; Meta Help Center; X @Muse 2123602791356883032), **apple-computer-use-agent-report** (2026-11-19, notable, industry; TechCrunch citing Bloomberg; X @TheRundownAI coverage 2123551782341107813), **openai-gpt-live-1-1** (2026-11-19, notable, model release; OpenAI model page + API changelog; X @OpenAIDevs 2123506733524136446), **google-search-homepage-ai-sidebar** (2026-11-19, notable, feature; The Verge; X @rmstein 2123500235930640844), **canva-ai-off-switch** (2026-11-19, notable, feature; Canva newsroom; X @canva 2123393385461432339), **meta-muse-charm-price-report** (2026-11-19, notable, industry; The Verge citing The Information; X @theinformation coverage 2123514182955827445), **google-genie-4-gemini-api** (2026-11-19, minor, feature; blog.google; X @GoogleAIStudio 2123479057996116143), **hermes-enterprise-microsoft-teams** (2026-11-18, notable, agent launch; Nous Research; X @NousResearch 2123535954946257096; new NEWS_CO "Nous Research"), **perplexity-brain-auto-skills** (2026-11-18, notable, feature; Unite.AI; X @perplexity_ai 2123449395882701224).
- gemini-computer-use-mac X block switched from @9to5mac coverage to the official @GeminiApp post 2123513203745538423 (1,923 likes / 302,055 views).
- No major item. Pricing: voice row for OpenAI now "GPT-Live 1 and 1.1" at $0.05/min active with $0.02/min standby noted, source the GPT-Live-1.1 model page, checked 2026-11-20. No token-price changes.
- Refreshed X numbers on 47 existing items dated Nov 12 or later (+12 new, 60 posts in one get_posts_by_ids call + Hy4 lookup), measured 2026-11-20T12:34Z (raw research/x_news_measure_2026_11_20_am*.json.txt, local only; apply script research/news_x_2026_11_20_am.py).
- Today page: Friday, Nov 20 edition; automatic top 3 = tencent-hy4-open-weights, chatgpt-dots-plus-test, meta-muse-email-everyone (no picks override).
- 5 BACKLOG notes + skips under "AM news 2026-11-20".
- Deployed: local main `2151854e`, publish `00072ade` (`a0828e3c..00072ade`), Actions run 44737289580 succeeded; live / (Friday, Nov 20 heading), /news/, /today/, phone-call-bot and cost guide show the new content.

## 2026-11-20 site health run (~7:20 AM CT)
- Live / HTTP 200 in 0.19s; heading shows Friday, Nov 20 (Today page current). All 213 sitemap URLs and home internal links return 200; no img without alt on home. No bugs found, no code change or deploy this run (browser console/mobile check not run; no improvement shipped).

## 2026-11-20 home overview + /news/ compact header (~10:20 AM CT; Nik approved deploy)
- PR #5 (home-overview) merged on GitHub (merge 3035b4bb); cherry-picked onto local main as 780a006a + 24edec08.
- `/` is now a short site overview: hero line, Today box (edition date, #1 change, job of the day; same picks as /today/), six feature cards (Bot Checkup, Jobs to try, Latest in AI, Guides, Instruction writer, AI pricing; counts from data), one newsletter form. Advertise in footer only.
- Daily edition moved to `/today/` (td-date heading, streak, job, tried-it, app picker); archive at `/today/archive/`; dated pages + /today/feed.xml unchanged; nav Today -> /today/. No URL removed.
- `/news/`: one-line intro, "About this page ⓘ" popover (stats, category counts, RSS, price table, how we measure, New to AI agents? links), dismissible "Short on time? See Today's 3 changes" pill; chips + top cards on the first screen at 1280x800.
- New `scripts/check_today.py` for the routines (checks live /today/ td-date + home box).
- ops/directory-submissions.md and ops/community/ untracked + gitignored (local copies kept; still in public git history).
- Deployed: local main `9d42fd71`, publish `8e5caa78` (`3035b4bb..8e5caa78`), Actions run 44771304922 succeeded (merge run 44771136754 also succeeded, finished before deploy). Live check: scripts/check_today.py OK (Friday, Nov 20); /, /today/, /today/archive/, /news/, /today/feed.xml, /today/2026-11-19/ all 200; /news/ About popover opens (aria-expanded true). Screenshots previews/live-2026-11-20/.

## 2026-11-20 (midday trending, ~12:40 PM CT)
- Added `check-on-every-package-and-chase-the-late-ones` (shopping, Easy): bot finds shipping emails, opens each carrier's tracking page, sorts on-time / stuck / delivered, drafts a note to the store for late or missing ones and asks first. 5 sources (2 X): TechRadar Gemini Tasks hands-on (2026-11-20), X @silentguyy66 2123062451214180667 (48 likes / 1 repost / 30 bookmarks / 1,114 views, measured 2026-11-20), Bot Shelf Package Tracker template, Grok Bot Templates Order Concierge, X @lutefiskguy.
- Added `keep-hidden-instructions-in-email-from-steering-your-bot` (inbox, Easy): prompt-injection safety for bots that read mail and browse, with a standing rule, setup and a safe self-test. 4 sources (1 X): Grok Bot security docs, Meta "How We Built Safety Into Muse", Get Personal AI Agents explainer, X @jwilkes (Inbox Sentry, 12 views). Popularity null.
- Added `rebook-your-clients-after-a-surprise-schedule-change` (business, Medium): bot reads past visits, offers each client a slot that fits their usual day/time, updates the calendar on "yes", sends evening reminders. 3 sources (2 X): X @ShuiCohen 2122744219592786291 (2 likes / 62 views; ~70 salon clients rebooked in about an hour), Reddit r/SaaS salon/barber WhatsApp booking thread, X @lukesammons.
- Extended `rebook-a-delayed-flight` (+rental car held by a Grok Bot call from the plane, + watch-out), `pay-with-a-single-use-virtual-card` (+Grok Bot purchase passkeys: X @alexmichael 219 likes / 11,063 views + Up to Speed with AI; + watch-out), `book-an-appointment-with-an-ai-agent` (+Clinic Desk calls), and X-only `prescription-ready-and-time-to-leave` (+Gemini Apps Help Gmail monitors, +Engadget travel-time check, + watch-out).
- Refreshed 59 X posts (raw research/x_trending_measure_2026_11_20.json.txt, local only) and 64 community stats (42 HN, 22 GitHub; research/refresh_community_2026_11_20.py). data/today.json untouched; today's job of the day unchanged.
- Source mix: 140 use cases, 631 source links, X 100/631 = 16%; X-only use cases 1. Validate 0 errors; build 217 pages; check_links 19,306 links, 0 broken internal.
- Feedback: no BotsDoThat mentions found. 7 BACKLOG notes + skips under "Midday trending 2026-11-20".
- Deployed: local main `7867e213`, publish `c9426bd4` (`8e5caa78..c9426bd4`), Actions run 44794284594 succeeded; live: the 3 new pages, pay-with-a-single-use-virtual-card and prescription-ready-and-time-to-leave all 200 with the new text; /use-cases/ lists the new entries; /today/ job of the day unchanged (ask-your-bot-where-you-put-things).

## 2026-11-20 PM news run (~2:30 PM CT)
- Added 8 items: **grok-bot-quickbooks** (2026-11-20, notable, feature; @bot 2123840024747946383 + TeslaNorth + Grok Bot changelog), **chatgpt-space-plus** (2026-11-20, notable, feature; ChatGPT release notes + Help Center + Engadget; @ChatGPT 2123850912867471807), **signal-blocks-ai-agent-screenshots** (2026-11-20, notable, industry; Signal blog + Support + The Verge; X @Reuters coverage 2123833793567973717; new NEWS_CO "Signal"), **google-assistant-speakers-gemini-2027** (2026-11-20, notable, industry; 9to5Google + Verge + Android Authority; @GoogleHome 2123839652641796449), **gemini-gif-maker** (2026-11-20, minor, feature; Android Authority + Verge + Gemini Help; @GeminiApp 2123813017855103449), **thinking-machines-inkling-2-mini** (2026-11-20, notable, model release; Thinking Machines + HF blog + Tinker pricing; @thinkymachines 2123871643797995872), **claude-riemann-hypothesis-claim** (2026-11-20, notable, industry; framed as an unverified claim; The Verge + SciAm + Phys.org; X @verge coverage 2123818443862573211), **chatgpt-health-android-dots** (2026-11-19, notable, feature; ChatGPT release notes; @ChatGPT 2123545961381216325).
- No major item. Pricing: no ai-pricing.json change (Inkling 2 Mini Tinker pricing stays outside the table, as with Inkling 2 Small).
- Refreshed X numbers on 60 existing items dated Nov 12 or later (+8 new; 68 posts in one get_posts_by_ids call), measured 2026-11-20T20:32Z (raw research/x_news_measure_2026_11_20_pm.json.txt, local only; apply script research/news_x_2026_11_20_pm.py).
- Today page: data/today.json untouched (no picks override for 2026-11-20). The automatic top 3 for Friday, Nov 20 now = grok-bot-quickbooks, tencent-hy4-open-weights, chatgpt-space-plus (new Nov 20 items outrank the Nov 19 fill-ins). /news/ header unchanged.
- 4 BACKLOG notes + skips under "PM news 2026-11-20".
- Deployed: local main `f4e2b055`, publish `c169a49f` (`c9426bd4..c169a49f`), Actions run 44812620181 succeeded; live /news/ and /today/ show the new items; scripts/check_today.py OK (Friday, Nov 20).
2026-11-21 UX hour pass: home search under Today box; shorter intros (home/checkup/examples/jobs/instructions); /news/ Earlier collapsed; redirects /pricing /jobs /examples /checkup /feed /rss /sitemap; clearer 404; drop dead intro splash; hide Weekly email <420px. publish 3fe498c3 · Actions https://github.com/nik-schultz/agents-on-radar/actions/runs/44922034807

## 2026-11-23 AM news run (~6:40 AM CT; covers Fri Nov 20 PM through Mon Nov 23 AM)
- Added 11 items: **glm-5-4-loop-transformer** (2026-11-23, notable, model release; Z.ai blog + The Next Web; @Zai_org 2124811995912286352; new NEWS_CO "Z.ai"), **openai-perplexity-common-limits** (2026-11-22, notable, industry; OpenAI "Perplexity and Intelligence"; @merettm 2124549218995949967), **meta-wang-superintelligence-essay** (2026-11-22, notable, industry; Al Jazeera + Mashable; @alexandr_wang 2124636606959345776), **riemann-proof-lean-certified** (2026-11-21, notable, industry; Lean community blog + SciAm; @leanprover 2124159121645801562), **together-ai-prompt-leak** (2026-11-21, notable, industry; Together AI blog + Unite.AI; no X block; new NEWS_CO "Together AI"), **google-connected-apps-groceries-taxes** (2026-11-20, notable, feature; blog.google; @NewsFromGoogle 2123863538078773505), **meta-muse-marketplace-listings** (2026-11-20, notable, feature; @Muse 2123885256596193297 + All Things Muse), **perplexity-computer-chromium-extension** (2026-11-20, notable, feature; Fathom; @perplexity_ai 2123896048510996827), **claude-mobile-redesign-computer-use-teams** (2026-11-20, notable, feature; Claude release notes + Verge + Help Center; @daniel__designs 2123860186951516287), **microsoft-copilot-gpt-6-2** (2026-11-20, notable, feature; Microsoft Copilot Blog; no X block), **obsidian-grok-bot-plugin** (2026-11-19, notable, feature, missed on Nov 19; Obsidian Help + GitHub; @obsdmd 2123484964268413341; new NEWS_CO "Obsidian").
- claude-riemann-hypothesis-claim explainer: appended an "Update, Nov 21" sentence pointing to the certification (first sentence unchanged).
- No major item. Pricing: no ai-pricing.json change (GLM-5.4 has no API price yet; Copilot model add is plan-included).
- Refreshed X numbers on 64 existing items dated Nov 13 or later (+9 new; 73 posts in one get_posts_by_ids call), measured 2026-11-23T12:34Z (raw research/x_news_measure_2026_11_23_am.json.txt, local only; apply script research/news_x_2026_11_23_am.py).
- Today page: data/today.json days["2026-11-23"].picks = riemann-proof-lean-certified, google-connected-apps-groceries-taxes, openai-perplexity-common-limits (the automatic order would have led with two "nothing changes today" opinion/safety items by raw views and left out the Friday-afternoon Connected Apps launch). /news/ header unchanged.
- 6 BACKLOG notes + skips under "AM news 2026-11-23".
- Validate 0 errors; build 218 pages; check_links 19,679 links, 0 broken internal; test_today OK; check_today --site site OK (Monday, Nov 23).
- Deployed: local main `634acae2`, publish `700a5809` (`63c8e799..700a5809`), Actions run 45175927167 succeeded; live check: scripts/check_today.py OK (Monday, Nov 23); /news/ shows GLM-5.4; /today/ 200.

2026-11-23 7:25 AM CT site-health check: home 200, /today/ date OK (Mon Nov 23), /today/archive/ 200. No bugs found; no changes made.

## 2026-11-23 (midday trending, ~12:20 PM CT)
- Added `have-your-bot-call-stores-to-check-if-something-is-in-stock` (shopping, Easy): bot rings 3-4 nearby stores one by one after you approve the list and script, asks stock / sizes / price / hold, returns one table. 8 sources (3 X): X @theshaneemoret 2123867445530349870 Home Depot Christmas-tree call (995 likes / 53 reposts / 377 bookmarks / 384,514 views, measured 2026-11-23) + Publix follow-up, X @FlipFlip daily restock calls (33 likes / 12,060 views), Google Shopping Help "Let Google call", Gemini Apps Help calls, Google blog, Digital Trends Pixel Drop, Usecasy ring-round guide.
- Added `run-the-family-secret-santa-with-your-bot` (family, Easy): draw with a proper Secret Santa tool, bot emails picks, forwards wish lists to the right Santa, nudges late ones, you approve every send. 5 sources (2 X): X @sjpusey 2120242786179924472 (4 likes / 3 replies / 114 views), Agents 101 write-up, secretsanta.name MCP server, Reddit r/ChristmasGiftIdeas (4 points / 22 comments), X @oddorithm random-draw test.
- Extended `morning-news-digest` (+@lalovestrump personalized local newsletter, + watch-out), `call-and-book-by-phone` (+Agents In Use 5-venue Christmas party booking, +Usecasy guide, + watch-out). Bug/data: @CtnMcKinley1971 fax post deleted → removed from `have-your-bot-fax-an-office-that-wont-answer`, popularity null.
- Refreshed 60 X posts (raw research/x_trend_2026_11_23.json.txt, local only) and 65 community stats (42 HN, 23 GitHub; research/refresh_community_2026_11_23.py). data/today.json untouched; today's job of the day unchanged (check-on-every-package-and-chase-the-late-ones); today's 2 additions are tomorrow's job candidates.
- Source mix: 142 use cases, 646 source links, X 105/646 = 16%; X-only use cases 1. Validate 0 errors; build 220 pages; check_links 19,863 links, 0 broken internal; test_today OK; check_today --site site OK.
- Feedback: no BotsDoThat mentions found. 7 BACKLOG notes + skips under "Midday trending 2026-11-23".
- Deployed: local main `36fa96ce`, publish `c9134406` (`700a5809..c9134406`), Actions run 45237840133 succeeded; live: both new pages, call-and-book-by-phone (new Agents In Use source) and /today/ all 200; scripts/check_today.py OK (Monday, Nov 23).

## 2026-11-23 PM news run (~2:30 PM CT; covers Mon Nov 23 AM through ~2:30 PM CT)
- Added 9 items, all dated 2026-11-23: **chatgpt-gpt-6-2-chat-tab** (notable, model release; ChatGPT release notes + GPT-6.2 in ChatGPT system card + Exame; @ChatGPT 2124942186425069836), **walmart-agent-gateway-muse-live** (notable, agent launch; The Verge + Unite.AI; X @verge coverage 2124821529750032710), **claude-ship-pr-agents** (notable, agent launch; The Verge + CNA + Numerama; @ClaudeDevs 2124959436640858475), **google-ai-mode-wallet-personal-intelligence** (notable, feature; blog.google; @rmstein 2124933562918908333), **openai-openworks-small-business** (notable, industry; openai.com/openworks + Tech Startups; @OpenAI 2124922133545714160), **grok-oregon-virginia-lawsuits** (notable, industry; Oregon DOJ + CNBC + AP + X Safety statement; X @CNBC coverage 2124846393089012085), **mistral-vibe-pro-free-month-europe** (minor, pricing; @MistralAI 2124905610386780451 + mydealz), **claude-zero-retention-safeguards-beta** (minor, feature; claude.com; @claudeai 2124929944530587712), **gemini-api-file-slicing** (minor, feature; blog.google; @GoogleAIStudio 2124928707529674979).
- No major item (GPT-6.2 itself was the Nov 17 major release; today is its rollout to the ChatGPT Chat tab). Pricing: no ai-pricing.json change (Mistral free month is a promo on a consumer plan not in the table; Gemini file slicing changes tokens billed, not prices).
- Refreshed X numbers on 73 existing items dated Nov 13 or later (+9 new; 82 posts in one get_posts_by_ids call), measured 2026-11-23T20:28Z (raw research/x_news_measure_2026_11_23_pm.json.txt, local only; apply script research/news_x_2026_11_23_pm.py).
- Today page: data/today.json untouched; the AM override picks for 2026-11-23 stay (no item was wrong, no major item arrived). /news/ header unchanged.
- 4 BACKLOG notes + skips under "PM news 2026-11-23".
- Validate 0 errors; build 220 pages; check_links 19,911 links, 0 broken internal; test_today OK; check_today --site site OK (Monday, Nov 23).
- Deployed: local main `81560492`, publish `df1f789b` (`c9134406..df1f789b`), Actions run 45259887773 succeeded; live check: scripts/check_today.py OK (Monday, Nov 23); /news/ shows the GPT-6.2 Chat tab item; /today/ 200.

## 2026-11-24 AM news run (~6:30 AM CT; covers Mon Nov 23 ~2:30 PM CT through Tue Nov 24 ~6:30 AM CT)
- Added 5 items: **meta-muse-uk** (2026-11-24, notable, agent launch; about.fb.com + Guardian + CMA statement + BBC; @Muse 2125111851654815995), **claude-plugins-one-page** (2026-11-23, notable, feature; Claude Help Center + Artificially Nerdy; @claudeai 2124970294523945328), **chatgpt-gpt-5-6-retiring-dec-23** (2026-11-23, notable, feature; 9to5Mac + API deprecations page; @ChatGPT 2124981905380569283), **openai-cisco-shirudo** (2026-11-23, minor, industry; openai.com + Cisco newsroom + GitHub; @OpenAI 2124980590717911527), **gemini-4-neon-workspace-app** (2026-11-23, minor, feature; @OfficialLoganK 2125018427790344654 + ORIENS).
- No major item. Pricing: no ai-pricing.json change (GPT-5.6 retirement is ChatGPT-only; no API shutdown announced).
- google-ai-mode-wallet-personal-intelligence: x block switched from @rmstein to the official @Google post 2124981145922146739 (113,688 views).
- Refreshed X numbers on 71 existing items dated Nov 14 or later (+5 new; 82 posts in one get_posts_by_ids call), measured 2026-11-24T12:33Z (raw research/x_news_measure_2026_11_24_am.json.txt, local only; apply script research/news_x_2026_11_24_am.py).
- Today page: data/today.json days["2026-11-24"].picks = meta-muse-uk, chatgpt-gpt-6-2-chat-tab, claude-plugins-one-page (the automatic #3 was claude-ship-pr-agents, a software-team tool; GPT-6.2 Chat tab never made a Today top 3 because the Nov 23 override was set in the AM run). /news/ header unchanged.
- 3 BACKLOG notes + skips under "AM news 2026-11-24".
- Validate 0 errors; build 220 pages; check_links 19,914 links, 0 broken internal; test_today OK; check_today --site site OK (Tuesday, Nov 24).
- Deployed: local main `64a23ceb`, publish `150b3665` (`df1f789b..150b3665`), Actions run 45394933176 succeeded; live check: scripts/check_today.py OK (Tuesday, Nov 24); /news/ and /today/ show the Muse UK item.

## 2026-11-24 (weekly SEO + AI-answer pass, ~9:30 AM CT)
- New guide **/how-to-use-meta-muse/** (title "How to use Meta Muse: free plan, first job, safe settings", 57 chars; desc 146): answer-first lead (app or muse.ai → sign in with a Meta account → Settings → Permissions "Always ask" → one low-risk job; free with a usage limit, Power $20/mo, Maximum $100/mo; UK launch Nov 24), what Muse is (keeps working after you close the app, own cloud computer, can't see passwords/cards, Connectors), 7 steps + read-only first-job copybox, Free vs Power vs Maximum table (500M / 3B Muse tokens a week, 10 / 20 phone calls a day; extra tokens never expire), permissions explained (read vs write, Ask for some actions vs Always ask, Allow once … Always allow), paying (Link by Stripe one-time card; you're responsible), 9 good first jobs from existing use cases, 6 safety rules (custom connectors not reviewed by Meta, disconnecting isn't forgetting, sent email can't be undone), vs other agents, 8 FAQs (is it free / cost / safe / UK / WhatsApp / buy things / works after closing / stop or delete). Article + FAQPage + HowTo + Breadcrumb JSON-LD. Sources opened today: Meta Help Center (get started, guidance and approval, Connectors, payments, subscriptions, additional tokens, Help Center home) and Meta newsroom UK (Nov 24), Australia (Nov 17), Singapore (Oct 27). Gap: Google autocomplete "how to use meta muse" (agent / spark / desktop / iphone / mac / safely), "is meta muse free / safe / worth it", "meta muse pricing"; WebSearch top 5 = Meta Help Center, DataCamp, getplainenglishai; X: 161 posts in 7 days matching Muse + how to/free (31 today, UK launch day). In NEW_GUIDES (llms.txt), llms-full.txt section, /guides/ Compare list, search index keywords, sitemap, share bar, end-of-page newsletter.
- Internal links to it: /what-can-bots-do/ "Go deeper", personal-agents guide (table row, new lead line, new FAQs), cost guide "at a glance". data/tools.json meta-muse cost note now lists Power/Maximum. data/ai-pricing.json consumer adds Meta Muse (free) / Power $20 / Maximum $100 (Meta Help Center subscriptions page, checked Nov 24).
- /chatgpt-dots-vs-grok-bot-vs-meta-muse/ made more quotable for "ChatGPT dots vs Grok Bot" (not in WebSearch top 5): new "ChatGPT dots vs Grok Bot in one line" paragraph under the lead, new FAQs "ChatGPT dots vs Grok Bot: what's the difference?" and "Is Meta Muse free?"; Muse row fixed (was "Meta's help page doesn't say" for working while away → keeps working after you close the app, per Meta's UK post; asks-first column now lists the Permissions settings); Muse plans in the lead.
- Cost guide: new "Price changes coming" bullet (Gemini 4 Carbon/Argon $2/$10 → $4/$20 on Dec 1, 2026; gemini-2.5-flash billed as 3.5 Flash-Lite from Dec 1; Gemini 3.8 Flash → $1.50/$7.50 on Jan 1, 2027; from Google's pricing page) and Meta Muse in the "agent software" bullet.
- SEO fixes: seo_title on 4 use cases with 71-94 char titles (get-a-meeting-prep-brief-every-morning, book-a-car-service-by-letting-ai-call-the-shops, get-a-daily-training-check-in-from-your-fitness-watch, keep-hidden-instructions-in-email-from-steering-your-bot); /today/ title 67 → 57 chars and edition titles "…: 3 changes, 1 job to try" (Wednesdays were 66); newsletter issue titles drop the "(Weekly #n)" suffix when the subject is over 50 chars (#3 73 → 61, #4 75 → 63); /bot-checkup/ heading order (sample-fix title h3 before the first h2 → p, CSS keeps it bold). robots.txt adds Claude-SearchBot, Perplexity-User, meta-externalagent, DuckAssistBot (all were already allowed by `*`). "Gemini Spark" → "Tasks in Gemini" in the hand-your-most-hated-chores summary and setup (rename confirmed on Google's help in the Nov 18 run; source labels and the WIRED test quote keep the old name).
- Audit (221 indexable pages after the new guide): every page has 1 h1, canonical, valid JSON-LD (about/privacy/disclosure/sponsor-terms have none, as before), description 70-160, title ≤65; heading order clean; sitemap = all indexable pages (220 → 221; /today/2026-11-24/ canonicalises to /today/ by design); robots.txt allows AI crawlers + sitemap; llms.txt/llms-full.txt include the new guide. Page weight: /news/ 427 KB HTML (99 KB gzip on the wire, up from 306/69 KB), /use-cases/ 278 KB (61 KB gzip) → BACKLOG. Live TTFB 0.12-0.16 s on /, /news/, /use-cases/, /ai-agent-examples/, cost guide, personal-agents guide, /today/.
- Pricing: data/ai-pricing.json re-read from every official page on Nov 24 (OpenAI developers.openai.com pricing + batch guide + GPT-Live 1.1 page, Anthropic platform.claude.com pricing, Google aistudio.google.com/docs/pricing, xAI docs models, Groq console models, Mistral pricing + Large 4 post + Voxtral 3 post, Meta Muse Wonder/Ember posts, DeepSeek pricing, claude.com/pricing, gemini.google/subscriptions (Plus $4.99 / Pro $19.99 read from the page HTML), Retell, Bland, Vapi). No API, plan or voice price changed; nothing dropped; all checked_on 2026-11-24. source_url updated to the pages old URLs now redirect to (platform.openai.com → developers.openai.com, docs.anthropic.com → platform.claude.com, ai.google.dev → aistudio.google.com). Retell extras now mention $10 free credits. Scheduled changes re-confirmed: Gemini 4 Carbon/Argon $4/$20 (cached $0.20) from Dec 1; gemini-2.5-flash routed to 3.5 Flash-Lite from Dec 1; Gemini 3.8 Flash $1.50/$7.50 (cached $0.15) from Jan 1, 2027. ChatGPT Go/Plus/Pro and SuperGrok still not shown in page text (stay in not_verified).
- Cloudflare RUM (real browsers, bot=0 and ChromeHeadless excluded), Nov 17 9:00 AM CT to Nov 24 9:00 AM CT: 100 visits / 137 page views (prev. week 54 / 60). Top by page views: / 31, /news/ 28, /ai-agent-examples/ 9, /bot-instructions/ 4, /newsletter/ 3, /chatgpt-agent-mode-is-gone/ 3, /bot-checkup/ 3, share-a-scam-check-bot-with-an-older-parent 3. Referrers (visits): direct 93, facebook.com 4 + m.facebook.com 1, instagram.com 2 (Google 0, Bing 0). Countries: US 49, CN 14, JP 8. Desktop 62 / mobile 38 visits. Busiest day Nov 20 UTC (26 visits). ChromeHeadless (our QA) 17 visits excluded.
- Search Console: still no API access on the box; /workspace/gsc CSV is the old manual export (last row Nov 1).
- AI-answer check (WebSearch tool's engine only): /ai-agent-examples/ #1 for "AI agent examples for everyday life" (quoted) and #5 for "AI agent use cases for everyday people" (was #1 on Nov 17; Meta's agentic-ai-examples page is now #1); cost guide #1 and quoted ($0.01-$5.28) for "how much does it cost to run an AI agent per month". Not in top 5: "how to build an AI agent for beginners" (developer guides), "how to build an AI agent without coding for beginners", "openclaw alternatives", "ChatGPT dots vs Grok Bot", "is Meta Muse free" (Meta Help Center pages; new page minutes old). Google AI Overviews / AI Mode, ChatGPT, Perplexity and Grok were not verified (no signed-in browser session or API for them used in this run).
- Checks: validate 142 use cases / 12 blueprints, 0 errors; build 221 indexed pages; check_links 20,029 links, 0 broken internal; test_today 28 OK; test_bot_builder 38 OK; test_bot_checkup 16 OK; check_today --site site OK (Tuesday, Nov 24).
- Deployed: main 5f41f660, publish 6415b076, Actions 45426477877 success. Live check ~9:32 AM CT: /how-to-use-meta-muse/, /chatgpt-dots-vs-grok-bot-vs-meta-muse/, cost guide, /ai-pricing/, /bot-checkup/, /today/, sitemap.xml, llms.txt, llms-full.txt, robots.txt all 200 with new content; check_today (live) OK.

## 2026-11-24 (midday trending, ~12:20 PM CT)
- Added `let-your-bot-project-manage-your-holiday-dinner` (family, Easy): the bot interviews you, then builds the menu, who's-bringing-what with gaps flagged, an oven timeline that works back from dinner time, a shopping list by aisle and a two-line text per guest; reminders on the day; you approve any order or send. 5 sources (3 X): AI-Empowered Mom four-agent Thanksgiving test (2026-11-22), The Weekend Queue #6 Gemini Tasks Thanksgiving handoff (2026-11-20), X @CatOrman1 2124689497321574804 Muse Instacart (32 likes / 3 replies / 2,197 views, measured 2026-11-24, popularity), X @ErinnFL Grok Bot game plan + timers (11 likes / 307 views), X @WhatPeopleDoAI two-turkey host (126 views).
- Added `have-your-bot-grab-an-earlier-appointment-when-one-opens` (travel, same category as book-an-appointment-with-an-ai-agent; Medium): keep your booking, bot checks for cancellations on a schedule until a stop date, moves you up or asks first, never releases the old slot before the new one is confirmed. 5 sources (2 X): X @LaiskyCai ChatGPT Dots Costco tire slot (5 likes / 552 views), August official article (updated 2026-11-20), X @anuruddh_m 2122374778074038613 August launch (2,075 likes / 508 reposts / 637 replies / 3,658,368 views, measured 2026-11-24, popularity), Reddit r/MetaAI Muse restaurant-cancellation watch (6 points / 4 comments as shown), Muse Task Hub cancellation-watch page.
- Extended `team-of-agents-with-roles` (+@michaelhyunkim three agents from three products coordinating by email, handoff-acknowledged rule; + watch-out) and `keep-prompts-and-context-short` (+@DaveMiz bots re-reading 95k tokens of chat, short note + fresh chat fix; + watch-out). research/trend_2026_11_24.py.
- Refreshed 62 X posts (raw research/x_trend_2026_11_24.json.txt, local only) and 65 community stats (42 HN, 23 GitHub; research/refresh_community_2026_11_24.py). data/today.json untouched; today's 2 additions are tomorrow's job candidates.
- Source mix: 144 use cases, 658 source links, X 112/658 = 17%; X-only use cases 1. Validate 0 errors; build 223 pages; check_links 20,222 links, 0 broken internal; test_today OK; check_today --site site OK.
- Feedback: one outside citation, no feedback: @WestAIcommerce's Chinese daily AI digest (X Article 2125030700240023932, 323 views) credits "botsdothat, 11/22" for the Claude/Riemann story. 6 BACKLOG notes + skips under "Midday trending 2026-11-24".
- Deployed: local main `3aa692c0`, publish `894bdd02` (`6415b076..894bdd02`), Actions run 45459802361 succeeded; live: both new pages, team-of-agents-with-roles and /today/ all 200; scripts/check_today.py OK (Tuesday, Nov 24).

## 2026-11-24 PM news run (~2:30 PM CT; covers Tue Nov 24 ~6:30 AM CT through ~2:30 PM CT, plus Nov 23 items both earlier runs missed)
- Added 9 items: **claude-install-artifacts-as-apps** (2026-11-24, notable, feature; claude.com + release notes + 9to5Mac; @ClaudeDevs 2125315491522650299), **meta-muse-instagram-dms** (2026-11-24, notable, feature; TechCrunch + Verge + Mosseri on Threads; @Muse 2125284171417637002), **claude-skills-over-mcp-tasks** (2026-11-24, notable, feature; claude.com; @ClaudeDevs 2125289794871963935), **claude-monthly-recap-out-of-beta** (2026-11-24, minor, feature; Claude release notes; no X block), **openai-healthcare-responses-api** (2026-11-24, minor, feature; OpenAI API changelog; no X block), **deepmind-humanitys-first-exam** (2026-11-24, minor, industry; blog.google + Kaggle; @kaggle 2125313430303244739), **claude-vp-vnp-proof-claim** (2026-11-23, notable, industry; anthropics/formal-math README + paper + PR #51; no official X post, so no X block), **canva-mcp-open-to-every-agent** (2026-11-23, minor, agent launch; Canva newsroom + TNW + canva.dev; @canva 2124926205313081394), **google-antigravity-carbon-ai-pro** (2026-11-23, minor, feature; 9to5Google; @_mohansolo 2124960419429458207).
- No major item. Pricing: no ai-pricing.json change (healthcare API configs list no new price; Antigravity change is plan access, not a price).
- Refreshed X numbers on 81 existing items dated Nov 14 or later (+6 new; 87 posts in one get_posts_by_ids call), measured 2026-11-24T20:31Z (raw research/x_news_measure_2026_11_24_pm.json.txt, local only; apply script research/news_x_2026_11_24_pm.py).
- Today page: data/today.json untouched; AM override picks for 2026-11-24 stay (meta-muse-uk, chatgpt-gpt-6-2-chat-tab, claude-plugins-one-page; nothing wrong, no major item). /news/ header unchanged.
- 4 BACKLOG notes + skips under "PM news 2026-11-24".
- Validate 0 errors; build 223 pages; check_links 20,264 links, 0 broken internal; test_today OK; check_today --site site OK (Tuesday, Nov 24).
- Deployed: local main `a9292565`, publish `636fa0df` (`894bdd02..636fa0df`), Actions run 45482196316 succeeded; live check: scripts/check_today.py OK (Tuesday, Nov 24); live /news/ shows claude-install-artifacts-as-apps.

## 2026-11-25 AM news run (~6:30 AM CT; covers Tue Nov 24 ~2:30 PM CT through Wed Nov 25 ~6:40 AM CT)
- Added 6 items, all dated 2026-11-24 (no Nov 25 item verified yet): **shellbench-agents-fail-everyday-tasks** (notable, industry; TechCrunch + OpenClaw blog + arXiv; @openclaw 2125326970976366734), **character-ai-chat-sale-ags-object** (notable, industry; California AG + Oregon DOJ + Connecticut AG; no X block, no credible post found), **openai-gpt-6-protein-design** (notable, industry; openai.com; @OpenAI 2125334383490105601), **openai-matrix-exponent-nine-fourths** (notable, industry; openai/math GitHub README + paper + Lean scope; no official X post, so no X block), **uk-cma-ai-agent-problem-reports** (minor, industry; GOV.UK CMA), **bytedance-xiaodou-personal-agent-beta** (minor, agent launch; Caixin Global). New NEWS_CO entries: OpenClaw, Character.AI, UK CMA.
- Updated 2 items: `gemini-history-training-controls` (Nov 24 wide rollout, where the switch is, training on by default; + 9to5Google source), `claude-skills-over-mcp-tasks` (file send/save with connectors now rolling out in beta per Nov 24 release notes; + release notes source).
- No major item. Pricing: no ai-pricing.json change (no official price change found; DeepSeek V4.1 Flash move is an OpenRouter route price, not DeepSeek's list price).
- Refreshed X numbers on 87 existing items dated Nov 14 or later (+2 new; 89 posts in one get_posts_by_ids call), measured 2026-11-25T12:30Z (raw research/x_news_measure_2026_11_25_am.json.txt, local only; apply script research/news_x_2026_11_25_am.py). claude-install-artifacts-as-apps @ClaudeDevs is now 59.5K likes / 7.1M views.
- Today page: data/today.json untouched. Blocker: there are no news items dated 2026-11-25 yet, so the build has no Nov 25 edition and /today/ + the home Today box keep showing Tuesday, Nov 24 (with the "isn't in yet" note); check_today --site site reported STALE. The PM run should add Nov 25 items, which creates the edition automatically. /news/ header unchanged.
- 4 BACKLOG notes + skips under "AM news 2026-11-25".
- Validate 0 errors; build 223 pages; check_links 20,293 links, 0 broken internal; test_today OK.

- Deployed: local main `610a5308`, publish `af9d6231` (`636fa0df..af9d6231`), Actions run 45614919100 succeeded; live /news/ shows shellbench-agents-fail-everyday-tasks. Live scripts/check_today.py: STALE (still Tuesday, Nov 24) on first check and again after a 2-minute wait — blocker, expected until a Nov 25 item exists (see Today page note above).


## 2026-11-25 Today quiet-day edition fix (~6:42 AM CT)
- Today editions no longer require a news item dated that weekday. On a quiet weekday, /today/ and the home Today box now show that day's dated edition, filled from the newest earlier items with their own date labels. Never invent items. Weekends still show Friday. Past quiet weekdays are not created retroactively; first_edition stays null, so edition numbers stay off.
- scripts/today.py `edition_dates` always includes `latest_edition(today)`; optional `first_edition` fills every weekday from launch; `days[]` overrides still create an edition. pick_three and job-of-the-day fallbacks unchanged. Tests added in test_today.py (quiet day with no items dated today, weekend Friday with no Friday items, override day, first_edition, built page).
- Validate 144 use cases / 12 blueprints, 0 errors; build 223 indexed pages; check_links 20,276 links, 0 broken internal; test_today 33 OK; test_bot_builder 38 OK; test_bot_checkup 16 OK; check_today --site site OK (Wednesday, Nov 25).
- Deployed: local main `f7ab976b`, publish `32bc5293` (`af9d6231..32bc5293`), Actions run 45616235215 succeeded; live scripts/check_today.py OK (Wednesday, Nov 25) on the first check; /today/, /today/2026-11-25/, and the home Today box show Nov 25; the three stories are Nov 24 items labeled "From Nov 24, 2026"; no "isn't in yet" note.

## 2026-11-25 Site health check (~7:21 AM CT)
- check_today.py OK (Wednesday, Nov 25); home 200; /today/archive/ 200. No fixes or deploy this run; improvement deferred (the 6:42 AM Today fix already shipped).

## 2026-11-25 (weekly SEO run, content half, SEO agent, ~10:30 AM CT)
- Cloudflare RUM via the Cloudflare connector (real browsers, bot=0 and ChromeHeadless excluded; same GraphQL as scratch/seo1117/rum.py), Nov 18 10:00 AM CT to Nov 25 10:00 AM CT: undimensioned total 80 visits / 120 page views; the per-day, per-referrer and per-device breakdowns each sum to 102 visits / 140 page views (adaptive sampling; both reported as returned). Top by page views: / 31, /news/ 30, /ai-agent-examples/ 11, /chatgpt-agent-mode-is-gone/ 4, /bot-instructions/ 4, /how-to-use-tasks-in-gemini/ 3, /bot-checkup/ 3, share-a-scam-check-bot-with-an-older-parent 3. Referrers (visits): direct 93, www.facebook.com 4 + m.facebook.com 1, chatgpt.com 2, instagram.com 2 (Google 0, Bing 0; botsdothat.com 38 page views internal). Countries: US 50 visits, CN 14, JP 9. Desktop 64 / mobile 38 visits. Busiest day Nov 20 (26 visits). ChromeHeadless (QA) 17 visits excluded.
- GSC (read on screen by the parent run today): Nov 17-23 0 clicks / 25 impressions / avg pos 25.4 (33 the week before, 265 the week before that); "bot instructions" pos 13 is the only near-page-1 query; indexing (as of 11/15) 167 indexed, 21 not (14 discovered-not-indexed).
- Research: Google autocomplete "chatgpt dots" (for plus users / vs muse / price / plus plan / reddit / review / vs grok bot), "how to use chatgpt dots" (for free / in india / on iphone / how to access chatgpt dots); "hermes agent telegram" (setup / vs discord / threads / alternative / topics / group / group chat / messaging gateway stopped / bot); also checked "how to use grok bot", "is grok bot free", "how to use claude cowork", "is claude cowork free", "hermes agent free", "ai agent instructions" (template / best practices / example / generator). X recent counts (7 days, x get_posts_counts_recent): "chatgpt dots" OR (dots chatgpt plus) 2,416 posts (1,221 on Nov 20, Plus rollout news); "hermes agent" telegram 161. WebSearch top 5: dots = OpenAI Help Center, AgentRiot, ChatGPT Learn, The Verge, Engadget (news, no beginner how-to with plan table + safety); Hermes Telegram = Hermes docs x3, hermesagent101.dev, GitHub plugin.yaml (no beginner guide with safety rules). Grok Bot how-to skipped this week (official x.ai docs hold all top 5); Claude Cowork next candidate.
- New guide **/how-to-use-chatgpt-dots/** (title "How to use ChatGPT dots: who gets it, setup, first job", 54 chars; desc 145): answer-first lead (chatgpt.com/dots → setup → Custom rules → read-only first job; Pro + gradual Plus rollout, 18+, not EU/EEA/UK/Switzerland; Business; not on free), what a dot is, 7 steps + read-only first-job copybox, who-gets-it table (Plus/Pro/Business Standard/Business Premium/Enterprise; Plus $20 and Pro from $100 as reported by The Verge Nov 20; Enterprise no fee through Jan 13, 2027), the 4 Custom rules choices, 5 first-job groups (links to 9 use cases incl. low-inbound teach-your-bot-to-remember-what-works), 6 safety rules, vs other agents, 8 FAQs (free? Plus? cost? why don't I see it? UK/EU? vs ChatGPT? text/call/email? stop/delete). Article + FAQPage + HowTo + Breadcrumb JSON-LD. Sources opened today: OpenAI Help "Getting started with your dot" (updated ~Nov 24), ChatGPT Learn "Meet dots", The Verge Nov 20.
- New guide **/hermes-agent-telegram-setup/** (title "Hermes Agent Telegram setup: step by step, safely", 49 chars; desc 152): answer-first lead (Create with QR, or @BotFather /newbot + @userinfobot + hermes gateway setup + hermes gateway), why, 7 steps, terminal copybox + read-only first-job copybox, Telegram commands table (/new, /stop, /approve /deny, /model, /sethome, /usage), groups (privacy mode, remove and re-add, admin, require_mention), 5 first jobs (turn-voice-memos-into-notes-and-tasks, turn-your-booking-emails-into-one-trip-sheet, let-ai-agents-dig-through-public-data-for-your-hobby, teach-your-bot-to-remember-what-works, back-up-your-ai-agent...), 6 safety rules, vs agent apps, 8 FAQs. Article + FAQPage + HowTo + Breadcrumb JSON-LD. Sources opened today: Hermes docs Telegram setup and Messaging gateway (+ existing quickstart, cron, security, Nous Portal links).
- Both in NEW_GUIDES (llms.txt), llms-full.txt sections, /guides/ Compare list, search index keywords, sitemap, share bar, end-of-page newsletter.
- Internal links to them: /what-can-bots-do/ "Go deeper", /bot-instructions/ intro, /use-cases/ and /ai-agent-examples/ cross-pointer lines, personal-agents guide (dots row, one-liner, free-agent FAQ), Meta Muse guide compare, Hermes install guide (chat apps rule), /ai-agent-examples/ "best AI agent" FAQ, each other, and a one-line note on every use case listing the chatgpt-dots or hermes-agent tool.
- Accuracy (dots now beyond Pro): personal-agents guide lead, one-liner, table row, 2 FAQs, pick FAQ updated to Pro + gradual Plus rollout + Business Standard/Premium + Enterprise (OpenAI Help Center, checked Nov 25); data/tools.json chatgpt-dots cost string updated likewise (shown as tool-cost on use cases).
- /bot-instructions/ ("bot instructions" pos 13): title "Bot instructions: free AI agent instructions builder" (52 chars), desc leads with "Free bot instructions builder … AI agent instructions" (149), new answer-first paragraph above the builder defining bot instructions / AI agent instructions with links to the 6-part template and the agent setup guides. Builder (bot_builder.py, H1, FAQ) unchanged.
- Calendar item from the Nov 24 Tuesday slot ("consolidate /use-cases/ vs /ai-agent-examples/ cross-pointers") wasn't in the Nov 24 entry, so done here: /use-cases/ now explains it's the search/filter page and points to the one-page overview; /ai-agent-examples/ explains it's the overview and points to the filterable list, both with links to the agent setup guides.
- Outreach drafts P-R appended to ops/launch_drafts.md (gitignored; nothing sent or posted): P email to support@hermesagent101.dev (Telegram lesson: group privacy mode + Create with QR), Q submission issue to cszach/awesome-muse (Meta Muse how-to), R suggestion issue to cubxxw/awesome-personal-agent-practices (dots + Hermes Telegram guides).
- AI-citation check (WebSearch tool's engine only, ~10:40 AM CT): /ai-agent-examples/ #1 and quoted for "AI agent examples for everyday life". Not in top 5: "bot instructions" (BoodleBox, ChatBento, boti.bot, Social Intents, Microsoft Learn), "how to use meta muse" (3 Meta Help Center pages, Engadget, DataCamp), "how much does it cost to run an AI agent per month" (Heyron, BuiltWithAgents, goremy, Control Plane, Atlas; our cost guide was #1 on Nov 24, so this engine's results move day to day), "openclaw alternatives" (kaxo, Voyager, Lindy, Neuor, Hostinger), "how to use chatgpt dots" (ChatGPT Learn x3, OpenAI Help, chatgpt.com features; page minutes old), "hermes agent telegram setup" (Hermes docs x2, Hermes GitHub, DEV, hermesagent101; page minutes old). Google AI Overviews / AI Mode, ChatGPT, Perplexity and Grok were not verified (no signed-in browser session or API used).
- Checks: validate 144 use cases / 12 blueprints, 0 errors; build 225 indexed pages; check_links 20,494 links, 0 broken internal; test_bot_builder 38 OK; test_today 33 OK; test_bot_checkup 16 OK; check_today --site site OK (Wednesday, Nov 25).
- Deployed (~10:36 AM CT, no other run in progress, remote main was 32bc5293): local main `ad8d5271`, publish `000f4c95` (`32bc5293..000f4c95`), Actions run 45655627914 succeeded; live /how-to-use-chatgpt-dots/, /hermes-agent-telegram-setup/, /bot-instructions/ (new title), /use-cases/, /ai-agent-examples/, personal-agents guide, Hermes install guide, /what-can-bots-do/, /guides/, llms.txt, llms-full.txt, sitemap.xml all 200 with the new content; live check_today OK.

## 2026-11-25 (midday trending, ~12:25 PM CT)
- Added `plan-gifts-for-everyone-on-your-list-and-hit-the-order-by-dates` (shopping, Easy): bot suggests 2-3 ideas per person within budget, keeps one ordered / arrived / wrapped / given tracker with a running total, notes order-by dates with reminders 3 days before, and sends a weekly "still to buy" note; you buy everything yourself (kept to planning, not deal-hunting). 6 sources (2 X): X @ShannonMFHill 2125270546728485229 first Grok Bot gift-list organizer (15 likes / 6 reposts / 4 replies / 400 views, measured 2026-11-25, popularity), BAARP gift-list-and-budget guide (2026-11-09), todo.is gift-list prompt page, Grokbot Agents holiday gift-list template (updated 2026-11-10), X @BurnsZA (29 views), Reddit r/Gifts gift-idea tracking thread (1 point / 54 comments as shown).
- Added `set-up-a-talk-to-it-bot-for-a-parent-who-finds-typing-hard` (family, Easy): set a parent up during a holiday visit with a voice-first assistant on their own phone (Muse voice, ChatGPT Voice, Gemini Live), practise their real backlog, sticky-note safety rules, ask-before-send/pay/sign. 5 sources (1 X): X @evrgn11112231 2125399400427962776 Muse for his mom's non-profit budget report, then his dad with arthritis (262 likes / 9 reposts / 8 replies / 52 bookmarks / 16,156 views, measured 2026-11-25, popularity), Ask It Simply one-visit setup guide, Future Leaders in AI parent guide (AARP + FBI figures), Meta newsroom Muse voice, OpenAI Help ChatGPT Voice.
- Extended `remove-your-number-from-people-search-sites` (+@ScottyBeamIO three agents cleared 14 sites, re-check every 3 months; + watch-out), `keep-hidden-instructions-in-email-from-steering-your-bot` (+Clam AI Product Hunt #3 Nov 24, 184 upvotes / 13 comments, per-agent plain-English Gmail rules; + watch-out), `team-of-agents-with-roles` (+Agent Relay family Thanksgiving channel blog, +AI with Remy OpenPod note; + watch-out on which agents reply on their own), `plan-a-trip-itinerary` (+AIvsTool timed Thanksgiving-drive test; + time-zone watch-out), `turn-your-booking-emails-into-one-trip-sheet` (+GPT Dot 54-trip travel page). research/trend_2026_11_25.py.
- Refreshed 66 X posts (64 existing + 2 new; raw research/x_trend_2026_11_25.json.txt, local only) and 65 community stats (42 HN, 23 GitHub; research/refresh_community_2026_11_25.py, browser-use re-measured after a timeout). data/today.json untouched; today's 2 additions are tomorrow's job candidates.
- Source mix: 146 use cases, 675 source links, X 116/675 = 17%; X-only use cases 1. Validate 0 errors; build 227 pages; check_links 20,684 links, 0 broken internal; test_today OK; check_today --site site OK.
- Feedback: one outside citation, no feedback: @yu_luo26312's Chinese daily AI brief (X 2125393672229491197, 652 views) lists "botsdothat" as a cross-check source and calls Claude Ship "botsdothat 趋势第 2". 6 BACKLOG notes + skips under "Midday trending 2026-11-25".
- Deployed (~12:33 PM CT, no other run in progress, remote main was 000f4c95): local main `fe5c5d5a`, publish `9c9c1a3b` (`000f4c95..9c9c1a3b`), Actions run 45676300653 succeeded (36s); live: both new pages, remove-your-number-from-people-search-sites and /today/ all 200; scripts/check_today.py OK (Wednesday, Nov 25).

## 2026-11-25 PM news run (~2:35 PM CT; covers Wed Nov 25 ~6:40 AM CT through ~2:40 PM CT, plus Nov 24 and one Nov 16 item earlier runs missed)
- Added 8 items: **chatgpt-codex-shared-usage-limits** (2026-11-25, notable, pricing; The Verge + OpenAI Help Center + TechCrunch; @thsottiaux 2125284868414394550), **gemini-guided-vision-ios** (2026-11-25, notable, feature; @GeminiApp 2125685936344236471 + Google blog Android launch), **openai-private-inference-alpha** (2026-11-25, minor, feature; The Next Web + openai.com Private Intelligence; @sama 2125638790593274259), **perplexity-time-machine-api** (2026-11-25, minor, feature; Unite.AI; @perplexitydevs 2125676416834605488), **grok-bot-1-3-restock-alerts** (2026-11-24, notable, feature; x.ai Grok Bot changelog v1.3.0; @elonmusk 2125464682580623467 Black Friday post as founder fallback), **google-workspace-agents-must-use-mcp** (2026-11-24, notable, industry; Workspace Updates + Google for Developers usage tiers + AI Tools Addendum; no official X post, so no X block), **cognition-swe-2-1** (2026-11-24, minor, model release; cognition.com + Devin docs; @cognition 2125305349414523061), **gemini-regional-voices** (2026-11-16, minor, feature; blog.google + 9to5Google; @GeminiApp 2125629066006950339 posted Nov 25).
- No major item. Pricing: no ai-pricing.json change (ChatGPT/Codex change is plan allowance, not a model price; SWE-2.1 is a Cognition/Devin price, not a table provider; Perplexity Time Machine has no surcharge).
- Refreshed X numbers on 89 existing items dated Nov 14 or later (+7 new; 96 posts in one get_posts_by_ids call), measured 2026-11-25T20:37Z (raw research/x_news_measure_2026_11_25_pm.json.txt, local only; apply script research/news_x_2026_11_25_pm.py).
- Today page: data/today.json untouched (no override exists for 2026-11-25; nothing wrong, no major item). The first Nov 25 items now fill the automatic edition: chatgpt-codex-shared-usage-limits, gemini-guided-vision-ios, openai-private-inference-alpha (impact ranking), replacing the Nov 24 fill-ins. /news/ header unchanged.
- 4 BACKLOG notes + skips under "PM news 2026-11-25".
- Validate 0 errors; build 227 pages; check_links 20,706 links, 0 broken internal; test_today OK; check_today --site site OK (Wednesday, Nov 25).
- Deployed: local main `a0e63c69`, publish `3120e472` (`9c9c1a3b..3120e472`), Actions run 45696981474 succeeded; live scripts/check_today.py OK (Wednesday, Nov 25) on the first check; live /news/ shows chatgpt-codex-shared-usage-limits.

## 2026-11-26 AM news run (~6:30 AM CT, Thanksgiving; covers Wed Nov 25 ~2:40 PM CT through Thu Nov 26 ~6:30 AM CT)
- Quiet holiday morning. Checked openai.com/news + API changelog, anthropic.com/news, blog.google Gemini + Gemini API changelog, x.ai/news + docs.x.ai release notes, mistral.ai/news, DeepSeek updates, groq.com/blog, TechCrunch, The Verge, SiliconANGLE, 9to5Google, CNBC, and X (official accounts + product search). No new model release or agent launch from a major lab.
- Added 2 items: **chatgpt-gpt-6-2-billing-fix-banked-reset** (2026-11-26, notable, pricing, OpenAI; TechRadar + Notebookcheck + OpenAI Help banked resets; @thsottiaux 2125784147889393806, 14.6K likes / 3.4M views), **gemini-for-home-nov-25-update** (2026-11-25, minor, feature, Google; Google Home release notes + 9to5Google; @9to5Google 2125708656805040147 as coverage, no official post found).
- No major item. Pricing: no ai-pricing.json change (the GPT-6.2 fix changes ChatGPT/Codex plan allowance burn, not API token prices).
- Refreshed X numbers on 96 existing items dated Nov 14 or later (+2 new; 98 posts in one get_posts_by_ids call), measured 2026-11-26T12:29Z (raw research/x_news_measure_2026_11_26_am.json.txt plus 4 search dumps x_news_search*_2026_11_26_am.json.txt, local only; apply script research/news_x_2026_11_26_am.py).
- Today page: data/today.json untouched. Automatic Thursday Nov 26 edition: chatgpt-gpt-6-2-billing-fix-banked-reset (today) + chatgpt-codex-shared-usage-limits and gemini-guided-vision-ios (Nov 25 fill-ins). /news/ header unchanged.
- 2 BACKLOG notes + skips under "AM news 2026-11-26".
- Validate 0 errors; build 227 pages; check_links 20,705 links, 0 broken internal; test_today OK; check_today --site site OK (Thursday, Nov 26).
- Deployed: local main `51fd9aae`, publish `0ca7e23a` (`3120e472..0ca7e23a`), Actions run 45820296895 succeeded; live scripts/check_today.py OK (Thursday, Nov 26) on the first check; live /news/ shows the GPT-6.2 billing item.

## 2026-11-26 site health check (~7:20 AM CT)
- Live home and /today/archive/ return 200; check_today.py OK (Thursday, Nov 26). No bugs found; no site changes or deploy this run.

## 2026-11-26 (weekly newsletter routine) — BotsDoThat Weekly #6
- Web issue: https://botsdothat.com/newsletter/2026-11-26/ (also on /newsletter/ and /newsletter/feed.xml). Subject: "Secret Santa, gift lists and a ChatGPT limits change" (52 chars). Preview: "This week's biggest AI changes in plain words, the four jobs of the day, and four more problems to hand to AI, each with a prompt to copy." sent_on null.
- Built from this week's Today editions (Mon Nov 23 - Thu Nov 26; same picks as the live /today/YYYY-MM-DD/ pages). Today line: one sentence pointing to /today/ ("about 3 minutes", the site's own wording).
- Biggest changes: `chatgpt-gpt-6-2-billing-fix-banked-reset` (Nov 26), `chatgpt-codex-shared-usage-limits` (Nov 25), `chatgpt-gpt-6-2-chat-tab` (Nov 23), `google-connected-apps-groceries-taxes` (Nov 20, in Monday's edition), `gemini-guided-vision-ios` (Nov 25), each with a one-line "what it means" note and its source.
- Jobs of the day: Mon `check-on-every-package-and-chase-the-late-ones`, Tue `have-your-bot-call-stores-to-check-if-something-is-in-stock`, Wed `let-your-bot-project-manage-your-holiday-dinner`, Thu `plan-gifts-for-everyone-on-your-list-and-hit-the-order-by-dates`.
- Items ("Four more problems to hand to AI this week"): `run-the-family-secret-santa-with-your-bot` (added Nov 23), `set-up-a-talk-to-it-bot-for-a-parent-who-finds-typing-hard` (Nov 25), `have-your-bot-grab-an-earlier-appointment-when-one-opens` (Nov 24), `keep-hidden-instructions-in-email-from-steering-your-bot` (Nov 20). All have copy-paste prompts from use-cases.json; none repeat issues 1-5 or this week's jobs of the day. New page: `/how-to-use-chatgpt-dots/` (guide added 2026-11-25). Watch-out: `shellbench-agents-fail-everyday-tasks` (Nov 24, TechCrunch) under "One thing to keep in mind". Holiday angle comes from the real data (Today jobs, Secret Santa, holiday visit). No time-saved claims; the only numbers are from the cited sources.
- Data model: newsletter.json issues now take optional `today_line`, `changes` [{id, note}], `jobs_of_day` [{date, slug, note}], `items_label` (+ `changes_label` / `jobs_label`). Rendered by build.py (`nl_week_html`) and scripts/newsletter_email.py; validate.py now checks newsletter slugs/news ids. Issues 1-5 render unchanged (issue #5 body byte-identical to live). CSS: `.nl-list`, `.nl-today`, `.nl-items-label`.
- Sponsor check (~9:20 AM CT): the Stripe connector (user-Stripe) is connected but only exposes "Missed Inbox sandbox" (acct_1UeNyn8VK0ddzuoD, test mode); the live BotsDoThat account isn't in the session, so paid bookings couldn't be verified (no browser or side route used). No paid booking confirmed, so house ad to /advertise/ with FIRST2.
- Email files: ops/newsletter/issue-6-email.html, issue-6-email-body.html, issue-6-meta.txt (scripts/newsletter_email.py 6). Header image https://botsdothat.com/assets/img/email-header.png. Sign-off "See you next Thursday, BotsDoThat"; footer hello@botsdothat.com; "Talk soon" absent (grep). Nothing emailed. Kit not touched (Kit draft is a separate step).
- Checks: validate 146 use cases / 12 blueprints 0 errors; build 228 indexed pages; check_links 20,784 links, 0 broken internal; test_today 33 OK; test_bot_builder 38 OK; test_bot_checkup 16 OK; check_today --site site OK (Thursday, Nov 26).
- newsletter issue ready, waiting on Nik's send approval
- Send needs only Nik's yes in chat; one yes covers this issue only.
- Deployed (~9:35 AM CT, no other deploy running, remote main was 0ca7e23a): main 2d64c7c0 / publish 364f3c16 (`0ca7e23a..364f3c16`) / Actions 45848881772 (success). Live: /newsletter/2026-11-26/, /newsletter/, /newsletter/feed.xml all 200 with issue #6; header image 200.

## 2026-11-26 (midday trending, ~12:20 PM CT, Thanksgiving)
- Added `have-your-bot-build-your-holiday-card-list-and-find-missing-addresses` (family, Easy): the bot gathers addresses from last year's list, contacts and (read-only, if allowed) emails and texts, merges them into one sheet, flags missing or doubtful rows without "fixing" them, drafts "what's your address?" notes for you to send, and exports a CSV or label PDF. 5 sources (1 X): Khe Hy Substack (2026-11-19, ChatGPT dot + iMessage + Notion → Shutterfly CSV), X @rpeacock75 2124143286042448161 (6 likes / 2 replies / 343 views, measured 2026-11-26, popularity), Every Prompt Grok Bot card-list/label template, Picpost holiday page (AI-assistant list prompt; send by Dec 11), Banjos address-request workflow.
- Added `get-a-leave-time-check-before-a-long-holiday-drive` (travel, Easy): best and backup departure windows from typical holiday traffic, the weather along the route and the passes to check on 511/DOT, stops every ~2 hours, and a morning-of "go, shift, or wait" recheck; you still check the live road report. 6 sources (1 X): X @BrianRoemmele 2125656949043913179 Drive Window Grok Bot (13 likes / 3 reposts / 9 bookmarks / 4,645 views, measured 2026-11-26, popularity), Google blog Maps holiday traffic trends (2026-11-16; trip home before noon or after 3 p.m. Sunday), Willamette News Practical AI Thanksgiving drive + TripCheck (2026-11-16), Navi, Musecases shared Muse prompt, GitHub nicglazkov/commutescout (6 stars).
- Extended `team-of-agents-with-roles` (+MyClaw 3.0 Product Hunt #1 Nov 25, 334 upvotes / 61 comments; +@leodev one agent per project + chief of staff, 250 likes / 22,799 views; + watch-out), `hire-a-chief-of-staff-bot` (+Airbot Product Hunt #2, 294 upvotes / 64 comments; + watch-out), `call-and-book-by-phone` (+Hai Product Hunt #8, 108 upvotes / 16 comments; +@AmineTX first repair shop hung up on the AI; + watch-out), `schedule-bots-without-burning-tokens` (+@irongiantXBT event router instead of polling; + watch-out), `teach-your-bot-to-remember-what-works` (+@choopyplug1 playbook after every job). research/trend_2026_11_26.py.
- Refreshed 66 X posts (+2 new; raw research/x_trend_2026_11_26.json.txt and x_trend_cand_2026_11_26.json.txt, local only) and 65 community stats (42 HN, 23 GitHub; research/refresh_community_2026_11_26.py). data/today.json untouched; today's 2 additions are tomorrow's job candidates.
- Source mix: 148 use cases, 693 source links, X 122/693 = 18%; X-only use cases 1. Validate 0 errors; build 230 pages; check_links 20,986 links, 0 broken internal; test_today OK; check_today --site site OK.
- Feedback: no mentions of botsdothat found (X 0, HN 0, Reddit blocked 403, web search only our own pages). 6 BACKLOG notes + skips under "Midday trending 2026-11-26".
- Deployed (~12:31 PM CT, no other run in progress, remote main was 364f3c16): local main `43bf058a`, publish `58233d87` (`364f3c16..58233d87`), Actions run 45876420178 succeeded; live: both new pages, team-of-agents-with-roles and /today/ all 200; scripts/check_today.py OK (Thursday, Nov 26).

## 2026-11-26 PM news run (~2:30 PM CT, Thanksgiving; covers Thu Nov 26 ~6:30 AM CT through ~2:30 PM CT)
- Quiet holiday afternoon. Checked openai.com/news, anthropic.com/news, x.ai/news + Grok Bot changelog, blog.google / Gemini release notes, DeepSeek API changelog, Mistral, daily round-ups (The Neuron, TopFive, AI.info, Syntorak), TechCrunch/Verge/AppleInsider coverage, and X (official lab accounts since 12:00Z: only a @GeminiApp oven-planner showcase). No new model release or agent launch from a major lab.
- Added 2 items: **openclaw-2026-11-10-deep-research-knowledge** (2026-11-25, notable, feature, OpenClaw; release notes + GitHub release + guides; @openclaw 2125591827600531554, 379 likes / 33 reposts / 37,102 views), **apple-pulls-minimax-talkie** (2026-11-25, notable, industry, MiniMax; AppleInsider + SCMP + TBIJ; @appleinsider 2125832007322075363 as coverage, 4 likes / 0 reposts / 4,469 views; no outlet or official post with more engagement found).
- No major item. Pricing: no ai-pricing.json change (no official price change; tracker-site router prices skipped).
- Refreshed X numbers on 98 existing items dated Nov 14 or later (+2 new; 100 posts in one get_posts_by_ids call), measured 2026-11-26T20:30Z (raw research/x_news_measure_2026_11_26_pm.json.txt plus search dumps x_news_search_openclaw/talkie_2026_11_26_pm.json.txt, local only; apply script research/news_x_2026_11_26_pm.py). @thsottiaux GPT-6.2 billing post now 17,379 likes / 5.12M views.
- Today page: data/today.json untouched. Thursday Nov 26 edition unchanged (billing fix + Codex shared limits + Guided Vision iOS). /news/ header unchanged.
- 2 BACKLOG notes + skips under "PM news 2026-11-26".
- Validate 0 errors; build 230 pages; check_links 20,999 links, 0 broken internal; test_today OK; check_today --site site OK (Thursday, Nov 26).
- Deployed (~2:40 PM CT, no other run in progress, remote main was 58233d87): local main `202e8c3b`, publish `7e956f6d` (`58233d87..7e956f6d`), Actions run 45891751441 succeeded; live scripts/check_today.py OK (Thursday, Nov 26) on the first check; live /news/ shows both new items.

## 2026-11-27 AM news run (~6:30 AM CT, day after Thanksgiving; covers Thu Nov 26 ~2:30 PM CT through Fri Nov 27 ~6:30 AM CT)
- Quiet holiday morning. Checked openai.com/news RSS, anthropic.com/news, blog.google + DeepMind RSS, x.ai/news, mistral.ai/news, DeepSeek API updates, ChatGPT release notes, daily round-ups (The Neuron, TopFive, AIBriefs, AI.info, Syntorak, AIToolsRecap) and X (official lab/product accounts since 20:00Z Nov 26, @testingcatalog daily brief). No new model release or agent launch from a major lab.
- Added 3 items: **grok-bot-usage-11-percent-routines-50** (2026-11-26, notable, pricing, xAI; @SamSokolin + Tesla North + Lapaas Voice; @SamSokolin 2126027973568466949, 2,936 likes / 216 reposts / 577,361 views), **meta-muse-fca-sandbox-declined** (2026-11-26, notable, industry, Meta; WIRED + The Next Web + Meta UK launch post; @choblin29 2125990634762981749 as coverage, 23 likes / 3 reposts / 1,442 views, no outlet or official post with more engagement found), **obsidian-connectors-every-agent** (2026-11-25, notable, feature, Obsidian; Obsidian Help connectors + GitHub + Hermes Marketplace + Sulat; @obsdmd 2125700941156651151, 18,547 likes / 1,568 reposts / 1,466,632 views).
- No major item. Pricing: no ai-pricing.json change (Grok Bot change is plan allowance, not API token prices; "Grok 4.6 on API Nov 26" aggregator entry is misdated).
- Refreshed X numbers on 100 existing items dated Nov 14 or later (+3 new; 103 posts in two get_posts_by_ids calls), measured 2026-11-27T12:31Z (raw research/x_news_measure_2026_11_27_am.json.txt, x_news_measure2_2026_11_27_am.json.txt, x_news_search_2026_11_27_am.json.txt, local only; apply script research/news_x_2026_11_27_am.py). @thsottiaux GPT-6.2 billing post now 18,982 likes / 6.57M views.
- Today page: data/today.json untouched. Automatic Friday Nov 27 edition (no items dated Nov 27): grok-bot-usage-11-percent-routines-50, meta-muse-fca-sandbox-declined, chatgpt-gpt-6-2-billing-fix-banked-reset (all labeled "From Nov 26, 2026"). /news/ header unchanged.
- 3 BACKLOG notes + skips under "AM news 2026-11-27".
- Validate 0 errors; build 230 pages; check_links 21,020 links, 0 broken internal; test_today OK; check_today --site site OK (Friday, Nov 27).
- Deployed (~6:31 AM CT, no other run in progress, remote main was 7e956f6d): local main `5a64ea7d`, publish `ecc55eee` (`7e956f6d..ecc55eee`), Actions run 45999419709 succeeded; live scripts/check_today.py OK (Friday, Nov 27) on the first check; live /news/ shows all three new items.

## 2026-11-27 AM site-health check (~7:20 AM CT)
- Live home and /today/archive/ return 200; scripts/check_today.py OK (Friday, Nov 27); check_links 21,020 links, 0 broken internal. No bugs found, no deploy; no new improvement this run.

## 2026-11-27 (midday trending, ~12:20 PM CT, day after Thanksgiving)
- Added `turn-a-saved-recipe-video-into-a-grocery-list` (shopping, Easy): the bot pulls ingredients and steps from a saved recipe reel or cooking video, scales them, drops what you have, saves an aisle-sorted list (e.g. Google Keep) and a short credited recipe, marks unclear amounts "check video"; never orders. 8 sources (1 X): Meta UK Muse post (2026-11-23), TechCrunch Muse in Instagram DMs (2026-11-24), Instagram on Threads, MediaPost, gemini.google Android features, Gemini Apps Help (Keep), TheNextGenAI tested Keep prompt (2026-11-19), X @HamonPaulm 2126283373580615788 (17 likes / 3 replies / 15 bookmarks / 943 views, measured 2026-11-27, popularity).
- Added `get-a-short-lesson-every-morning-on-something-you-want-to-learn` (family, Easy): a scheduled 5-15 minute lesson each morning (one idea, one example, one thing to try), a quiz on earlier lessons, a progress note, and a weekly report. 8 sources (3 X): X @parker__conrad 2125722286216949995 daily painting lesson + wallpaper (188 likes / 19 replies / 56 bookmarks / 9,609 views, measured 2026-11-27, popularity), @guidetoaitool tutor template, @SusanVadenMeser daily Grok Bot lesson, OpenAI Help scheduled tasks (opened 2026-11-27), MakeUseOf spaced repetition with Tasks, dusk.bot, FreakyJolly, LinkedIn morning brief + daily lesson.
- Extended `keep-hidden-instructions-in-email-from-steering-your-bot` (+Reddit r/ClaudeCode Notion MCP error payload with hidden upsell instructions; +HN 50658093 58 points / 22 comments; + watch-out), `let-ai-send-emails-for-you` (+Tech Stackups Workspace MCP rule from Feb 1, 2027, public Gmail server can't send; +HN 50653477 408 points / 327 comments; + watch-out), `build-a-second-brain-your-bot-reads` (+Obsidian Help connectors; +@0xAIlabs shared vault with conflicts note and inbox folder; + watch-out), `give-your-agent-its-own-email-address` (+@Yumzlef separate shopping inbox, 3 of 486 emails reached the person), `have-two-ais-check-each-other` (+@_simonsmith OpenRouter second opinions in Muse), `have-your-bot-call-stores-to-check-if-something-is-in-stock` (+@Scott_Weidig). research/trend_2026_11_27.py.
- Refreshed 68 X posts (+2 new = 70 merged; raw research/x_trend_2026_11_27.json.txt and x_trend_cand_2026_11_27.json.txt, local only) and 66 community stats (42 HN, 24 GitHub; research/refresh_community_2026_11_27.py). Biggest moves: n8n-io/nod 3,888→4,231 stars, FrigadeHQ/yogurt 3,663→3,733, JosssphZhou/poki 2,139→2,195, browser-use 122,138→122,221; @GeminiApp Tasks post 3,429→3,455 likes (1,497,153 views). data/today.json untouched; today's 2 additions are Monday's job candidates.
- Source mix: 150 use cases, 718 source links, X 130/718 = 18%; new links 25 (8 X, 32%); non-X share of new + refreshed 83/161 = 52%; X-only use cases 1. Validate 0 errors; build 232 pages; check_links 21,245 links, 0 broken internal; test_today OK; check_today --site site OK (Friday, Nov 27).
- Feedback: no mentions of botsdothat found (X 0, HN 0, Reddit blocked 403). 7 BACKLOG notes + skips under "Midday trending 2026-11-27" (incl. a held-back holiday-returns opportunity for Nik's call).
- Deployed (~12:30 PM CT, no other run in progress, remote main was ecc55eee): local main `b4c1e152`, publish `6aede81a` (`ecc55eee..6aede81a`), Actions run 46049787518 succeeded; live: both new pages, let-ai-send-emails-for-you and /today/ all 200; scripts/check_today.py OK (Friday, Nov 27).

## 2026-11-27 PM news run (~2:30 PM CT, Black Friday; covers Fri Nov 27 ~6:30 AM CT through ~2:30 PM CT)
- Quiet holiday afternoon. Checked openai.com/news RSS (latest Nov 24), anthropic.com/news, blog.google AI RSS (latest Nov 24), x.ai/news, mistral.ai/news, DeepSeek API updates (latest Nov 13), ChatGPT release notes (latest Nov 23), Claude release notes, Gemini release notes, daily/weekly round-ups (The Neuron, Real Python weekly, AI Workshop digest, AIToolsRecap, GetToolRank, Notebookcheck/Trustloud Black Friday price checks), X official lab/product accounts since 12:00Z (only Musk Grok Bot commentary, @Muse Black Friday promo, @OpenAIDevs demo, @MistralAI ranking, @testingcatalog leaks) and X News (last 10h). No new model release or agent launch from a major lab.
- Added 1 item (missed by earlier runs; Real Python's Nov 27 weekly flagged it): **openrouter-drops-providers-prompt-leaks** (2026-11-22, notable, industry, OpenRouter; OpenRouter blog + TNW + TechRepublic + BleepingComputer; @OpenRouter 2124315081899200715, 724 likes / 103 reposts / 197,414 views). Distinct from together-ai-prompt-leak (Nov 21, one provider's own disclosure).
- No major item. Pricing: no ai-pricing.json change (Google AI Pro new-customer Black Friday price not on Google's public page; third-party figure only).
- Refreshed X numbers on 103 existing items dated Nov 14 or later (+1 new; 104 posts in two get_posts_by_ids calls), measured 2026-11-27T20:36Z (raw research/x_news_measure_2026_11_27_pm.json.txt, x_news_measure2_2026_11_27_pm.json.txt, x_news_search_2026_11_27_pm.json.txt and x_news_search_openrouter*_2026_11_27_pm.json.txt, local only; apply script research/news_x_2026_11_27_pm.py). @thsottiaux GPT-6.2 billing post now 19,455 likes / 7.05M views; @obsdmd Obsidian connectors 19,056 likes / 1.54M views.
- Today page: data/today.json untouched. Friday Nov 27 edition unchanged (no major item; new item is dated Nov 22). /news/ header unchanged.
- 2 BACKLOG notes + skips under "PM news 2026-11-27".
- Validate 0 errors; build 232 pages; check_links 21,251 links, 0 broken internal; test_today OK; check_today --site site OK (Friday, Nov 27).
- Deployed (~2:45 PM CT, no other run in progress, remote main was 6aede81a): local main `33308355`, publish `92cd5326` (`6aede81a..92cd5326`), Actions run 46064847494 succeeded; live scripts/check_today.py OK (Friday, Nov 27) on the first check; live /news/ shows the new item.

## 2026-11-30 AM news run (~6:30 AM CT; covers Fri Nov 27 ~2:30 PM CT through Mon Nov 30 ~6:40 AM CT, Thanksgiving weekend)
- Quiet holiday weekend for the big labs: no new model release, price change or major agent launch. Checked openai.com/news RSS + ChatGPT release notes, anthropic.com/news, blog.google RSS + Gemini release notes, x.ai/news, mistral.ai/news, DeepSeek updates, AWS/About Amazon, TechCrunch, CNBC, daily round-ups (AI Briefing Nov 28-30, AI.info Nov 28-30, Digest AI) and X (official lab/product accounts since 20:00Z Nov 27, @testingcatalog).
- Added 6 items: **aws-quick-docs-sheets-slides-proactive** (2026-11-30, notable, feature, Amazon; About Amazon + AWS What's New; @wallstengine 2127358303764406517 as coverage, 174 likes / 24,333 views, no official post with engagement), **google-account-suspensions-sms-verification** (2026-11-29, notable, industry, Google; @NewsFromGoogle 2127222026578563134, 13,729 likes / 1,467 reposts / 2,258,874 views; 9to5Google, Android Authority, Sundar Pichai post), **agentic-black-friday-stripe-shopify** (2026-11-28, notable, industry, Stripe; @ernietedeschi 2126761033972727947, 496 likes / 223,029 views; CNBC, PPC Land), **rocket-vibe-coding-shutdown** (2026-11-28, notable, industry, Rocket; TechCrunch + Inc42 + Moneycontrol; no X block), **anthropic-claude-not-sabotage-overcaution** (2026-11-27, notable, industry, Anthropic; TechCrunch + TNW + Unite.AI; @edwinarbus 2126507795642187855, 3,139 likes / 2,315,103 views), **hugging-face-malicious-gguf-models** (2026-11-27, minor, industry, Hugging Face; Malspark + AI.info; no X block). Added `Stripe`, `Rocket`, `Hugging Face` to `NEWS_CO` in build.py.
- No major item. Pricing: no ai-pricing.json change (Google AI Pro Black Friday price still not on Google's US plans page).
- Refreshed X numbers on 104 existing items dated Nov 14 or later (+4 new; 109 posts read in 12 get_posts_by_ids calls of <=10, since 50-100-id file dumps came back truncated this run), measured 2026-11-30T12:37Z (raw research/x_news_measure_b1..b11_2026_11_30_am.json.txt, x_news_measure2_2026_11_30_am.json.txt and 4 search dumps x_news_search*_2026_11_30_am.json.txt, local only; apply script research/news_x_2026_11_30_am.py). @thsottiaux GPT-6.2 billing post now 19,780 likes / 7.68M views.
- Today page: data/today.json untouched. Automatic Monday Nov 30 edition: google-account-suspensions-sms-verification, agentic-black-friday-stripe-shopify, aws-quick-docs-sheets-slides-proactive (today). /news/ header unchanged.
- 4 BACKLOG notes + skips under "AM news 2026-11-30".
- Validate 0 errors; build 232 pages; check_links 21,253 links, 0 broken internal; test_today OK; check_today --site site OK (Monday, Nov 30).
- Deployed (~6:38 AM CT, no other run in progress, remote main was 92cd5326): local main `43815519`, publish `25678933` (`92cd5326..25678933`), Actions run 46420558080 succeeded; live scripts/check_today.py OK (Monday, Nov 30) on the first check; live /news/ shows the new items.

## 2026-11-30 (midday trending, ~12:50 PM CT)
- Added `find-out-where-your-week-goes-and-what-to-hand-a-bot` (work, Easy): the bot reads one normal week of calendar, sent email and to-dos (read-only), lists repeat jobs with minutes (measured vs estimated), scores them (hours x repeatable x safe to hand off), shows the top 3, then sets up one bot for the job you pick. 8 sources (3 X): Rize Time Audit Playbook (2026-11-17), Charlotte Bjuren AI Time Audit, BuiltWithAgents 2-week audit, Taim.io, InPics 30-day test, X @Bober_smart 2126670330190090508 (107 likes / 5 reposts / 28 replies / 76 bookmarks / 4,380 views, measured 2026-11-30, popularity), @coolerwave (local Hermes summary to save limits and privacy), @mintzdev.
- Added `teach-your-bot-a-job-by-showing-it-once` (work, Easy): record yourself doing a job once (Grok Bot Teach a task, ChatGPT Record & Replay, Claude Record a skill), review the drafted skill, test it safely, then schedule it. 7 sources (0 X): xAI docs, ChatGPT Learn, Claude Help, How-To Geek, Medium (Zoya Vasquez, Nov 13), HN 47353957 (120 / 41), HN 49024620 (88 / 67). Popularity null (no measurable X/Reddit post).
- Extended `plan-gifts-for-everyone-on-your-list-and-hit-the-order-by-dates` (+Reuters Muse gift test via CNBC TV18, +All Things Muse, +@Reuters 13 likes / 33,126 views; + watch-out: 11 checkout dead ends, 2 of 5 on time), `let-ai-agents-dig-through-public-data-for-your-hobby` (+Joshua Wolk dwarf planet candidate, +HN 50693649; + watch-out), `make-a-customer-service-call` (+WRAL Raleigh AI-leasing-assistant eviction stories, +HN 50673521; + watch-out: get promises from a company's AI confirmed by a named person), `ask-your-bot-where-you-put-things` (+Agent Cookbook / Reddit r/AI_Agents forklift RV-unit locator), `weekend-family-activities` (+@bruno_munhoz Muse free family event). research/trend_2026_11_30.py.
- Refreshed 70 X posts (raw research/x_trend_2026_11_30.json.txt and x_trend_cand_2026_11_30.json.txt, local only) and 67 community stats (43 HN, 24 GitHub; research/refresh_community_2026_11_30.py). Biggest moves: n8n-io/nod 4,231 to 5,560 stars, FrigadeHQ/yogurt 3,733 to 3,940, JosssphZhou/poki 2,195 to 2,365, simpsoka/zigzag 1,171 to 1,287; @GeminiApp Tasks post 3,455 to 3,502 likes; earlier-appointment post 2,085 to 2,124 likes.
- Source mix: 152 use cases, 742 source links, X 135/742 = 18%; new links 24 (5 X, 21%); non-X share of new + refreshed 86/161 = 53%; X-only use cases 1. Validate 0 errors; build 234 pages; check_links 21,452 links, 0 broken internal; test_today OK; check_today --site site OK (Monday, Nov 30).
- Feedback: no mentions of botsdothat found (X 0, HN 0, web only our pages; Reddit 403). BACKLOG notes under "Midday trending 2026-11-30".

