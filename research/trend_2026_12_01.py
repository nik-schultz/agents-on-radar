# Midday trending 2026-12-01: extend existing use cases with measured, sourced data.
import json,urllib.request
P='data/use-cases.json'
u=json.load(open(P)); by={x['slug']:x for x in u}
M='2026-12-01'
def hn(i):
    h=json.load(urllib.request.urlopen(f'https://hn.algolia.com/api/v1/search?tags=story_{i}',timeout=20))['hits'][0]
    return h['points'],h['num_comments']
def add_sources(slug,new):
    x=by[slug]; have={s['url'] for s in x['sources']}
    x['sources']+=[s for s in new if s['url'] not in have]; x['last_checked']=M
def add(lst,item):
    if item not in lst: lst.append(item)

# Bot picked Spanish in an insurance phone menu (X, Nov 30)
add_sources('make-a-customer-service-call',[
 {"label":"X post by @briandstone (2026-11-30): asked Grok Bot to call his health insurance company; in the automated menu it chose Spanish, so the person it handed the call to only spoke Spanish ('My bot spoke perfect Spanish, however, I do not') (78 likes / 1 repost / 12 replies / 3,163 views, measured 2026-12-01)","url":"https://x.com/briandstone/status/2127519855230255390","kind":"x"}])
add(by['make-a-customer-service-call']['watch_out'],"Tell the bot which language and menu options to pick if it plans to hand the call to you. One user's bot chose Spanish in an insurance company's phone menu, then transferred him to an agent who only spoke Spanish (X @briandstone, Nov 30).")

# One Claude Code session to a team of agents (HN Dec 1) + Grok Bot + Gemini team setup (X Nov 29)
p,c=hn(50710011)
add_sources('team-of-agents-with-roles',[
 {"label":"RJ Corwin, 'From one Claude Code session to a team of agents' (2026-11-30): went from one Claude session an hour a night to an orchestrator sending workers to build features in parallel on a Mac mini and old laptops, with agents in a shared Slack so they can ping him on his phone when blocked, and voice sprint planning through ChatGPT dots; human playtesting stays his job","url":"https://rjcorwin.github.io/blog/from-one-claude-code-session-to-a-team-of-agents.html","kind":"article"},
 {"label":f"Hacker News 50710011: 'From one Claude Code session to a team of agents' ({p:,} points / {c:,} comments, measured {M})","url":"https://news.ycombinator.com/item?id=50710011","kind":"hn","stats":{"points":p,"comments":c},"posted_at":"2026-12-01","measured_at":M},
 {"label":"X post by @0xMortyx (2026-11-29): a team of 6 agents from one setup prompt, with Grok coordinating, Gemini turning requests into plans and 3 workers running tasks in parallel, credited to Lauren Tan's architecture (116 likes / 14 reposts / 168 bookmarks / 12,089 views, measured 2026-12-01)","url":"https://x.com/0xMortyx/status/2127082608336969799","kind":"x"}])
add(by['team-of-agents-with-roles']['watch_out'],"Give the team a way to reach you when it's stuck. One builder came back to find agents had done nothing for 12 hours because they were waiting on a question, and fixed it by putting them in a shared chat that notifies his phone (RJ Corwin, Nov 30).")

# Muse found PS5 stock, Grok bot stayed silent (X, Dec 1)
add_sources('watch-a-web-page-for-changes',[
 {"label":"X post by @Dannyspeed165 (2026-12-01): set up a Grok bot and a Muse bot to check PlayStation 5 stock every 30 minutes; Muse found stock at Currys and he got one, while the Grok bot stayed silent (0 likes / 70 views, measured 2026-12-01)","url":"https://x.com/Dannyspeed165/status/2127745899338015030","kind":"x"}])
add(by['watch-a-web-page-for-changes']['watch_out'],"A silent watcher may be broken, not just waiting. Ask for a short 'still watching, nothing yet' note once a day, and test it on a change you know about. One user's two stock watchers disagreed: one found stock, the other never said anything (X @Dannyspeed165, Dec 1).")

json.dump(u,open(P,'w'),indent=1,ensure_ascii=False)
print('ok')
