import sys,pathlib,re
R=pathlib.Path(sys.argv[1]); p=R/"12-sources.md"; t=p.read_text("utf-8")
D={
"check1-bilibili-blueprints":"Where drawings are learnt (Chinese, 2024)","check1-bilibili-survival-guide":"What lies where in survival mode, clay bottle (Chinese, 2023)",
"check1-gameskinny-crafting":"Recipes, a further source","check1-godisageek-flamekeeper":"Ritual of Flame; nothing beyond the studio's post",
"check1-jeuvideo-guide":"Levels, against the other sources","check1-nexus-mod3":"A mod with recipes of its own; nothing used","check1-nexus-timescale":"Length of day and night by a mod's page",
"check1-rulespal-boardgame":"A board game of the same name; not proven to belong to the studio, so not used",
"check1-steam-death-2022":"Dying alone and together (2022)","check1-steam-food-values-2018":"Food values of 2018","check1-steam-plants-15":"The 15 plants that grow (2019)","check1-steam-raft-2019":"Place of the raft challenge (2019)","check1-steam-ritual-2024":"Rewards of the Ritual of Flame (2024)",
"check1-steaminputdb":"Players' pad layouts; not the game's own buttons","check1-techraptor-starter":"Limits of the bag, strength, three pad buttons (2023)",
"check1-yekbot-curatives":"Cures, early access; nothing new","check1-yekbot-plants":"Plants, early access; nothing new",
"repair1-gamerant-fats":"Values of eggs, tins, dried beef, crisps, nuts (August 2022)","repair1-entrafun-food":"Values of nine foods (June 2025)","repair1-gamepressure-blueprints":"Five first recipes",
"repair1-gamepressure-crafting":"Six things at most on the crafting stone","repair1-gamepressure-starting":"First steps; nothing new","repair1-yekbot-survival":"What breaking down gives, limits of sanity (no date)",
"repair1-steam-support-guide-2024":"Names of the saved games","repair1-creepyjar-help-saves":"Numbers of the slots, by the studio","repair1-gameskinny-save":"Saving (2021)","repair1-steam-saving-2025":"Two saves that spoil each other (2025)",
"repair1-steam-custom-save-2019":"Nothing used","repair1-igm-crafting":"Costs of two shelters (Russian, 2026)","repair1-rutab-guide":"Colours of the outline, six things on the stone (Russian, 2019)","repair1-gamepur-hut":"Cost of the hut",
"repair1-gameskinny-shelters":"Costs of shelters in 2018","repair1-steam-sort-bag-2019":"Key and pad button that sort the bag","repair1-steam-bag-keys-2022":"Keys in the bag","repair1-steam-keys-2023":"Keys, what the tutorial teaches","repair1-steam-armor-key-2021":"Keys to the body view"}
h="| Address | Read | What came from it |\n|---|---|---|\n"
i=t.index("## Web pages"); a=t.index(h,i)+len(h); b=t.index("\n\n",a)
rows=t[a:b].split("\n"); have={r.split("|")[1].strip() for r in rows}
key=lambda r:r.split("|")[1].strip().split("//")[1].replace("www.","").lower()
print("sorted before:",rows==sorted(rows,key=key),len(rows))
for k,v in D.items():
    u=(R/f"_work/pages/{k}.txt").read_text("utf-8").splitlines()[0].replace("ADDRESS: ","").strip()
    if u in have: print("there already",k); continue
    rows.append(f"| {u} | 2026-12-29 | {v} |"); have.add(u)
rows.sort(key=key); print(len(rows)); t=t[:a]+"\n".join(rows)+t[b:]
def r(x,y):
    global t
    assert t.count(x)==1,(t.count(x),x); t=t.replace(x,y)
r("(w1 for the first half of the manual, w2 for the second)","(w1 for the first half of the manual, w2 for the second, check1 for the check, repair1 for the repair after it)")
r("| last.fm, album page |","| corrosionhour.com, crafting guide | came back empty | nothing; three other guides hold the recipes |\n| trueachievements.com, a comment page | error at its site | perhaps hints on the challenges |\n| last.fm, album page |")
r("53 from players' public screenshots on Steam;","53 from players' public screenshots on Steam (in two of them, 055 and 081, a player's name is covered by us);")
r("the full list of buttons on pads;","the full list of buttons on pads; the costs of buildings added since 2022 (three searches, one of them in Russian); figures for honey, crab, snail and prawn;")
p.write_text(t,"utf-8")
# notes
n=R/"_work/notes.md"; s=n.read_text("utf-8")
def q(x,y):
    global s
    assert s.count(x)==1,(s.count(x),x); s=s.replace(x,y)
q("- Still not found: about 240 food values, about 20 recipes, eight of the 15 plants that grow, time limits","- Still not found: more than 200 food values (honey, crab, snail, prawn, armadillo, caiman, anteater among them), about 20 recipes, time limits")
q("saves on the hardest level, option ranges, pad buttons,","saves on the hardest level, option ranges, most pad buttons (seven are known, 07), when the autosave of the patch notes works,")
q("- Length of a day: sources differ (01, \"Time\").","- Length of a day: 24 (players), 30 (a mod's page) or 42 (PinDrop) real minutes; all stand in 01, section 4, the other files point there. Only a stopwatch in the game can settle it.")
q("- What a player alone in survival mode loses on death stands in no source clearly (01, section 19).","- Dying alone in survival mode: one discussion of November 2022 says that only an earlier save helps (01, section 19); no second source.\n- Food values of 2018 and 2022 and the list of the 15 plants (2019) come from one page each; the manual gives their dates.\n- **Players' name:** 029 and 079 were dropped, 055 and 081 covered. Working copies in `_work/sheets/` and `_work/view/` (made before) may still show it.\n- Searches of the first repair (8) brought nothing on: costs of buildings since 2022, warriors in each wave, a full pad list, ranges of the options. reddit.com can't be searched from here.\n- Not used: `rulespal.com`, a board game of the same name whose owner isn't named.")
n.write_text(s,"utf-8")
