# Midday trending 2026-12-09: two new tools + extend existing use cases with measured, sourced data.
import json
T='data/tools.json'; t=json.load(open(T))
t.setdefault('canva-cora',{"name":"Cora (Canva)","url":"https://www.canva.com/canva-cora/","cost":"On Canva Free and Pro (launched Dec 8, 2026); Standard, Premium and Ultra tiers trade cost for capability","kind":"agent"})
t.setdefault('roblox-build',{"name":"Build (Roblox)","url":"https://en.help.roblox.com/hc/en-us/articles/51824773718932-Creating-with-Build","cost":"Free to start with a weekly AI allowance; more usage costs Robux. Ages 9+ with an age check; rolling out in the US from Dec 8, 2026","kind":"agent"})
json.dump(t,open(T,'w'),indent=1,ensure_ascii=False)

P='data/use-cases.json'
u=json.load(open(P)); by={x['slug']:x for x in u}
M='2026-12-09'
def add_sources(slug,new):
    x=by[slug]; have={s['url'] for s in x['sources']}
    x['sources']+=[s for s in new if s['url'] not in have]; x['last_checked']=M
def add(lst,item):
    if item not in lst: lst.append(item)
def add_tool(slug,tool):
    if tool['id'] not in [z['id'] for z in by[slug]['tools']]: by[slug]['tools'].append(tool)

s='give-your-agent-its-own-email-address'
add_sources(s,[
 {"label":"OpenAI Help Center, 'Set up and use your dot's email' (updated 2026-12-08): give your ChatGPT dot its own @dotmail.com address (Customize > Contact info > Email), then email it a task, forward a thread or attachment, or CC it; only email from the address on your ChatGPT account can give it tasks; it can reply to everyone in To or Cc, so forward to the dot alone for a private reply; Pro and Business now, Plus coming soon, Enterprise off by default during the preview","url":"https://help.openai.com/en/articles/20001732-set-up-and-use-your-dots-email","kind":"docs"},
 {"label":"9to5Mac (2026-12-08), Zac Hall, 'OpenAI rolls out Dotmail email addresses for ChatGPT Dots': the address doesn't give the dot access to the rest of your mailbox; each dot gets one address that can't be changed later","url":"https://9to5mac.com/2026/12/08/openai-rolls-out-dotmail-email-addresses-for-chatgpt-dots-heres-how-to-set-it-up/","kind":"article"},
 {"label":"X post by @aileenvl (2026-12-09): her ChatGPT dot has its own email address; next speaking invite she'll forward the thread and ask 'When do I need to confirm, and how long is my slot?' (4 likes / 1 repost / 443 views, measured 2026-12-09)","url":"https://x.com/aileenvl/status/2130666525623484877","kind":"x"}])
add_tool(s,{"id":"chatgpt-dots","note":"Dotmail (Dec 8, 2026): your dot gets its own @dotmail.com address you forward or CC; it doesn't connect your inbox. Pro and Business first, Plus coming soon"})
add(by[s]['watch_out'],"With a ChatGPT dot, anyone you put in To or Cc can get its reply, sometimes without another approval. To get a private answer or a draft to check first, forward the email to the dot alone (OpenAI Help Center, Dec 2026). The address can't be changed later, so pick the handle carefully.")

s='small-business-receipt-matching'
add_sources(s,[
 {"label":"Claude Help Center, 'Use Intuit QuickBooks in Claude' (2026-12-08): add the Intuit QuickBooks plugin (Plugins > search QuickBooks > Add), connect your company and banks, then ask Claude to categorize a backlog, match transactions to invoices and bills, reconcile against bank statements, set vendor rules or check cash for payroll; US, all plans, web and desktop; you choose per tool whether it asks before changing anything","url":"https://support.claude.com/en/articles/18795823-use-intuit-quickbooks-in-claude","kind":"docs"},
 {"label":"YouTube: 'Introducing QuickBooks in Claude' by Intuit QuickBooks (2026-12-08) (1,006 views, measured 2026-12-09)","url":"https://www.youtube.com/watch?v=4DnsjRq1L0Y","kind":"youtube","stats":{"views":1006},"measured_at":"2026-12-09"}])
add_tool(s,{"id":"claude","note":"Intuit QuickBooks plugin (Dec 8, 2026, US, all plans): categorize, match to invoices and bills, reconcile; set it to ask before every change"})
add(by[s]['watch_out'],"If your books are in QuickBooks and you use Claude's QuickBooks plugin, leave approvals on 'Allow once'. 'Always allow', 'Allow for all scheduled runs', Auto or Skip mode let it change your books without asking, and an approved auto-add rule keeps adding future matches (Claude Help Center, Dec 2026).")

s='family-meal-plan-and-grocery-order'
add_sources(s,[
 {"label":"TechCrunch (2026-12-08), 'Nori launches an AI agent to help families manage their everyday lives': SuperNori plans a week of dinners around household size, preferences, allergies and saved recipes and sends the list to Instacart, asking for approval before ordering; $59.99 a year, on the Nori Family Hub now and app-only users next month","url":"https://techcrunch.com/2026/12/08/nori-launches-an-ai-agent-to-help-families-manage-their-everyday-lives/","kind":"article"},
 {"label":"GlobeNewswire (2026-12-08), Nori press release 'SuperNori Is Now Available': the proactive family agent opens to all Nori Family Hub and Nori AI Plus users","url":"https://www.globenewswire.com/news-release/2026/12/08/3417647/0/en/supernori-is-now-available-nori-opens-its-proactive-family-ai-agent-to-all-nori-family-hub-nori-ai-plus-users.html","kind":"article"}])

s='plan-gifts-for-everyone-on-your-list-and-hit-the-order-by-dates'
add_sources(s,[
 {"label":"Grok Bot changelog (1.9.0, 2026-12-08): a product offers Add to cart; a Cart button with the item count shows in the chat's header, Cart lists your items by store, Checkout asks the Bot to check out, and Clear cart, Remove and Cancel checkout are in its menus","url":"https://grok.com/product/bot/changelog","kind":"official"},
 {"label":"TeslaNorth (2026-12-09), 'Grok Bot Adds a Shopping Cart and Better Flight Search': the cart stays at the top of the chat and groups products by store, so you can compare a few things and decide without losing track","url":"https://teslanorth.com/2026/12/09/grok-bot-shopping-cart-flight-fares/","kind":"article"},
 {"label":"X post by @Kiiiiira777 (2026-12-09): his Grok Bot handled the holiday shopping for his whole family with the new in-chat cart, one cart for every store and one checkout (20 likes / 20 bookmarks / 166 views, measured 2026-12-09)","url":"https://x.com/Kiiiiira777/status/2130723650487587014","kind":"x"}])
add(by[s]['watch_out'],"Grok Bot's new in-chat cart (1.9.0, Dec 8, 2026) groups gifts by store, but 'Checkout asks the Bot to check out' and the changelog doesn't say whether that pays straight away. Open the cart and check each item, store and total before you say yes (SMF Clearinghouse, Dec 8, 2026).")
add_sources(s,[{"label":"SMF Clearinghouse (2026-12-08), 'Grok Bot 1.9.0 puts a cart in the chat': reads the changelog line closely; a cart is not the same as a paid order, and the page doesn't say whether Checkout pays immediately or still shows an order card","url":"https://www.smfclearinghouse.com/blog/2026-12-08-bot-19-puts-a-cart-in-the-chat/","kind":"article"}])

s='make-your-agent-prove-it-finished-the-job'
add_sources(s,[
 {"label":"Reddit r/AI_Agents, u/Antony_Richards (2026-07-19), 'One agent runs my mornings while I make the decisions': a top reply says the worst failure was an overnight run that crashed before doing any work, twice in a week, with no alert, which looked exactly like a quiet night; the fix was having every run log a start and an end and the next run check for runs that never finished, plus one checkable result per run rather than the agent's own summary (2 points / 24 comments as shown on 2026-12-09)","url":"https://www.reddit.com/r/AI_Agents/comments/1v10ihn/one_agent_runs_my_mornings_while_i_make_the/","kind":"reddit"}])
add(by[s]['watch_out'],"Silence isn't proof either. A scheduled run that crashes before it starts can look exactly like a quiet night with nothing to report. Ask your bot to note when each routine starts and finishes, and to tell you if one never finished (r/AI_Agents, 2026).")

json.dump(u,open(P,'w'),indent=1,ensure_ascii=False)
print('ok')
