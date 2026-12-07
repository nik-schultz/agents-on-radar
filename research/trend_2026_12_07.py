# Midday trending 2026-12-07: extend existing use cases with measured, sourced data.
import json
P='data/use-cases.json'
u=json.load(open(P)); by={x['slug']:x for x in u}
M='2026-12-07'
def add_sources(slug,new):
    x=by[slug]; have={s['url'] for s in x['sources']}
    x['sources']+=[s for s in new if s['url'] not in have]; x['last_checked']=M
def add(lst,item):
    if item not in lst: lst.append(item)

# Dots that never write first: viral thread + OpenAI support answer
s='get-a-text-before-something-needs-doing'
add_sources(s,[
 {"label":"X post by @aymanemsi (2026-12-06): 'My Dot isn't proactive. I was waiting for it to act on its own and do something useful for me, but it only works when I text it' (258 likes / 126 replies / 48,191 views, measured 2026-12-07)","url":"https://x.com/aymanemsi/status/2129569717245358255","kind":"x"},
 {"label":"X post by @aymanemsi (2026-12-06), update: 'My Dot just sent the first message on its own a few hours later. You need to tell it to be proactive in case it's not' (98 likes / 21 replies / 14,672 views, measured 2026-12-07)","url":"https://x.com/aymanemsi/status/2129621583279133112","kind":"x"},
 {"label":"OpenAI Developer Community (2026-11-27), feature request for ChatGPT to start conversations: OpenAI Support replied that dots can already send proactive updates, including suggestions based on connected apps, and that for regular check-ins you can ask for a scheduled task ('Every weekday evening, ask me how my personal project is going'), reviewed under Scheduled with alerts in Settings > Notifications","url":"https://community.openai.com/t/chatgpt-feature-request-i-need-feature-like-this/1421624","kind":"article"}])
by[s]['popularity']={"platform":"x","post_id":"2129569717245358255","author":"@aymanemsi","url":"https://x.com/aymanemsi/status/2129569717245358255","posted_at":"2026-12-06","likes":258,"reposts":2,"replies":126,"bookmarks":28,"views":48191,"measured_at":M}
add(by[s]['watch_out'],"If your ChatGPT dot never writes first, tell it what's worth interrupting you for (a decision it needs, a deadline coming up, something new in your connected apps). One user whose dot only answered got its first message on its own a few hours after asking it to be proactive (@aymanemsi, Dec 6, 2026); for a fixed time, ask for a scheduled check-in instead.")

# Echols: an always-on dot watching a topic tried to improve a result on its own
s='let-ai-agents-dig-through-public-data-for-your-hobby'
add_sources(s,[
 {"label":"Will Echols (2026-12-04), 'My OpenAI Dot made a discovery without me asking': he'd asked his dot months earlier to watch for updates on math problems he follows and mostly ignored its alerts; two days after a new 630-word code was published, it messaged him a checked 633-word construction it had searched for on its own in about 12 seconds of ordinary hosted compute, which he rebuilt and verified (a lower bound, not proof it's the best; others soon improved it)","url":"https://echo.ls/dots-cwc/","kind":"article","posted_at":"2026-12-04"},
 {"label":"Hacker News 50768834: discussion of Echols' post (815 points / 432 comments, measured 2026-12-07)","url":"https://news.ycombinator.com/item?id=50768834","kind":"hn","stats":{"points":815,"comments":432},"posted_at":"2026-12-05","measured_at":M},
 {"label":"X post by @will_echols (2026-12-05): 'My @OpenAI Dot made a mathematical discovery without me asking' (959 likes / 69 reposts / 158 bookmarks / 117,535 views, measured 2026-12-07)","url":"https://x.com/will_echols/status/2129037433379389837","kind":"x"}])
add(by[s]['watch_out'],"An always-on bot told to watch a topic may start its own work. Will Echols' dot tried, unasked, to beat a result it spotted and messaged him the answer; he couldn't tell what in months of chat had prompted it, and he checked the math himself before believing it (Dec 4, 2026). Say up front whether you want reports only or attempts too.")

# How-To Geek: one Gemini Task morning brief across five apps
s='morning-news-digest'
add_sources(s,[
 {"label":"How-To Geek (2026-12-06), 'My morning routine now runs on one Gemini prompt instead of five apps': a weekday Gemini Task brings together calendar, local forecast, three regional headlines, urgent unread email and package updates into one brief with a prioritized to-do list; the routine sits under Scheduled where he can stop or edit it","url":"https://www.howtogeek.com/morning-routine-now-runs-on-one-gemini-prompt-instead-of-five-apps/","kind":"article"}])

json.dump(u,open(P,'w'),indent=1,ensure_ascii=False)
print('ok')
