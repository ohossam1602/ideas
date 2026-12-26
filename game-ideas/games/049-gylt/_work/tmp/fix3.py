base = "D:/Omar Games/games/049-gylt/"
def run(edits):
    texts, bad = {}, 0
    for f, old, new in edits:
        if f not in texts: texts[f] = open(base + f, encoding="utf-8", newline="").read()
        n = texts[f].count(old)
        if n != 1:
            print("NOT APPLIED", f, repr(old[:80]), "found", n); bad += 1; continue
        texts[f] = texts[f].replace(old, new)
    for f, t in texts.items():
        open(base + f, "w", encoding="utf-8", newline="").write(t)
    print("edits:", len(edits) - bad, "applied,", bad, "failed")
A, S, D, I = "04-art-and-look.md", "05-story-and-characters.md", "09-what-players-disliked.md", "images/index.md"
run([
(A, "| Sally | roughly five heads high; round cheeks, big eyes, small nose; coat as one simple bell shape; stick-thin legs, big shoes | `057-tv-wall-with-walking-doll.jpg`, `008-sally-close-up-in-snowy-wood.jpg` |",
    "| Sally | roughly five heads high; round cheeks, big eyes, small nose; coat as one simple bell shape; stick-thin legs, big shoes | `057-tv-wall-with-walking-doll.jpg`, `105-sally-close-up-at-cable-car.jpg`, `008-sally-close-up-in-snowy-wood.jpg` |"),
(A, "| Emily | smaller, short blond hair, dark green coat, freckled face. Found only as painting and sticker, not as game model | `002-sally-shields-emily-key-art.jpg`, `099-collectors-edition-props-and-stickers.jpg` |",
    "| Emily | much smaller, round head, short blond bob with a pink or violet hair band, green hooded jacket, teddy bear hugged to the chest; same skin and eye style as Sally | `102-emily-at-the-lit-window.jpg`, `107-emily-strung-up-as-puppet.jpg`, `126-mine-run-emily-run.jpg`; painted: `002-sally-shields-emily-key-art.jpg` |"),
(A, "one big red eye on a shoulder (the weak point in the fight), an iron ball on a chain",
    "one big red eye on a shoulder (light on it makes him charge; water is what hurts him), an iron ball on a chain"),
(A, "| School, first floor | grey-green and brown-red | white torch cone | `033-mannequins-replay-a-bullying-scene.jpg`, `027-infirmary-with-pink-diary.jpg` |",
    "| School, first floor | grey-green and brown-red; one room warm with coloured bulbs | white torch cone | `033-mannequins-replay-a-bullying-scene.jpg`, `027-infirmary-with-pink-diary.jpg`, `106-room-with-coloured-lights.jpg` |"),
(A, ", `051-emilys-hideout-blanket-tent.jpg`, `106-room-with-coloured-lights.jpg` |", ", `051-emilys-hideout-blanket-tent.jpg` |"),
(A, "No change of day: the only daylight we could find is in the title picture (the endings are not shown in any picture we could open).",
    "The play itself has no change of day: daylight comes only in the title picture, in the drawn ending at the school gate (`120-ink-ending-poster-of-sally.jpg`) and in the painted memories (`115-memory-picture-goodbye.jpg`, `117-memory-picture-at-the-new-house.jpg`)."),
(A, "| Throw | broad white arc | `080-throwing-can-at-basketball-hoop.jpg` |",
    "| Throw | broad white arc | `080-throwing-can-at-basketball-hoop.jpg` |\n| Freeing a stone person | a red glow runs from her hand into the body | `111-quartz-frees-a-stone-inhabitant.jpg` |\n| See-through enemy | a glassy body seen only by its outline and highlights in a light shaft (guess: an invisible one made visible) | `108-see-through-monster-in-foyer.jpg` |\n| World tearing apart | streaks of white-green light behind the girls | `125-cousins-embrace-among-sparks.jpg` |"),
(A, "No blood is needed anywhere: harm is shown as light, ash and ice.",
    "There is almost no blood: the ESRB rating names only mild blood (splashes of blood-like fluid from the eye stalks, red dust round some statues). Harm is shown mostly as light, ash and ice."),
(A, "`123-ink-old-man-green-eyes.jpg`). A few short scenes use the game models instead.",
    "`123-ink-old-man-green-eyes.jpg`).\n\nOther scenes use the game models in close shots, some with a \"Weiter\" (continue) button in the corner (`103-torch-she-once-gave-emily.jpg`, `104-sally-studies-fire-extinguisher.jpg`, `105-sally-close-up-at-cable-car.jpg`). A third style is kept for Emily's memories: soft, warm, fully painted picture-book art, unlike both (`114-memory-picture-friends-playing.jpg`, `115-memory-picture-goodbye.jpg`, `116-memory-picture-reading-at-night.jpg`, `117-memory-picture-at-the-new-house.jpg`)."),
(A, "- Flat textures on side objects. One critic: \"almost reminiscent of\" late PS3 and Xbox 360 games (Games Asylum); another in 2020: a 2011 game \"in shinier clothes\" (Film Stories).",
    "- Flat textures on side objects (WayTooManyGames). One critic of the 2019 version found the whole game old: \"a game from 2011 in shinier clothes\" (Film Stories)."),
(D, "### 22. An old look and drawn scenes\nGames Asylum says it looks at times like a late PlayStation 3 or Xbox 360 game; Game Rant dislikes the comic scenes. NaviGames and others like them. **For a new game:** consistency is worth more than expense.",
    "### 22. Nothing new, and drawn scenes that jar\n\"a game from 2011 in shinier clothes\" (Film Stories, 2020); \"nothing here you haven't seen before\" about the first half (Games Asylum). Game Rant dislikes the comic scenes; NaviGames and others like them. **For a new game:** one idea nobody has seen early in the game, and one drawing style from start to end."),
(S, "At a lit window of the school stands Emily with her teddy bear; Sally calls to her:",
    "At a window of the school stands Emily (GamingTrend); the picture of her at a lit window with her teddy bear fits that first sighting (guess). Sally calls to her:"),
(S, "Six framed pictures hang in the school and the other buildings;",
    "Six framed pictures hang in the school, outdoors and in the other buildings;"),
(S, "| Picture | What it shows | File |\n|---|---|---|\n| Friends Playing | the girls on a road play mat with toy cars in a sunny child's room, a box marked \"EMILY'S TOYS\" | `114-memory-picture-friends-playing.jpg` |\n| Goodbye | the bigger girl hugs the small one by a white fence while a man loads a car | `115-memory-picture-goodbye.jpg` |\n| Reading at Night | both under a blanket with a torch and a book | `116-memory-picture-reading-at-night.jpg` |\n| At the New House | an old man kneels beside the small girl in a living room with a telescope, a world map, a panda and city towers outside | `117-memory-picture-at-the-new-house.jpg` |\n| A Sad Day | in the Arts Center warehouse, behind a fire (Steam guide); no picture found | |\n| sixth, name not given | in the gym, below the control room (Steam guide); no picture found | |",
    "| Picture | Where (Steam guide) | What it shows | File |\n|---|---|---|---|\n| Friends Playing | library, first floor | the girls on a road play mat with toy cars in a sunny child's room, a box marked \"EMILY'S TOYS\" | `114-memory-picture-friends-playing.jpg` |\n| Goodbye | outdoors, doghouse passage behind the gas station alley | the bigger girl hugs the small one by a white fence while a man loads a car | `115-memory-picture-goodbye.jpg` |\n| Reading at Night | second floor, dead end by a vending machine | both under a blanket with a torch and a book | `116-memory-picture-reading-at-night.jpg` |\n| At the New House | Auditorium, second floor | an old man kneels beside the small girl in a living room with a telescope, a world map, a panda and city towers outside | `117-memory-picture-at-the-new-house.jpg` |\n| A Sad Day | Arts Center warehouse, behind a fire | no picture found | |\n| sixth, name not given | gym, below the control room | no picture found | |"),
(S, "| Sally takes the cable car | Emily stays and is lost with the dark world. Sally goes on hanging up posters although she knows the truth | I Just Can't Stay Here | |",
    "| Sally takes the cable car | Emily stays and is lost with the dark world. Sally goes on hanging up posters although she knows the truth | I Just Can't Stay Here | `128-ink-sally-in-cabin-emily-outside.jpg` (match guessed from the staging) |"),
(S, "| Emily gets the ticket | Sally stays behind among the monsters (`119`); in the real world a new poster hangs at the school gate: \"Sally Kauffman\", 11 years old (`120`) |",
    "| Emily gets the ticket | Sally stays behind among the monsters (`119`); Emily returns to school, and now a new poster hangs at its gate: \"Sally Kauffman\", 11 years old (`120`) |"),
(S, "13. **The station.** Behind them the world falls apart (`125-cousins-embrace-among-sparks.jpg`). Charon says",
    "13. **The station.** Behind them the world falls apart (one scene shows the girls holding each other before the school steps while the air tears into sparks, `125-cousins-embrace-among-sparks.jpg`; where it falls in the order is not clear from any source). Charon says"),
(I, "An unseen enemy made just visible as a refraction in a light shaft.",
    "Perhaps an unseen enemy made visible (guess): a body drawn only by outline and highlights in a light shaft."),
])
