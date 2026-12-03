# Midday trending 2026-12-03: extend existing use cases with measured, sourced data.
import json
P='data/use-cases.json'
u=json.load(open(P)); by={x['slug']:x for x in u}
M='2026-12-03'
def add_sources(slug,new):
    x=by[slug]; have={s['url'] for s in x['sources']}
    x['sources']+=[s for s in new if s['url'] not in have]; x['last_checked']=M
def add(lst,item):
    if item not in lst: lst.append(item)

# Anna: a paid family-admin agent (official page + Play listing + Dec 2 X discussion)
add_sources('run-family-logistics-from-the-group-chat',[
 {"label":"Anna, 'What Anna does' (checked 2026-09-16 on the page): a family assistant that follows the email and calendar you connect and turns family information into tasks and events, adds groceries to an online cart that you check out yourself, drafts emails and sends only after you approve; doesn't make phone calls or complete purchases; web, iPhone, Android or WhatsApp; US$20 a month after a 14-day trial","url":"https://www.hianna.ai/what-anna-does","kind":"official"},
 {"label":"Anna Family Assistant on Google Play (updated 2026-11-13): connect Gmail and Google Calendar, follows WhatsApp for school events and action items, 'an excursion email can become a payment task and an event for the trip', invite your partner with one tap","url":"https://play.google.com/store/apps/details?hl=en_US&id=ai.hianna.mobile","kind":"official"},
 {"label":"X post by @BharukaShraddha (2026-12-02): 'The AI agent most people end up paying for probably won't write code. It'll remember the dentist appointment'; parents still pay $20 a month for Anna, which only does family admin: school emails, pickups, the grocery cart, a parent's meds (94 likes / 3 reposts / 20,618 views, measured 2026-12-03)","url":"https://x.com/BharukaShraddha/status/2128137702713545104","kind":"x"}])
add(by['run-family-logistics-from-the-group-chat']['watch_out'],"Paid family agents like Anna (US$20 a month after a 14-day trial) read school emails, calendars and WhatsApp. Its own page says it drafts emails for your OK and leaves the grocery checkout to you, so you still approve every send and purchase (hianna.ai, checked Dec 3, 2026).")

# Tom's Guide (Dec 3): give a dot a job description, then a first-week review
add_sources('onboard-a-new-bot-by-talking-it-through',[
 {"label":"Tom's Guide (2026-12-03), 'Stop prompting ChatGPT, give your Dot a job description instead': after two months with dots, the writer gives each one a responsibility (household administrator, personal shopping assistant, travel coordinator) instead of one-off requests, and recommends a performance review after its first week to cut noisy updates","url":"https://www.tomsguide.com/ai/chatgpt/stop-prompting-chatgpt-give-your-dot-a-job-description-instead","kind":"article"}])
add(by['onboard-a-new-bot-by-talking-it-through']['watch_out'],"Give the new bot a review after its first week: what it caught, what was noise, and what to stop sending. One writer who has used ChatGPT dots for two months found they need that feedback to stop over-notifying (Tom's Guide, Dec 3, 2026).")

# Report-writing rules for a Chief of Staff bot
add_sources('hire-a-chief-of-staff-bot',[
 {"label":"X post by @Michael_Fenech_ (2026-12-02): gave his Grok Bot 10 standing rules for every report (lead with the answer, separate facts from assumptions, owner and date for each action, end with 'What needs my attention?'), borrowed partly from Simplified Technical English; save them as a standing preference and test on an old report (21 likes / 1 repost / 39 bookmarks / 2,328 views, measured 2026-12-03)","url":"https://x.com/Michael_Fenech_/status/2128088287474823189","kind":"x"},
 {"label":"Bot Cookbook (updated 2026-10-15): 'Report writing rules that lead with the answer', the same 10 rules as a copy-paste prompt ending with 'What needs my attention?' (or 'Nothing requires your attention.'); marked as looked up in docs, not yet run in a bot","url":"https://botcookbook.com/prompts/files-and-reports/aerospace-report-writing-rules/","kind":"article"}])
add(by['hire-a-chief-of-staff-bot']['watch_out'],"Tell it how to write to you, once. A standing rule like 'lead with the answer, keep facts, assumptions and recommendations apart, and end every report with What needs my attention? (or Nothing requires your attention)' makes the daily notes quick to scan. Test it on an old report and check nothing important was cut (Michael Fenech, Dec 2).")

# Claude Duet on an hour-long drive (non-X write-up)
add_sources('hand-off-tasks-by-voice-while-driving',[
 {"label":"What People Made write-up (2026-11-04) of @ZondarkAI's test: on an hour-plus drive to a client meeting, Claude Duet's voice mode acted like a manager handing work to background helpers (find potential customers, research a market, set up a fuel-price watch) without breaking the conversation; on arrival the phone showed which tasks were done and which were waiting for approval","url":"https://www.whatpeoplemade.com/i/claude-duet-managed-three-work-tasks-during-a-drive-075641.html","kind":"article"},
 {"label":"Claude Help Center, 'Get started with Claude Duet' (read 2026-12-03)","url":"https://support.claude.com/en/articles/17631495-get-started-with-claude-duet","kind":"official"}])
add(by['hand-off-tasks-by-voice-while-driving']['watch_out'],"Agents that keep working in the cloud (Claude Duet, Grok Bot, ChatGPT dots) can carry on after you hang up. Check the task list when you arrive and approve anything waiting for you; don't approve from the driver's seat.")

# Instant security-email alert via an event-triggered routine (X example)
add_sources('time-sensitive-inbox-watcher',[
 {"label":"X post by @mikepat711 (2026-12-03): a Grok Bot routine scans his email for anything security-related; after switching to an instant (event) routine, his bot messaged him seconds after an email about a login to one of his accounts arrived, without turning on email notifications (19 likes / 5 replies / 904 views, measured 2026-12-03)","url":"https://x.com/mikepat711/status/2128536388052082930","kind":"x"}])

json.dump(u,open(P,'w'),indent=1,ensure_ascii=False)
print('ok')
