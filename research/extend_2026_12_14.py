# Midday trending 2026-12-14: extend existing entries with new real sources (numbers as shown, measured 2026-12-14).
import json
P='data/use-cases.json'; M='2026-12-14'
u=json.load(open(P)); by={x['slug']:x for x in u}
def add(slug, src=None, watch=None, tool=None):
    x=by[slug]
    if src and all(s['url']!=src['url'] or s['label']!=src['label'] for s in x['sources']): x['sources'].append(src)
    if watch and watch not in x.setdefault('watch_out',[]): x['watch_out'].append(watch)
    if tool and all(t['id']!=tool['id'] for t in x['tools']): x['tools'].append(tool)
PH14='https://www.producthunt.com/leaderboard/daily/2026/12/14'
add('add-an-ai-to-your-friends-group-chat-to-make-plans',
    {"label":"Product Hunt daily leaderboard, Dec 14, 2026: Filament 'The free group chat for friends and their agents' #6 (129 upvotes / 22 comments as shown, measured 2026-12-14)","url":PH14,"kind":"article","stats":{"upvotes":129,"comments":22},"posted_at":"2026-12-14","measured_at":M})
add('add-an-ai-to-your-friends-group-chat-to-make-plans',
    {"label":"Product Hunt daily leaderboard, Dec 14, 2026: Instinct app 'Message-first personal AI agent, now with its own app' #8 (110 upvotes / 5 comments as shown, measured 2026-12-14)","url":PH14+"#instinct","kind":"article","stats":{"upvotes":110,"comments":5},"posted_at":"2026-12-14","measured_at":M})
add('add-an-ai-to-your-friends-group-chat-to-make-plans',
    {"label":"TechCrunch (Dec 10, 2026): Instinct rolls out its own app ahead of its WhatsApp removal on Dec 14","url":"https://techcrunch.com/2026/12/10/ai-agent-instinct-rolls-out-its-own-app-ahead-of-whatsapp-removal/","kind":"article","posted_at":"2026-12-10"},
    watch="Instinct no longer works in WhatsApp in the US and most countries from Dec 14, 2026; use it in iMessage, RCS, Telegram, Signal or its own app instead (Engadget; TechCrunch, Dec 10, 2026).")
add('hand-your-most-hated-chores-to-a-personal-agent',
    {"label":"Product Hunt weekly leaderboard, week of Dec 7, 2026: Buffy by Freebuff 'Your 100% free, unlimited personal AI assistant' #1 (614 upvotes / 206 comments as shown, measured 2026-12-14): books tables, shops with your approval for every payment, runs tasks on a schedule across Gmail, Calendar, Slack and Notion; paid for by ads","url":"https://www.producthunt.com/leaderboard/weekly/2026/50","kind":"article","stats":{"upvotes":614,"comments":206},"posted_at":"2026-12-07","measured_at":M},
    watch="'Free' personal agents can be paid for by ads (Buffy by Freebuff says so on its Product Hunt launch). Read what it shows advertisers and keep payments on 'approve every time'.")
add('show-ai-your-screen-for-tech-help',
    {"label":"Product Hunt daily leaderboard, Dec 11, 2026: Nico 'AI desktop buddy. Share your screen, talk about anything' #3 (349 upvotes / 48 comments as shown, measured 2026-12-14)","url":"https://www.producthunt.com/leaderboard/daily/2026/12/11","kind":"article","stats":{"upvotes":349,"comments":48},"posted_at":"2026-12-11","measured_at":M})
add('show-ai-your-screen-for-tech-help',
    {"label":"Hacker News: 'Unbricking six Google WiFi pucks for $7, by rubberducking Claude past every wall', a step-by-step device recovery talked through with Claude (214 points / 98 comments, measured 2026-12-14)","url":"https://news.ycombinator.com/item?id=50835309","kind":"hn","stats":{"points":214,"comments":98},"posted_at":"2026-12-10","measured_at":M})
add('show-ai-your-screen-for-tech-help',
    {"label":"Grok Bot changelog (1.11.1, Dec 11, 2026): Point and Chat on Mac lets you point your bot at anything on screen and ask about it, from the menu bar or a keyboard shortcut","url":"https://grok.com/product/bot/changelog","kind":"official","posted_at":"2026-12-11"},
    tool={"id":"grok-bot","note":"On a Mac, update to 1.11.1 and use Point and Chat to ask about what's on screen"})
add('make-a-roblox-game-with-your-kid-by-describing-it',
    {"label":"Product Hunt daily leaderboard, Dec 11, 2026: Vibe Kids 'Vibe coding for kids: make games & teach AI, 5-12 year olds' #12 (107 upvotes / 21 comments as shown, measured 2026-12-14)","url":"https://www.producthunt.com/leaderboard/daily/2026/12/11#vibe-kids","kind":"article","stats":{"upvotes":107,"comments":21},"posted_at":"2026-12-11","measured_at":M})
add('team-of-agents-with-roles',
    {"label":"X post by @vibecoderoliver (2026-12-12): Grok Bot does the work and saves logs and reports to a shared Google Drive folder; Claude Duet scans that folder, reviews the work, flags errors and reminds him each morning (30 likes / 27 replies / 823 views, measured 2026-12-14)","url":"https://x.com/vibecoderoliver/status/2131793878097228052","kind":"x"},
    watch="Agents from different companies can share work through one folder: one saves its results there, the other reads and reviews them on a schedule. Give the reviewer read-only access to that folder only (X @vibecoderoliver, Dec 12).")
json.dump(u,open(P,'w'),indent=1,ensure_ascii=False)
print('ok')
