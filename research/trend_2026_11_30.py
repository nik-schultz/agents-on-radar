# Midday trending 2026-11-30: extend existing use cases with measured, sourced data.
import json,urllib.request
P='data/use-cases.json'
u=json.load(open(P)); by={x['slug']:x for x in u}
M='2026-11-30'
def hn(i):
    h=json.load(urllib.request.urlopen(f'https://hn.algolia.com/api/v1/search?tags=story_{i}',timeout=20))['hits'][0]
    return h['points'],h['num_comments']
def add_sources(slug,new):
    x=by[slug]; have={s['url'] for s in x['sources']}
    x['sources']+=[s for s in new if s['url'] not in have]; x['last_checked']=M
def add(lst,item):
    if item not in lst: lst.append(item)

# Reuters tested Muse buying holiday gifts (Nov 30)
add_sources('plan-gifts-for-everyone-on-your-list-and-hit-the-order-by-dates',[
 {"label":"Reuters via CNBC TV18, 'Can an AI shopping assistant make Santa's job easier?' (2026-11-30): Reuters gave Meta's Muse a $200 budget to buy gifts for five fictional relatives by Nov 23 (test Nov 9-20); it asked about recipients and budget and asked for approval before buying, but Amazon blocks external agents, Target couldn't be scanned, and some purchases failed","url":"https://www.cnbctv18.com/technology/can-an-ai-shopping-assistant-make-santas-job-easier-20044557.htm","kind":"article"},
 {"label":"All Things Muse, 'Muse Bought Holiday Gifts in a Reuters Test, but Retailer Blockers Stopped 11 Purchases' (2026-11-30): five gifts bought within budget, 11 dead ends at checkout (Kohl's, Ulta, a Walmart login wall), only two arrived by the deadline, two a day late, one not yet","url":"https://www.allthingsmuse.com/articles/reuters-muse-holiday-gift-shopping-test/","kind":"article"},
 {"label":"X post by @Reuters (2026-11-30): 'When Reuters asked Meta's popular AI agent Muse to find holiday gifts for friends and family, it immediately responded with a can-do spirit, inquiring about the recipients and budget' (13 likes / 2 reposts / 6 replies / 33,126 views, measured 2026-11-30)","url":"https://x.com/Reuters/status/2127404784139248109","kind":"x"}])
add(by['plan-gifts-for-everyone-on-your-list-and-hit-the-order-by-dates']['watch_out'],"Don't leave late gifts to an agent's checkout. In Reuters' test, Muse hit 11 dead ends at store checkouts (bot blockers, login walls, stores that don't allow agent purchases) and only 2 of 5 gifts arrived by the deadline (Reuters, Nov 30). Let the bot pick and track; buy anything time-sensitive yourself.")

# Dwarf planet candidate found with Claude in public telescope archives (HN front page Nov 29)
p,c=hn(50693649)
add_sources('let-ai-agents-dig-through-public-data-for-your-hobby',[
 {"label":"Joshua Wolk, 'Claude and I Found a Dwarf Planet Candidate' (2026-11-11): traces in Rubin Observatory 2025 data, then 50 billion orbits tested against old public telescope images found it in 13 archive images from 2013-2019; about 590 km wide, filed with the Minor Planet Center and verified by a Rubin astronomer; a Claude model spotted a bug in the orbit code","url":"https://www.joshuawolk.com/writing/claude-and-i-found-a-dwarf-planet-candidate","kind":"article"},
 {"label":f"Hacker News 50693649: 'Claude and I found a dwarf planet candidate' ({p:,} points / {c:,} comments, measured {M})","url":"https://news.ycombinator.com/item?id=50693649","kind":"hn","stats":{"points":p,"comments":c},"posted_at":"2026-11-29","measured_at":M}])
add(by['let-ai-agents-dig-through-public-data-for-your-hobby']['watch_out'],"Big claims need outside checks. The dwarf planet find held up because an observatory astronomer verified it and it was filed with the Minor Planet Center, and a week of 'no proof' turned out to be a bug in the orbit code (Joshua Wolk, Nov 11). Ask your agents to report what could be wrong, not just what they found.")

# Landlord's AI assistant 'agreed' to a later rent date (WRAL, Nov 2026)
p,c=hn(50673521)
add_sources('make-a-customer-service-call',[
 {"label":"WRAL Investigates, 'Raleigh woman says company's AI agent confused her over rent. Now she's evicted.' (Nov 2026): an email from the leasing office, later blamed on its AI assistant 'Olivia' and not labelled as AI, said paying on Nov 30 'works'; she was locked out anyway","url":"https://www.wral.com/news/investigates/eviction-raleigh-apartment-ai-leasing-agent-november-2026/","kind":"article"},
 {"label":"WRAL Investigates, 'Exclusive: Apartment complex responds to AI bot eviction claims' (2026-11-25): the complex says a court had already ordered the eviction on Oct 23 and a payment arrangement wouldn't change the lockout; WRAL confirmed the court order and that some emails didn't disclose they were AI-generated","url":"https://www.wral.com/news/investigates/apartment-response-ai-bot-raleigh-eviction-november-2026/","kind":"article"},
 {"label":f"Hacker News 50673521: 'Woman evicted after landlord's AI assistant told her she could delay rent' ({p:,} points / {c:,} comments, measured {M})","url":"https://news.ycombinator.com/item?id=50673521","kind":"hn","stats":{"points":p,"comments":c},"posted_at":"2026-11-28","measured_at":M}])
add(by['make-a-customer-service-call']['watch_out'],"If a company's chat or email assistant agrees to something that matters (a payment date, a refund, an exception), have your bot ask for confirmation from a named person in writing and save it. In a Raleigh case, a leasing office's AI assistant emailed that a later rent date 'works', but a court eviction order was already in place (WRAL, Nov 2026).")

# Forklift driver's bot keeps track of where every RV unit is parked (Reddit r/AI_Agents via Agent Cookbook)
add_sources('ask-your-bot-where-you-put-things',[
 {"label":"Agent Cookbook, '8 Grok Bots for Email, Budget and Chores' (updated 2026-11-15), from u/supermario218 on Reddit r/AI_Agents: a forklift driver texts each move ('3657 rtp') to his work bot, which keeps a database of where every RV unit is parked and replies with the exact spot; he used to drive the yard about 100 times a day looking","url":"https://agentcookbook.dev/r/grok-bot-eight-bots-normal-life","kind":"article"}])

# Muse surfaced a free family event nearby (X, Nov 30)
add_sources('weekend-family-activities',[
 {"label":"X post by @bruno_munhoz (2026-11-30): after using Muse since day one, it found a free, family-friendly event close to his house to go to with his baby daughter and wife that he hadn't heard of (19 likes / 1 repost / 4 replies / 1,114 views, measured 2026-11-30)","url":"https://x.com/bruno_munhoz/status/2127209603964567998","kind":"x"}])

json.dump(u,open(P,'w'),indent=1,ensure_ascii=False)
print('ok')
