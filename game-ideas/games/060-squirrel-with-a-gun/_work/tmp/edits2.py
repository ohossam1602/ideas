import pathlib

BASE = pathlib.Path(r"D:/Omar Games/games/060-squirrel-with-a-gun")
E = []


def e(f, old, new):
    E.append((f, old, new))



e("00-overview.md", "drunk), and rune magic of the squirrel god Ratatoskr.", "drunk), bottles on the saloon tables (labels unreadable), and rune magic of the squirrel god Ratatoskr.")

f = "01-gameplay.md"
e(f, "One exception: a woman agent in the same black suit appears by the pool (`102-woman-in-black-suit-at-the-pool.jpg`).",
  "One picture shows a woman in a black suit and sunglasses by the pool, perhaps an agent, perhaps a citizen with the Sunglasses photo filter (guess, `102-woman-in-black-suit-at-the-pool.jpg`).")
e(f, "| Rocket launcher | The tube is stuck over his head (`033`) |", "| Rocket launcher | The tube is stuck over his head (`101`) |")
e(f, "The first wedge explains itself on screen (`095-reload-wedge-tip.jpg`).", "The first wedge explains itself on screen (`095-reload-wedge-tip.jpg`). Picture `105` shows two full wheels and part of a third.")

f = "02-content.md"
e(f, "Pictures `005` to `015`, `093` to `095`.", "Pictures `005` to `009`, `011` to `015`, `093` to `095`.")
e(f, "Pictures `023` to `029`.", "Pictures `023`, `024`, `026`, `027`, `029`.")
e(f, " The bottles on the saloon tables carry the same labels as the root beer bottles of the party house (`068`, `074`): a soft drink (our reading).",
  " The bottles on the saloon tables have the same shape as the root beer bottles of the party house, but their labels cannot be read (`068`), so treat them as **not for ours**: a lemonade bar with sliding glasses works the same.")
e(f, "egg hunt through the town for one more fur; New Game Plus |", "egg hunt through the town for one more fur; New Game Plus. A corridor with a toothed toy monster (`108`) may belong to one of the bunkers (guess) |")

f = "04-art-and-look.md"
e(f, "always seen from below, so legs and shoes dominate", "mostly seen from below, so they tower over the camera")
e(f, "- Agents: one male model (a woman agent appears too, `102-woman-in-black-suit-at-the-pool.jpg`), black suit, white shirt, tie, pilot sunglasses, brown shoes.",
  "- Agents: one male model, black suit, white shirt, tie, pilot sunglasses, brown shoes (a woman in a black suit at the pool, `102-woman-in-black-suit-at-the-pool.jpg`, may be a female agent or a citizen under the Sunglasses filter, guess).")

f = "05-story-and-characters.md"
e(f, "| **Agents** | Nearly always one and the same man (a woman agent stands at the pool, `102`), black suit, sunglasses;",
  "| **Agents** | One and the same man (one picture shows a woman in a black suit at the pool; agent or filtered citizen, not known, `102`), black suit, sunglasses;")
e(f, "a dance mat with copied steps |", "a dance mat with copied steps |\n| Bottles on the saloon tables (labels unreadable) | Lemonade bar, sliding glasses to catch |")

e("11-how-ours-could-be-better.md", "- Party with dance pole and a passed-out groom, runes and gods:", "- Party with dance pole and a passed-out groom, saloon bottles, runes and gods:")

e("08-what-players-liked.md", "- **Voices:** the animal furs of the last update are praised by P767 and P769. P622 warns: new clothes go on by themselves and take off the useful piece.",
  "- **Voices:** \"being a fox, a racoon, a cat And more is crazy\" (P767). \"where alse can you execute a secret agent with a rocket launcher while dressed as a possum in ballerina dress and ninja mask?\" (P769, spelling as written). P622 warns that new clothes go on by themselves: \"every few minutes when picking up a new clothing piece it automatically equips\".")

f = "09-what-players-disliked.md"
e(f, "- **Voices:** a player with an RTX 5090 still sees drops (P644).", "- **Voices:** \"there is basically no optimisation, even a 5090 still drops frames\" (P644, Chinese, translated).")
e(f, "- **Voices:** a Japanese player wants to skip or play them faster after the fifth or sixth time (N301).", "- **Voices:** \"after five or six times you want to skip even the surreal finishing scenes\" (N301, Japanese, translated).")
e(f, "and the makers liked a film look (guess).\n", "and the makers liked a film look (guess).\n- **Voices:** \"Both DOF and motion blur make me super nauseous.\" (N110) \"It also gave me horrible motion sickness.\" (N235)\n")

e("07-controls-and-interface.md", "This is the best piece of interface in the game: it helps the lost and spoils nothing.",
  "This is the best piece of interface in the game: it helps the lost and spoils nothing. After the climb the flag shows a squirrel with an eye patch (`038`); before it, seen from afar, it looks like the agents' pair of sunglasses (guess).")

e("12-sources.md", "| https://digitalchumps.com/squirrel-with-a-gun-ps5-review | site asked for a pause | PS5 test |",
  "| https://digitalchumps.com/squirrel-with-a-gun-ps5-review | site asked for a pause | PS5 test |\n| https://steamcommunity.com/app/2067050/discussions/0/568176624311271723/ | site asked for a pause | A thread on ammunition, never read; it may hold the magazine sizes |")

f = "images/index.md"
e(f, "A woman agent with brown hair, sunglasses, black trouser suit and heels in a wide crouching lunge at the pool,",
  "A woman with brown hair, sunglasses, black trouser suit and heels in a wide crouching lunge at the pool (perhaps a female agent, perhaps a citizen with the Sunglasses photo filter, guess),")
e(f, "three yellow Reload Wheels and two bullets beside it", "two full yellow Reload Wheels, part of a third and two bullets beside it")

texts, bad = {}, 0
for f, old, new in E:
    p = BASE / f
    if f not in texts:
        texts[f] = p.read_bytes().decode("utf-8")
    t = texts[f]
    nl = "\r\n" if "\r\n" in t else "\n"
    old, new = old.replace("\n", nl), new.replace("\n", nl)
    n = t.count(old)
    if n != 1:
        bad += 1
        print("NOT DONE", f, "count", n, "|", old[:90])
        continue
    texts[f] = t.replace(old, new)
for f, t in texts.items():
    (BASE / f).write_bytes(t.encode("utf-8"))
print(len(E) - bad, "edits done,", bad, "not done")
