# Midday trending 2026-12-15: extend existing entries with new real sources (numbers as shown, measured 2026-12-15).
import json
P='data/use-cases.json'; M='2026-12-15'
u=json.load(open(P)); by={x['slug']:x for x in u}
def add(slug, src=None, watch=None, tool=None):
    x=by[slug]
    if src and all(s['url']!=src['url'] for s in x['sources']): x['sources'].append(src)
    if watch and watch not in x.setdefault('watch_out',[]): x['watch_out'].append(watch)
    if tool and all(t['id']!=tool['id'] for t in x['tools']): x['tools'].append(tool)
    x['last_checked']=M
GB={"label":"Google blog (2026-12-14), 'Meet the new Gemini agent': a free Agent tab in the Gemini app (US, Canada, Australia, South Korea) posts a morning rundown of top priorities, schedule clashes and key inbox updates, then stays quiet unless something is worth a nudge, like a double-booking or an urgent email","url":"https://blog.google/innovation-and-ai/products/gemini-app/new-gemini-agent/","kind":"official","posted_at":"2026-12-14"}
HN={"label":"Hacker News: 'Gemini Agent' (610 points / 304 comments, measured 2026-12-15)","url":"https://news.ycombinator.com/item?id=50893169","kind":"hn","stats":{"points":610,"comments":304},"posted_at":"2026-12-14","measured_at":M}
G9={"label":"9to5Google (Dec 14, 2026): the Gemini agent's Activity view lists running and scheduled tasks; it can browse and, in the US, call to check store availability, book appointments and get quotes from local shops; sending messages and purchases need a one-tap or voice OK","url":"https://9to5google.com/2026/12/14/gemini-app-agent/","kind":"article","posted_at":"2026-12-14"}
GT={"id":"gemini","note":"The free Gemini agent (Agent tab in the Gemini app, US, Canada, Australia, South Korea from Dec 14, 2026) does this on its own each morning"}
add('catch-calendar-clashes-hiding-in-your-email', GB, tool=GT)
add('catch-calendar-clashes-hiding-in-your-email', HN)
add('catch-calendar-clashes-hiding-in-your-email', G9, watch="The Gemini agent's morning rundown only sees the Google apps you've connected (Gmail, Calendar, Drive). Clashes in another calendar or a work account it can't read won't show up (Google, Dec 14, 2026).")
add('proactive-next-moves-bot', GB, watch="With the free Gemini agent you can tell it in plain words what to nudge you about and what to stop mentioning; it adjusts (Google, Dec 14, 2026).", tool={"id":"gemini","note":"Free Gemini agent tab (US, Canada, Australia, South Korea): morning rundown plus nudges for double-bookings, urgent emails and unfinished to-dos"})
add('proactive-next-moves-bot', HN)
CALL={"label":"Google blog (2026-12-14), 'Meet the new Gemini agent': 'Skip the hold music': under your direction it calls businesses to compare quotes from local repair shops, check store availability or book a service appointment, then drops a summary in the chat (calling in the US, Canada, Australia and New Zealand)","url":"https://blog.google/innovation-and-ai/products/gemini-app/new-gemini-agent/","kind":"official","posted_at":"2026-12-14"}
add('have-your-bot-call-stores-to-check-if-something-is-in-stock', CALL, watch="The Gemini agent's business calls only work in the US, Canada, Australia and New Zealand for now (Google, Dec 14, 2026).")
add('have-your-bot-call-stores-to-check-if-something-is-in-stock', G9)
add('book-a-car-service-by-letting-ai-call-the-shops', CALL, tool={"id":"gemini","note":"Free Gemini agent tab: ask it to call local shops for quotes or to book a service appointment (calls in the US, Canada, Australia, New Zealand)"})
add('book-a-car-service-by-letting-ai-call-the-shops', G9)
add('show-ai-your-screen-for-tech-help',
    {"label":"OpenAI Help Center, 'Using Skydive on your Mac': ask 'Where do I turn on dark mode?' and Skydive points to the switch on your screen; say 'Can you turn it on for me?' and it uses its own cursor to do it (Pro or Business Premium, Mac only)","url":"https://help.openai.com/en/articles/20001745-using-skydive-on-your-mac","kind":"docs"},
    tool={"id":"chatgpt","note":"On a Mac with a Pro plan, Skydive can point to what to click on your screen or do it for you"},
    watch="If you let the AI click for you instead of just pointing (ChatGPT Skydive), it sees your whole screen: close private windows first and keep an eye on it before it sends anything (OpenAI, Dec 14, 2026).")
add('show-ai-your-screen-for-tech-help',
    {"label":"Google blog (2026-12-14): Gemini Live now lets you share your camera or screen and hand off tasks that keep working after you hang up, free in 70+ languages (not yet in the UK or EEA)","url":"https://blog.google/innovation-and-ai/products/gemini-app/new-gemini-agent/","kind":"official","posted_at":"2026-12-14"})
add('get-a-meeting-prep-brief-every-morning',
    {"label":"Claude, 'Make your own phone widgets with Claude' (2026-12-14): 'Make me a Home Screen widget with my next meeting, what I need to know for it, and a button to join' puts your next meeting's prep on your phone's Home Screen, refreshed about every 15 to 60 minutes (Pro, Max, Ultra beta)","url":"https://claude.com/resources/articles/make-widgets","kind":"official","posted_at":"2026-12-14"})
add('get-a-meeting-prep-brief-every-morning',
    {"label":"XDA Developers (Dec 13, 2026), 'I let Claude Duet manage my life': Duet built a pinned 'Morning Brief' page refreshed every day at 6:30 and a Sunday-evening doc for Monday's meetings without being asked","url":"https://www.xda-developers.com/let-claude-duet-take-over-my-daily-routine-for-a-week/","kind":"article","posted_at":"2026-12-13"})
by['ask-claude-to-build-a-phone-widget-that-keeps-itself-up-to-date']['seo_title']='Build a self-updating phone widget with Claude'
by['let-chatgpt-show-you-where-to-click-or-do-a-fiddly-computer-task-while-you-watch']['seo_title']='ChatGPT Skydive: let it click for you on your Mac'
json.dump(u,open(P,'w'),indent=1,ensure_ascii=False)
print('ok')

# Product Hunt daily leaderboard Dec 15 (fetched ~12:40 PM CT), appended after the first pass.
u=json.load(open(P)); by={x['slug']:x for x in u}
PH='https://www.producthunt.com/leaderboard/daily/2026/12/15'
add('let-chatgpt-show-you-where-to-click-or-do-a-fiddly-computer-task-while-you-watch',
    {"label":"Product Hunt daily leaderboard, Dec 15, 2026: Skydive in ChatGPT 'Speak or type and ChatGPT runs your Mac, 10x faster' #9 (122 upvotes / 6 comments as shown, measured 2026-12-15)","url":PH+"#skydive","kind":"article","stats":{"upvotes":122,"comments":6},"posted_at":"2026-12-15","measured_at":M})
add('ask-claude-to-build-a-phone-widget-that-keeps-itself-up-to-date',
    {"label":"Product Hunt daily leaderboard, Dec 15, 2026: Claude Widgets 'Ask Claude for a custom Home Screen widget on your phone' #10 (122 upvotes / 4 comments as shown, measured 2026-12-15)","url":PH+"#claude-widgets","kind":"article","stats":{"upvotes":122,"comments":4},"posted_at":"2026-12-15","measured_at":M})
json.dump(u,open(P,'w'),indent=1,ensure_ascii=False)
print('ph ok')
