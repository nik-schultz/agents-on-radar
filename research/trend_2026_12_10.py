# Midday trending 2026-12-10: extend existing use cases with measured, sourced data.
import json
P='data/use-cases.json'
u=json.load(open(P)); by={x['slug']:x for x in u}
M='2026-12-10'
def add_sources(slug,new):
    x=by[slug]; have={s['url'] for s in x['sources']}
    x['sources']+=[s for s in new if s['url'] not in have]; x['last_checked']=M
def add(lst,item):
    if item not in lst: lst.append(item)
def add_tool(slug,tool):
    if tool['id'] not in [z['id'] for z in by[slug]['tools']]: by[slug]['tools'].append(tool)

s='ask-your-bot-where-you-put-things'
add_sources(s,[
 {"label":"Google Home Release Notes (2026-12-09), 'Saved info for Gemini for Home': Google Home Premium subscribers in the US can say 'Remember the emergency flashlight is in the basement closet' and ask for it later by voice; on Premium Advanced, saved details like a pet's name or your car's make and colour also work in camera searches ('Is my car in the driveway?'); rolling out over the coming weeks","url":"https://support.google.com/googlehome/blog/480804171/google-home-release-notes-december-9th?hl=en","kind":"official"},
 {"label":"The Verge (2026-12-10), Andrew Liszewski, 'You can now ask Gemini for Home to remember things you might forget': keep track of where you hid a birthday gift; everything saved can be seen and deleted in Saved Info in the Google Home app and is kept for 12 months after a Premium subscription ends","url":"https://www.theverge.com/tech/1053563/google-gemini-for-home-assistant-remember-saved-info","kind":"article"}])
add_tool(s,{"id":"gemini","note":"Gemini for Home on Google and Nest speakers (US, Google Home Premium, from Dec 9, 2026): 'Hey Google, remember the spare keys are in the hall drawer', then 'where are the spare keys?'"})
add(by[s]['watch_out'],"If you use a smart speaker for this, remember that anyone in the house can ask it too. With Gemini for Home, saved details sit in Saved Info in the Google Home app, where you can delete them, and are kept for 12 months after a Premium subscription ends (The Verge, Dec 2026). Don't save passwords or where valuables are hidden.")

s='prepare-for-a-doctor-visit'
add_sources(s,[
 {"label":"ChatGPT release notes (2026-12-09): in the US you can now connect Labcorp and Quest Diagnostics lab results to Health in ChatGPT to see how they've changed over time or prepare questions for your next doctor's visit, and find doctor appointments through Zocdoc or lab appointments, then book on their site","url":"https://help.openai.com/en/articles/6825453-chatgpt-release-notes","kind":"docs"},
 {"label":"OpenAI Help Center, 'Health in ChatGPT': ask it to compare a new result with prior tests or summarize what has changed since your last appointment, using the records you choose to connect; not intended for diagnosis or treatment","url":"https://help.openai.com/en/articles/20001036-health-in-chatgpt","kind":"docs"}])
add(by[s]['watch_out'],"In the US, Health in ChatGPT can now read your connected Labcorp or Quest results, so you don't have to type the numbers in. It's still a way to prepare questions, not a diagnosis; check anything important with your doctor (OpenAI Help Center, Dec 2026).")

s='have-your-bot-make-a-party-invite-or-flyer-and-fix-one-thing-at-a-time'
add_sources(s,[
 {"label":"Product Hunt daily leaderboard, Dec 9, 2026: Nano Banana 3 'Google's image model with 8K output, transparency and layers' #6 (167 upvotes / 4 comments) and Cora by Canva 'Canva's AI agent that builds whole projects, fully editable' #8 (133 upvotes / 3 comments), checked 2026-12-10","url":"https://www.producthunt.com/leaderboard/daily/2026/12/9","kind":"article","stats":{"upvotes":133,"comments":3},"posted_at":"2026-12-09","measured_at":M}])

s='build-a-second-brain-your-bot-reads'
add_sources(s,[
 {"label":"X post by @aiedge_ (2026-12-09), 'How to give Grok Bot a second brain with Obsidian - step-by-step': make an Obsidian vault (a folder of plain text notes on your computer), connect it to Grok Bot, and let the bots read and write notes there (57 likes / 6 reposts / 148 bookmarks / 11,520 views, measured 2026-12-10)","url":"https://x.com/aiedge_/status/2130733471945588815","kind":"x"}])

json.dump(u,open(P,'w'),indent=1,ensure_ascii=False)
print('ok')
