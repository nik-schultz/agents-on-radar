# Midday trending 2026-12-08: extend existing use cases with measured, sourced data.
import json
P='data/use-cases.json'
u=json.load(open(P)); by={x['slug']:x for x in u}
M='2026-12-08'
def add_sources(slug,new):
    x=by[slug]; have={s['url'] for s in x['sources']}
    x['sources']+=[s for s in new if s['url'] not in have]; x['last_checked']=M
def add(lst,item):
    if item not in lst: lst.append(item)

s='teach-your-bot-to-remember-what-works'
add_sources(s,[
 {"label":"X post by @Texas_Twins_Dad (2026-12-07): after a mistake he told his Grok Bot 'Find out why you got confused, and make sure it doesn't happen again'; it found its roadmap listed features with no status, so it added done / dropped / on hold / next to every item and a rule to check the work log before recommending a next step (94 likes / 23 replies / 35 bookmarks / 6,471 views, measured 2026-12-08)","url":"https://x.com/Texas_Twins_Dad/status/2129986662235357396","kind":"x"}])
add(by[s]['watch_out'],"When the bot gets something wrong, don't just correct the answer. Ask it why it got confused and to fix the cause in its own notes or rules, then read what it changed (@Texas_Twins_Dad, Dec 7, 2026: a roadmap with no 'done' or 'dropped' status led it to recommend finished work).")

s='make-your-agent-prove-it-finished-the-job'
add_sources(s,[
 {"label":"X post by @rhanley (2026-12-06): his Grok Bot chief of staff passed on three false alarms from other bots in two days (keys 'lost' after a computer swap, a card sale 'not booked' that was booked, a sales script 'broken' because it had no sales yet); now it re-checks every alarm against the real record before telling him, and the false alerts stopped (1 like / 1 reply / 290 views, measured 2026-12-08)","url":"https://x.com/rhanley/status/2129584606974214558","kind":"x"}])
add(by[s]['watch_out'],"Proof works both ways: a bot can also report something as missing or broken when it isn't. One owner now has his main bot check the real record (a fresh look, the actual sales table) before passing on any alarm from another bot (@rhanley, Dec 6, 2026).")

s='find-an-apartment-that-fits-your-list'
add_sources(s,[
 {"label":"DEV Community, Kentaro Mori (2026-12-07), 'I Let Gemini Run My Daily Information Routine': a weekly Tasks in Gemini search for Tokyo rentals with three conditions (within budget, within a 10-minute walk of a station, 2LDK); only listings that match all three arrive, so 'the searching is gone, and only the choosing remains'","url":"https://dev.to/moruku36/i-let-gemini-run-my-daily-information-routine-and-got-my-time-back-96a","kind":"article"}])
add(by[s]['watch_out'],"A weekly search only shows what matches your filters, so a good place just outside them never arrives. Review the conditions every few weeks (Kentaro Mori, Dec 7, 2026).")

s='family-meal-plan-and-grocery-order'
add_sources(s,[
 {"label":"BBC (2026-12-06), Tristan Redman, 'I let an AI agent organise my life': set up as his meal planner, the agent sent a weekly menu and shopping list and could prepare the online shop itself; it also planned extra portions when a friend stayed","url":"https://www.bbc.com/news/articles/cxvg21mzypyyo","kind":"article"}])
add(by[s]['watch_out'],"It learns a lot about your family. The BBC presenter who used an agent as his meal planner found it talking about his kids by name and his daughter's food allergies, and wondered if he'd told it too much (BBC, Dec 2026). Share allergies it needs, not everything.")

json.dump(u,open(P,'w'),indent=1,ensure_ascii=False)
print('ok')
