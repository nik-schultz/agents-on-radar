# Midday trending 2026-12-16: extend existing entries with new real sources (numbers as shown, measured 2026-12-16).
import json
P='data/use-cases.json'; M='2026-12-16'
u=json.load(open(P)); by={x['slug']:x for x in u}
def add(slug, src=None, watch=None, tool=None):
    x=by[slug]
    if src and all(s['url']!=src['url'] for s in x['sources']): x['sources'].append(src)
    if watch and watch not in x.setdefault('watch_out',[]): x['watch_out'].append(watch)
    if tool and all(t['id']!=tool['id'] for t in x['tools']): x['tools'].append(tool)
    x['last_checked']=M
RN={"label":"ChatGPT release notes (2026-12-15), 'Email your dot on ChatGPT Plus': Plus can now claim a dot email address; on Plus, Pro and Business the dot can also email other people for you and read their replies, copying you by default","url":"https://help.openai.com/en/articles/6825453-chatgpt-release-notes","kind":"docs","posted_at":"2026-12-15"}
# 1) give-your-agent-its-own-email-address: Plus now has Dotmail; dots can start emails
x=by['give-your-agent-its-own-email-address']
for t in x['tools']:
    if t['id']=='chatgpt-dots':
        t['note']="Dotmail: your dot gets its own @dotmail.com address you forward or CC; it doesn't connect your inbox. Plus, Pro and Business (Plus from Dec 15, 2026, rolling out gradually); on those plans it can also start emails to other people and read their replies"
add('give-your-agent-its-own-email-address', RN)
add('give-your-agent-its-own-email-address', {"label":"YouTube: 'ChatGPT just gave your AI agent its own email address (Dotmail)' by Josh Pocock (2026-12-09): setting up a dot's address and sending it tasks (1,278 views, measured 2026-12-16)","url":"https://www.youtube.com/watch?v=3YGRBQd3H_Y","kind":"youtube","stats":{"views":1278},"posted_at":"2026-12-09","measured_at":M})
# 2) let-ai-send-emails-for-you: dots can now start emails from their own address; r/OpenAI no-draft story
add('let-ai-send-emails-for-you', RN, tool={"id":"chatgpt-dots","note":"A dot can email people from its own @dotmail.com address (Plus, Pro, Business, Dec 15, 2026) without touching your inbox; it copies you by default but may skip the draft if you already approved the message and recipients"})
add('let-ai-send-emails-for-you', {"label":"Reddit r/OpenAI, 'My AI assistant sent a business email without showing me a draft. Now I don't trust it.' (Oct 2026): 'Get an exact quote from the venue' became a sent email; the app was set to 'Always ask' but Gmail had its own 'Allow all actions' override (no score shown)","url":"https://www.reddit.com/r/OpenAI/comments/1xbal1y/my_ai_assistant_sent_a_business_email_without/","kind":"reddit","posted_at":"2026-10-21"},
    watch="Check each connected app's own permission, not just the main setting. One ChatGPT user had 'Always ask' overall, but Gmail's own 'Allow all actions' override let a planning chat turn into a sent email (r/OpenAI, Oct 2026).")
# 3) Skydive entry: free Gemini alternative + open-source copies
add('let-chatgpt-show-you-where-to-click-or-do-a-fiddly-computer-task-while-you-watch',
    {"label":"The Verge (Dec 15, 2026), 'Gemini's computer use is now free on Mac': a day after Skydive, Google made Gemini's Mac computer use free; it works in a background window with a live preview instead of on your own screen","url":"https://www.theverge.com/ai-artificial-intelligence/1057060/google-gemini-mac-computer-use-free","kind":"article","posted_at":"2026-12-15"},
    tool={"id":"gemini","note":"Free alternative: computer use in the Gemini app for Mac (personal accounts 18+, English, US, India, Japan, Korea from Dec 15, 2026) works in a hidden virtual screen while you keep using yours; no voice pointing"})
add('let-chatgpt-show-you-where-to-click-or-do-a-fiddly-computer-task-while-you-watch',
    {"label":"Hacker News: 'Opensky – Open-source alternative to OpenAI Skydive' (199 points / 61 comments, measured 2026-12-16); GitHub saadkamal/opensky had 2,250 stars two days after it was created","url":"https://news.ycombinator.com/item?id=50920909","kind":"hn","stats":{"points":199,"comments":61},"posted_at":"2026-12-16","measured_at":M},
    watch="Free open-source Skydive copies (Opensky, Freefall, DeskDive and others) appeared within two days and gathered thousands of GitHub stars (HN, GitHub, Dec 16, 2026). They are days old, unreviewed and ask for full screen and control access; beginners should stick to the official apps.")
# 4) hand-a-clunky-web-form-to-an-agent: free Gemini Mac computer use fills forms from a PDF
add('hand-a-clunky-web-form-to-an-agent',
    {"label":"Gemini Apps release notes (2026-12-15): free computer use in the Gemini app for Mac, e.g. 'pulling specs from a PDF to fill out web forms', in its own virtual display; you confirm sensitive actions","url":"https://gemini.google/release-notes/","kind":"official","posted_at":"2026-12-15"},
    tool={"id":"gemini","note":"Free on Mac: Task + @Computer use fills a web form from a PDF in a hidden window (personal accounts 18+, English, US, India, Japan, Korea)"},
    watch="Tell the agent to stop before it clicks Submit and leave the form on screen. Gemini on Mac can also read sign-in codes that pop up in other apps, so block apps it doesn't need (Google's Gemini Help page).")
# 5) to-do list from email/chats: Gemini Mac Apple apps connectors
add('keep-one-to-do-list-that-builds-itself-from-your-email-chats-and-meetings',
    {"label":"9to5Google (Dec 15, 2026): Gemini for Mac now connects to Apple Mail, Messages, Notes, Reminders and Calendar (US first) and can 'pull promised follow-ups from recent texts and emails straight into Reminders'; it asks before anything is sent or saved","url":"https://9to5google.com/2026/12/15/gemini-mac-messages-mail/","kind":"article","posted_at":"2026-12-15"},
    tool={"id":"gemini","note":"Free on Mac (US first): ask Gemini to pull promises from Apple Mail and Messages into Apple Reminders; it asks before saving"})
json.dump(u,open(P,'w'),indent=1,ensure_ascii=False)
print('ok')
