import sys
base = "D:/Omar Games/games/049-gylt/"
def run(edits):
    texts, bad = {}, 0
    for e in edits:
        f, old, new = e[:3]
        if f not in texts: texts[f] = open(base + f, encoding="utf-8", newline="").read()
        n = texts[f].count(old)
        if n != 1:
            print("NOT APPLIED", f, repr(old[:80]), "found", n); bad += 1; continue
        texts[f] = texts[f].replace(old, new)
    for f, t in texts.items():
        open(base + f, "w", encoding="utf-8", newline="").write(t)
    print("edits:", len(edits) - bad, "applied,", bad, "failed")
S = "05-story-and-characters.md"
run([
(S, """This file tells everything, also the endings. Sources: Wikipedia (plot), the task notes read off the map screens in `images/`, two guides, interviews, press and player reviews. What only one player concluded is marked as theory.""",
"""This file tells everything, also the endings. Sources: Wikipedia (plot), the task notes read off the map screens, two guides, the story scenes and memory pictures in `images/`, interviews, press and player reviews. Screen texts from German pictures are given as "(translated)". What only one player concluded is marked as theory."""),
(S, """crash near the cable car station.""", """crash near the cable car station (`images/004-cutscene-bike-escape-in-snow.jpg`, `006-cutscene-bike-is-busted.jpg`)."""),
(S, """3. **The glimpse.** The town is a ruin. At a window of the school stands Emily. Sally hides from the first monsters, takes a key from the janitor's office and goes in.""",
"""3. **The glimpse.** The town is a ruin. At a lit window of the school stands Emily with her teddy bear; Sally calls to her: "There she is! Emily! Can you see me? Emily! Don't run away, I'm coming!" (translated, `102-emily-at-the-lit-window.jpg`). Sally hides from the first monsters, takes a key from the janitor's office and goes in."""),
(S, """4. **First floor.** Eyes block the doors. Wooden dolls stand in corridors and toilets and act out scenes of bullying. A stone figure in a wheelchair is set free by a red stone and leaves a piece of paper: "What does this all mean?" A giant of fire, later known as Violence, drives Sally out of the building (read from the pictures and the next task).""",
"""4. **First floor.** Eyes block the doors, and before them lies the first diary, "First Day at Bachman School", with the line "I don't like it here ..." (translated, `100-diary-popup-first-day-before-eyes.jpg`). Wooden dolls stand in corridors and toilets and act out scenes of bullying. Before a wall of insults Sally says "I should be used to it" (translated, `101-insult-wall-i-should-be-used-to-it.jpg`). A stone figure in a wheelchair is set free by a red stone and leaves a piece of paper; the subtitle there reads "What does this all mean? Where was she?" (`028-first-inhabitant-in-wheelchair.jpg`). In a room strung with coloured bulbs lies a big torch; Sally: "I gave that to Emily a long time ago" (translated, `103-torch-she-once-gave-emily.jpg`, `106-room-with-coloured-lights.jpg`). A giant of fire, later known as Violence, drives Sally out of the building (read from the pictures and the next task)."""),
(S, """The doors to the hall are locked: "It feels like someone's locking every important door on purpose." Inside, Emily hangs tied up in the light of the stage before rows of empty seats, tormented by the spider.""",
"""The doors to the hall are locked; the task text on the map says "It feels like someone's locking every important door on purpose." Inside, Emily hangs like a puppet from strips of film above rows of empty seats, tormented by the spider (`107-emily-strung-up-as-puppet.jpg`)."""),
(S, """A giant monster (surely the one called Helplessness) takes Emily away into the mine.""",
"""A giant monster (most likely the one called Helplessness) takes Emily away into the mine."""),
(S, """12. **The mine.** The old man, Charon, meets Sally at the school entrance and shows her the way. She goes down without her tools, finds Emily, and they make peace while they run.""",
"""12. **The mine.** The old man, Charon, meets Sally at the school entrance and shows her the way. She goes down without her tools, finds Emily, and they make peace while they run: "Oh no! Run, Emily! Run!" (translated, `126-mine-run-emily-run.jpg`); a dark masked giant comes after them through the rock (`127-chase-by-masked-giant-in-tunnel.jpg`)."""),
(S, """13. **The station.** Behind them the world falls apart. Charon says that each traveller needs a ticket, and there is only one.""",
"""13. **The station.** Behind them the world falls apart (`125-cousins-embrace-among-sparks.jpg`). Charon says that each traveller needs a ticket, and there is only one (`118-ink-ticket-choice-at-cable-car.jpg`)."""),
(S, """| Choice | What happens | Achievement |
|---|---|---|
| Sally takes the cable car | Emily stays and is lost with the dark world. Sally goes on hanging up posters although she knows the truth | I Just Can't Stay Here |
| Emily gets the ticket | Emily returns to school; now posters of Sally hang on the walls | I Simply Can't Go Back |
| All ten stone people were freed, then ask the old man | He understands that the scraps of paper are pieces of a ticket. Both girls go home. Emily gives him her teddy bear; the bear outlasts the dark world, he does not | You Both Deserve to Go |""",
"""| Choice | What happens | Achievement | Picture |
|---|---|---|---|
| Sally takes the cable car | Emily stays and is lost with the dark world. Sally goes on hanging up posters although she knows the truth | I Just Can't Stay Here | |
| Emily gets the ticket | Sally stays behind among the monsters (`119`); in the real world a new poster hangs at the school gate: "Sally Kauffman", 11 years old (`120`) | I Simply Can't Go Back | `119-ink-sally-left-among-monsters.jpg`, `120-ink-ending-poster-of-sally.jpg` |
| All ten stone people were freed, then ask the old man | Sally pours the paper scraps into his hands (`121`); he understands that they are pieces of a second ticket. Emily holds her panda up to him, Sally hugs him, "Go now. Quickly! Go!" (translated, `122`). Both girls go home; the bear outlasts the dark world, he does not | You Both Deserve to Go | `121-ink-paper-scraps-to-old-man.jpg`, `122-ink-old-man-says-go.jpg`, `123-ink-old-man-green-eyes.jpg` |"""),
(S, """- **Looks:** brown hair to the chin, red wool coat with white knitted collar, jeans, red canvas shoes, grey-green rucksack with the torch hanging from it. One green and one brown eye; the game never says why (GamingTrend, P445).""",
"""- **Looks:** brown hair to the chin, red wool coat with white knitted collar, jeans, red canvas shoes, grey-green rucksack with the torch hanging from it. A very large round head with big eyes (`105-sally-close-up-at-cable-car.jpg`); one green and one brown eye; the game never says why (GamingTrend, P445). The ink scenes draw her with black hair."""),
(S, """- **Fault:** she grew out of playing with a much younger cousin and looked away when others were cruel. She is herself bullied.""",
"""- **Fault:** she grew out of playing with a much younger cousin and looked away when others were cruel. She is herself bullied ("I should be used to it", translated, `101`)."""),
(S, """- **Looks:** short blond hair, dark green coat; on the poster drawn with a hair band. No picture of her game model was found.""",
"""- **Looks:** short blond bob with a pink or violet hair band, green hooded jacket, a worn teddy bear that the ink scenes draw as a panda (`102-emily-at-the-lit-window.jpg`, `107-emily-strung-up-as-puppet.jpg`, `126-mine-run-emily-run.jpg`). Much smaller than Sally, with the same round head."""),
(S, """- **Personality:** hurt, proud, does not want to be saved by the person who let her down. Loves her teddy bear; a diary called "My Grandpa" and memory pictures called "Reading at Night" and "Friends Playing" hint at better days (guess from the titles).""",
"""- **Personality:** hurt, proud, does not want to be saved by the person who let her down. Loves her teddy bear; her memory pictures (section 5) and a diary called "My Grandpa" show better days."""),
(S, """- **Looks:** hat with a light band, grey hair, dark glasses, heavy coat.""",
"""- **Looks:** hat with a light band, long white-grey hair and beard, dark glasses, heavy coat (`011-old-man-at-the-ticket-window.jpg`). In the ending scene the glasses are clear and the eyes glow green (`123-ink-old-man-green-eyes.jpg`). One ink scene shows him beside Sally at a telescope on a roof (`124-ink-old-man-and-telescope-on-roof.jpg`)."""),
(S, """## 5. Theme and message""",
"""## 5. Emily's memory pictures

Six framed pictures hang in the school and the other buildings; a torch beam shatters the glass and the memory appears, painted in warm colours, "a drawing. It looks like one of Emily's memories" (text under `116`).

| Picture | What it shows | File |
|---|---|---|
| Friends Playing | the girls on a road play mat with toy cars in a sunny child's room, a box marked "EMILY'S TOYS" | `114-memory-picture-friends-playing.jpg` |
| Goodbye | the bigger girl hugs the small one by a white fence while a man loads a car | `115-memory-picture-goodbye.jpg` |
| Reading at Night | both under a blanket with a torch and a book | `116-memory-picture-reading-at-night.jpg` |
| At the New House | an old man kneels beside the small girl in a living room with a telescope, a world map, a panda and city towers outside | `117-memory-picture-at-the-new-house.jpg` |
| A Sad Day | in the Arts Center warehouse, behind a fire (Steam guide); no picture found | |
| sixth, name not given | in the gym, below the control room (Steam guide); no picture found | |

Reading of them (guess): the cousins were close, a move parted them, and Emily had an old man (perhaps the grandfather of the diary) and his telescope. One player sums up that Emily later moved to Sally's town and vanished not long afterwards (N26). The telescope returns beside Charon (`124`); what that means is not stated anywhere I read.

## 6. Theme and message"""),
(S, """## 6. Tone and humour""", """## 7. Tone and humour"""),
(S, """## 7. How the story is told""", """## 8. How the story is told"""),
(S, """## 8. Open questions and holes""", """## 9. Open questions and holes"""),
(S, """## 9. What is "not for ours\"""", """## 10. What is "not for ours\""""),
(S, """| Pictures of memory | short and warm | only six, easy to miss |""", """| Pictures of memory | short, warm, painted in another style | only six, easy to miss |"""),
])
