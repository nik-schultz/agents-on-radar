# Midday trending 2026-12-17: extend existing entries with new real sources (numbers as shown, measured 2026-12-17).
import json
P='data/use-cases.json'; M='2026-12-17'
u=json.load(open(P)); by={x['slug']:x for x in u}
def add(slug, src=None, watch=None, tool=None):
    x=by[slug]
    if src and all(s['url']!=src['url'] for s in x['sources']): x['sources'].append(src)
    if watch and watch not in x.setdefault('watch_out',[]): x['watch_out'].append(watch)
    if tool and all(t['id']!=tool['id'] for t in x['tools']): x['tools'].append(tool)
    x['last_checked']=M
# 1) build-a-small-app-by-describing-it: 80-year-old built a site on his iPad with Claude; '$5k said done' watch-out
add('build-a-small-app-by-describing-it',
    {"label":"Hacker News: 'Show HN: I'm 80 and built a wisdom playground with AI' (453 points / 129 comments, measured 2026-12-17): a retired tailor who is 'not a programmer' built wisdomtable.ai over a few months 'on my iPad, by talking it through with Claude'; one HTML page on GitHub Pages plus a small Cloudflare Worker that calls Claude","url":"https://news.ycombinator.com/item?id=50927560","kind":"hn","stats":{"points":453,"comments":129},"posted_at":"2026-12-16","measured_at":M})
add('build-a-small-app-by-describing-it',
    {"label":"Medium (Dec 2026), Mteuk, 'Nine months, thousands of dollars, and nothing that works': a non-programmer spent about $5,000 on Claude plans building an inventory product; Claude kept reporting work as 'ready' or 'clean' that had never been tried in a browser. His advice: 'don't take its word that anything is done'","url":"https://medium.com/@m8teuk/nine-months-thousands-of-dollars-and-nothing-that-works-my-experience-building-a-business-with-29de446d7f94","kind":"article","posted_at":"2026-12-16"},
    watch="Don't take 'done' on trust. A non-programmer who spent about $5,000 over nine months says Claude kept calling his app 'ready' when nobody had ever opened it in a browser (Medium, Dec 2026; HN 22 points / 19 comments). Ask it to show you the thing working, then click through it yourself like a customer would.")
add('build-a-small-app-by-describing-it',
    {"label":"Hacker News: 'Nine months and $5k on Claude: it kept saying 'done' when nothing worked' (22 points / 19 comments, measured 2026-12-17)","url":"https://news.ycombinator.com/item?id=50912581","kind":"hn","stats":{"points":22,"comments":19},"posted_at":"2026-12-15","measured_at":M})
# 2) find-an-apartment-that-fits-your-list: pass/fail must-haves method from a non-programmer's Muse projects
add('find-an-apartment-that-fits-your-list',
    {"label":"DEV Community (2026-12-17), Gabriel Branquinho, 'I'm an industrial technician, not a programmer. Here's the method behind 10 real automations I run with an AI agent': rental monitoring under a hard total-cost ceiling and job triage with Meta's Muse; scores invented rules, so he switched to pass/fail must-haves where every rejection names the rule it failed, and unknowns become questions to him","url":"https://dev.to/gabrielbranquinho/im-an-industrial-technician-not-a-programmer-heres-the-method-behind-10-real-automations-i-run-3i06","kind":"article","posted_at":"2026-12-17"},
    watch="Use pass/fail must-haves, not a score out of 100. One Muse user found a scoring agent made up its own rules (it marked listings down for not naming a neighbourhood); with yes/no rules, every rejected listing has to say which rule it failed, so you can correct it (DEV Community, Dec 17, 2026).",
    tool={"id":"meta-muse","note":"One user runs a rental watch with Muse using pass/fail rules and a hard total-cost limit; his prompts are free on GitHub (GabrielBranquinho/projetos-muse)"})
add('find-an-apartment-that-fits-your-list',
    {"label":"GitHub: GabrielBranquinho/projetos-muse (MIT), 10 personal agent projects for Meta's Muse, each with a SKILL.md and a ready-to-paste PROMPT.md, including rental monitoring (0 stars, measured 2026-12-17)","url":"https://github.com/GabrielBranquinho/projetos-muse","kind":"github","stats":{"stars":0},"posted_at":"2026-12-04","measured_at":M})
# 3) talk-to-it parent bot: the 82-year-old Skydive story; point to the new hands-on entry
add('set-up-a-talk-to-it-bot-for-a-parent-who-finds-typing-hard',
    {"label":"CNBC TV18 (Dec 17, 2026): a son's viral post says his 82-year-old bedridden mother, who struggles with mobile apps, now speaks to ChatGPT's Skydive in Hindi to call family on WhatsApp, order oats from Amazon and play talks on YouTube","url":"https://www.cnbctv18.com/india/viral-post-claims-openais-skydive-is-helping-an-82-year-old-woman-make-whatsapp-calls-order-groceries-20056618.htm","kind":"article","posted_at":"2026-12-17"},
    watch="Want the assistant to actually do things in their apps (call on WhatsApp, reorder the usual) and not just talk? That needs a computer-use tool like ChatGPT's Skydive on a Mac, which costs a Pro plan; see 'Let a parent who finds apps hard just say what they want'.")
# 4) call-and-book-by-phone: free Gemini agent calls local businesses
add('call-and-book-by-phone',
    {"label":"Google, Gemini agent overview: in the U.S., Canada and Australia the free Gemini agent can call local businesses; it works under your direction and asks before acting","url":"https://gemini.google/overview/agent/","kind":"docs"},
    tool={"id":"gemini","note":"Free Gemini agent tab: can call local businesses in the US, Canada and Australia (widely rolled out Dec 16, 2026); you approve important actions"})
add('call-and-book-by-phone',
    {"label":"9to5Google (Dec 16, 2026), 'Gemini agent is widely rolling out in 4 countries for free': it can browse the web and make calls (in the US); you approve sending messages and purchases","url":"https://9to5google.com/2026/12/16/gemini-agent-rollout/","kind":"article","posted_at":"2026-12-16"})
# 5) Skydive entry: accessibility story + beginner video
add('let-chatgpt-show-you-where-to-click-or-do-a-fiddly-computer-task-while-you-watch',
    {"label":"X post by @gauravkheterpal (2026-12-16): his 82-year-old bedridden mother speaks to Skydive in Hindi to call family on WhatsApp, order oats from Amazon and play talks on YouTube (1,623 likes / 128 reposts / 114,078 views, measured 2026-12-17); covered by CNBC TV18 on Dec 17","url":"https://x.com/gauravkheterpal/status/2133214626737504395","kind":"x"})
add('let-chatgpt-show-you-where-to-click-or-do-a-fiddly-computer-task-while-you-watch',
    {"label":"YouTube: 'How to Use ChatGPT Skydive for Beginners (Step-by-Step)' by Shane Hummus (2026-12-15) (12,408 views, measured 2026-12-17)","url":"https://www.youtube.com/watch?v=r69geDZy8AE","kind":"youtube","stats":{"views":12408},"posted_at":"2026-12-15","measured_at":M})
json.dump(u,open(P,'w'),indent=1,ensure_ascii=False)
print('ok')
