import io, sys
sys.stdout.reconfigure(encoding="utf-8")
BASE = "D:/Omar Games/games/037-five-nights-at-freddys/"
E = []
def e(f, old, new):
    E.append((f, old, new))

e("11-how-ours-could-be-better.md",
  "Improvements 1, 3, 4, 6 and 16. They answer the four most frequent complaints about play and the most frequent one about comfort, and none of them needs more art than one person can make.",
  "Improvements 1, 8, 16, 4 and 3. Improvements 1 and 8 answer the two most frequent complaints in `09` (every night the same, about 320; the scare wears off, about 250). Improvement 16 answers the third (no settings and no pause; about 116 together with crashes), 4 the luck that decides the late nights (about 50), and 3 the useless cameras: named only about 15 times, but lying behind the first complaint.")

e("01-gameplay.md", "While you hear them, the right door is free.", "While you hear them, Chica is not at the right door.")

e("09-what-players-disliked.md",
  "(N1 to N995, August 2014 to December 2026, from ten periods), read by hand",
  "(N1 to N995, August 2014 to December 2026; the most helpful ones of each of ten periods), read by hand")
e("08-what-players-liked.md",
  "(P1 to P986, August 2014 to November 2026, from ten periods), read by hand.",
  "(P1 to P986, August 2014 to November 2026; the most helpful ones of each of ten periods), read by hand.")
e("09-what-players-disliked.md",
  "- **How often:** about 330 of 995, the most frequent complaint in every period.",
  "- **How often:** about 320 of 995 (our hand count; a word search for boring, repetitive and the like finds only 176). The most frequent complaint in every period, level with technical trouble since 2025.")
e("09-what-players-disliked.md",
  "- **Quotes:** many positive reviews defend it: do not judge the game by its fans (about seven in one portion of 149).",
  "- **Quotes:** \"While playing the original game is scary, the fan base has ruined this franchise for me.\" (N400)\n- **Other side:** many positive reviews defend it: do not judge the game by its fans (about seven in one portion of 149).")
e("09-what-players-disliked.md",
  "- **How often:** only a handful, but among the angriest.\n",
  "- **How often:** only a handful, but among the angriest.\n- **Reason:** there is one save slot, written after each won night, so a single wrong click loses all of it.\n")
e("09-what-players-disliked.md",
  "- **How often:** about 10.\n- **Quotes:** \"Can't adjust audio",
  "- **How often:** about 10.\n- **Reason:** the PC version has no volume or brightness settings, so nobody can raise the quiet steps over the humming fan or soften the scream.\n- **Quotes:** \"Can't adjust audio")

e("10-similar-games.md",
  "were read on Steam on 2026-12-25 unless another source is named.",
  "were read on Steam on 2026-12-25 unless another source is named; prices are the full ones, though several games were on sale that day.")
e("10-similar-games.md",
  "| One Night at Flumpty's | 2015 | not looked up | - |",
  "| One Night at Flumpty's | 2015 | not found (article and Deku Deals) | - |")

e("07-controls-and-interface.md",
  "a scale \"[0-2]easy [3-6]med [7-12]hard [13-20]extreme\", Ready (`060-custom-night-menu-pc.jpg` on PC, `005-customize-night-menu.jpg` on phones)",
  "a scale \"(0-2)easy (3-6)med (7-12)hard (13-20)extreme\", Ready (`060-custom-night-menu-pc.jpg`; phones use square brackets, `005-customize-night-menu.jpg`)")

e("04-art-and-look.md",
  "but two tiny white points high in the dark are probably Freddy's eyes *(guess)*.",
  "but two tiny white points high in the dark sit where a Steam strategy guide circles Freddy's eyes in that room.")
e("04-art-and-look.md",
  "(`049-freddy-attack-red-eyes.jpg`, `071-freddy-blackout-attack-frame.jpg`; very likely the blackout attack: guess).",
  "(`071-freddy-blackout-attack-frame.jpg` is the attack after the blackout, as a Steam guide says his eyes light up only then; `049-freddy-attack-red-eyes.jpg`, with lit red eyes, is very likely the same: guess).")

e("images/index.md",
  "It looks empty, but two tiny white points high in the dark are probably Freddy's eyes (guess)",
  "It looks empty, but two tiny white points high in the dark stand where a Steam strategy guide circles Freddy's eyes in this room")
e("images/index.md",
  "Freddy rushes out of full black after the blackout: head upright, white eyes with blue rings, arms spread, mouth open, no interface",
  "Freddy rushes out of full black: head upright, white eyes with blue rings, arms spread, mouth open, no interface. It is the attack after the power fails: a Steam guide says his eyes light up only in that one")
e("images/index.md",
  "(very likely the attack after the blackout: guess)",
  "(very likely the attack after the blackout, since the eyes are lit: guess)")
e("images/index.md",
  "and the usage meter shows all four bars (green, green, yellow, red) | The whole state of the machine is readable at a glance from two button colours and four bars |",
  "and the usage meter shows all four bars (green, green, yellow, red): one more than this door and light explain, so something out of view is on too, most likely the left door (our conclusion) | Two button colours show this side and the bars warn of the rest, but they do not say what it is |")
e("images/index.md",
  "a dark bear with a top hat and a microphone, one eye catching the light | The last one left on stage is almost black; the player reads him by one highlight and the microphone",
  "a dark bear with a top hat and a microphone, a single gleam on the nose | The last one left on stage is almost black; the player reads him by the pale muzzle, one gleam and the microphone")

f = "12-sources.md"
e(f, "| Four large pictures, among them whole figures; Foxy's hook and gold teeth |", "| Three large pictures of whole figures; Foxy's hook and gold teeth |")
e(f, "| 15 screenshots: cove stages, attacks, blackout, pay check, hidden posters |", "| 15 screenshots (cove stages, attacks, blackout, pay check, hidden posters) and its text on Freddy's places, eyes and attacks |")
e(f, "| https://wiki-en.org/how-to-beat-night-5-fnaf-1/ | Night length on phones (one unverified claim) |",
  "| https://wiki-en.org/how-to-beat-night-5-fnaf-1/ | Night length on phones (one unverified claim) |\n| https://www.fnaffreddy.com/blog/fnaf-easter-eggs-secrets.html, https://www.hercampus.com/school/youngstown/five-nights-at-freddys-an-overview/, https://www.chaptercheats.com/cheats/pc/226760/five-nights-at-freddys-cheat-codes, https://www.cbr.com/five-nights-at-freddys-easter-eggs-explained/, https://fnafinfopoint.wordpress.com/2016/02/10/story-2-the-story-of-fnaf-1/ (and its tag page) | Opened as second sources on rare sights and the story |")
e(f, "overview pages of thegamer.com, screenrant.com and cbr.com.",
  "overview pages of thegamer.com, screenrant.com and cbr.com, other series articles of thegamer.com, screenrant.com, gamerant.com and pockettactics.com, and a Deku Deals search for One Night at Flumpty's (no listing).")
e(f, "The web search shared by all teammates was used up at 01:08; after that only direct addresses were opened.",
  "The web search shared by all teammates was used up at 01:08 and worked again later: a few more searches were run for missing scenes and one price. Other pages after that were opened by direct address.")

texts = {}
ok = True
for fn, old, new in E:
    t = texts.get(fn)
    if t is None:
        t = io.open(BASE + fn, encoding="utf-8", newline="").read()
    crlf = "\r\n" in t
    o, n_ = (old.replace("\n", "\r\n"), new.replace("\n", "\r\n")) if crlf else (old, new)
    k = t.count(o)
    if k != 1:
        ok = False
        print("FAIL", fn, k, old[:100])
        texts[fn] = t
        continue
    texts[fn] = t.replace(o, n_)
for fn, t in texts.items():
    io.open(BASE + fn, "w", encoding="utf-8", newline="").write(t)
print("done", len(E), "edits,", "all ok" if ok else "SOME FAILED")
