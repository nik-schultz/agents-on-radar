# Midday trending 2026-12-04: extend existing use cases with measured, sourced data.
import json
P='data/use-cases.json'
u=json.load(open(P)); by={x['slug']:x for x in u}
M='2026-12-04'
def add_sources(slug,new):
    x=by[slug]; have={s['url'] for s in x['sources']}
    x['sources']+=[s for s in new if s['url'] not in have]; x['last_checked']=M
def add(lst,item):
    if item not in lst: lst.append(item)

# 01net (Dec 2): a dot gathered chimney-sweep quotes and emailed two firms without giving out the address/phone
add_sources('line-up-contractors-for-a-home-project',[
 {"label":"01net (2026-12-02), hands-on test of ChatGPT dots: asked for chimney-sweep quotes for an open wood fireplace, the dot found a handful of firms, pulled prices from their sites into a table, then emailed two of them from Gmail asking for a price and their first free slot, leaving out the exact address and phone number; when one asked for photos and contact details, it flagged that to the tester instead of sending them","url":"https://www.01net.com/actualites/test-chatgpt-dots-nouvel-assistant-personnel-ia.html","kind":"article"}])
add(by['line-up-contractors-for-a-home-project']['watch_out'],"Keep your exact address and phone number out of the first emails. In one test a dot asked two chimney sweeps for prices without them, and flagged a reply asking for photos and contact details for the tester to answer (01net, Dec 2, 2026).")

# Numerama (Dec 3): dot's morning press review included a year-and-a-half-old story
add_sources('morning-news-digest',[
 {"label":"Numerama (2026-12-03), testing ChatGPT dots in Europe: gave it a morning message summing up the night, hourly email and Slack summaries and a web-page watch; one morning its mini press review had three stories, one of them a year and a half old, and it missed an important Slack update","url":"https://www.numerama.com/tech/2388809-openai-lance-dots-en-europe-jai-teste-lagent-ia-qui-travaille-pendant-que-je-dors.html","kind":"article"}])
add(by['morning-news-digest']['watch_out'],"Ask for the date on every item and to drop anything older than a couple of days. One tester's dot slipped a year-and-a-half-old story into its three-item morning roundup (Numerama, Dec 3, 2026).")

# Tech-N-AI Talks (Dec 3): 40 PDFs against a ledger in ~6 minutes
add_sources('turn-pdf-invoices-into-a-spreadsheet',[
 {"label":"Tech-N-AI Talks (2026-12-03), 'ChatGPT's Dots Agent Is Here: What It Can Do (and What It Can't)': pointed at a folder of PDFs and a target spreadsheet, a dot matched 40 invoice PDFs against a ledger in about six minutes and flagged two mismatches itself; 'Skip it if your files are a naming disaster'","url":"https://www.tech-n-ai-talks.com/blog/chatgpt-s-dots-agent-is-here-what-it-can-do-and-what-it-can-t","kind":"article"}])
add(by['turn-pdf-invoices-into-a-spreadsheet']['watch_out'],"Tidy file names first. One reviewer's dot matched 40 invoice PDFs to a ledger in about six minutes and flagged two mismatches, but warns it 'inherits your chaos' if your files are badly named (Tech-N-AI Talks, Dec 3, 2026).")

# Accountability agent for executive function (HN Show HN, Dec 3)
add_sources('get-an-ai-coach-that-helps-you-start-overwhelming-tasks',[
 {"label":"David Caccavella (2026-12-02), 'how I surrendered all my privacy to agents': someone with executive-function trouble built an accountability agent that logs meals and weight from a quick message and nags about a daily 10 AM must-do ('Ahem. Neck exercises'); his point is that it works because it has enough context and friction is near zero, though he gets there by recording audio, screen and location all day","url":"https://dthree.github.io/posts/surrendered-my-privacy-to-agents/","kind":"article","posted_at":"2026-12-02"},
 {"label":"Hacker News 50746660: Show HN discussion of that post (30 points / 10 comments, measured 2026-12-04)","url":"https://news.ycombinator.com/item?id=50746660","kind":"hn","stats":{"points":30,"comments":10},"posted_at":"2026-12-03","measured_at":"2026-12-04"}])
add(by['get-an-ai-coach-that-helps-you-start-overwhelming-tasks']['watch_out'],"You don't need to hand over everything. One developer got a coach that really nags by letting it record his home audio, screen and location all day (David Caccavella, Dec 2, 2026). A lighter version: tell the bot your must-do and its deadline, and ask it to check in at that time and again if you haven't replied.")

# Vault is account-wide (Grok Bot docs)
add_sources('let-your-bot-sign-in-without-seeing-your-passwords',[
 {"label":"Grok Bot docs, 'Vault and secure sign-in' (read 2026-12-04): Vault holds logins, cards and contact info so Bots can sign in and check out without seeing passwords; a Bot uses Vault first, then a connected password manager such as 1Password, then asks you with a Secure Form; everything saved is available to every Bot on your account. The 1.7.0 changelog (Dec 3) adds that routines on your own unshared Bot can use saved logins too","url":"https://docs.grok.com/grok-bot/vault","kind":"official"}])
add(by['let-your-bot-sign-in-without-seeing-your-passwords']['watch_out'],"In Grok Bot, a login saved in Vault can be used by every Bot on your account, and since Dec 3 by their routines too. You can't limit it to one Bot, so leave bank logins out of Vault unless you're fine with any of your Bots opening that site (Grok Bot docs).")

json.dump(u,open(P,'w'),indent=1,ensure_ascii=False)
print('ok')
