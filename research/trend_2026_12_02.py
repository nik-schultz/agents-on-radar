# Midday trending 2026-12-02: extend existing use cases with measured, sourced data.
import json
P='data/use-cases.json'
u=json.load(open(P)); by={x['slug']:x for x in u}
M='2026-12-02'
def add_sources(slug,new):
    x=by[slug]; have={s['url'] for s in x['sources']}
    x['sources']+=[s for s in new if s['url'] not in have]; x['last_checked']=M
def add(lst,item):
    if item not in lst: lst.append(item)

# Working mom's household team of four Grok Bots (blog, Nov 15)
add_sources('team-of-agents-with-roles',[
 {"label":"Erin Galarza, 'I Have Four AI Bots Helping Run My Household. Here's What They Actually Do.' (2026-11-15): four Grok Bots split the family jobs (groceries, calendars, appointments, school email), each with only the access its job needs; the calendar bot spotted a clash with a 2-hour trip into New York, then worked with the appointment bot (which has its own phone number via Inkbox) to move a doctor's visit without her stepping in","url":"https://www.eringalarza.com/posts/four-ai-bots-household/","kind":"article"}])
add(by['team-of-agents-with-roles']['watch_out'],"Give each agent only the access its own job needs, and add more only after it gets the first job right. One parent runs four household bots this way, after stopping an earlier assistant that read text messages she hadn't given it access to (Erin Galarza, Nov 15).")

# Event triggers: routine starts when the email arrives (Grok Bot 1.4, Nov 30) + real test (X, Dec 1)
add_sources('time-sensitive-inbox-watcher',[
 {"label":"Grok Bot changelog, 1.4.0 (2026-11-30): routines can start the moment an event comes in, like an email from a prospect, from Gmail, a Bot's own inbox, Slack, Teams, GitHub and webhooks; filters make a routine start only when conditions are met, and event routines don't use credits on scheduled checks","url":"https://grok.com/product/bot/changelog","kind":"official"},
 {"label":"X post by @MarsHomestead (2026-12-01): asked how to make Grok Bot act on events as they happen; a test email to Gmail woke her bot on its own in under 3 minutes, 'huge for Mr. Mars's bid requests that expire' (11 likes / 7 replies / 670 views, measured 2026-12-02)","url":"https://x.com/MarsHomestead/status/2127893321079234820","kind":"x"}])
add(by['time-sensitive-inbox-watcher']['watch_out'],"If your assistant supports event triggers (Grok Bot 1.4 can start a routine when a matching Gmail message arrives), use one with a narrow filter, like the sender or a subject word, instead of checking every few minutes. It reacts faster and doesn't spend usage on empty checks (Grok Bot changelog, Nov 30). Send yourself a test email to confirm it fires.")

# Data-broker opt-outs built into Grok Bot 1.4
add_sources('remove-your-number-from-people-search-sites',[
 {"label":"Grok Bot changelog, 1.4.0 (2026-11-30): 'Ask the Bot to opt you out of data broker sites': it confirms the sites, reports each one as Done, Waiting or Blocked, and shows you the screen when a site blocks it","url":"https://grok.com/product/bot/changelog","kind":"official"}])

# Non-X write-up for the X-only roadside entry
add_sources('get-roadside-help-abroad',[
 {"label":"Tried Prompts case write-up (source checked 2026-10-21): Farmer Athlete's car stopped on the Autobahn, nobody nearby spoke English and the insurer's hotline recording was in German; Grok Bot found the right form and filled it in, and help arrived an hour later. Labeled 'Worked', evidence 'described by poster' (no screenshots)","url":"https://triedprompts.com/use-cases/get-roadside-help-after-breaking-down-on-the-autobahn-by-having-grok-bot-fill-th/","kind":"article"}])

json.dump(u,open(P,'w'),indent=1,ensure_ascii=False)
print('ok')
