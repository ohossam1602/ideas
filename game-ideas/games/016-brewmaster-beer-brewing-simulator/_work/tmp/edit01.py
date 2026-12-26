import io
root = r"D:\Omar Games\games\016-brewmaster-beer-brewing-simulator"

def edit(fn, pairs):
    p = root + "\\" + fn
    t = io.open(p, encoding="utf-8").read()
    for old, new in pairs:
        n = t.count(old)
        assert n == 1, (fn, n, old[:80])
        t = t.replace(old, new)
    io.open(p, "w", encoding="utf-8", newline="\n").write(t)
    print(fn, "ok", len(t.split()))

edit("01-gameplay.md", [
 ("**What was simplified on purpose:** no cleaning, no bottle filling, no shopping trips, no running costs, no spoiled stock. **What experts miss:** cold storage, adding hops after the boil, one kettle for everything, measuring tools (09, points 4 and 11).",
  """**What was simplified on purpose:** no cleaning, no bottle filling, no shopping trips, no running costs, no spoiled stock. **What experts miss:** cold storage, adding hops after the boil, one kettle for everything, measuring tools (09, points 4 and 11).

**Finer rules, from a player's achievement guide (Steam, October 2022) and its comments:**

- Hops boiled too long lose their taste. The X-ray view shows it while it happens.
- A product can be tasted a few days after fermentation; full maturing is not required.
- Sugar added before maturing raises strength and bubbles a little. Corn sugar only sweetens; burnt sugar, molasses and honey add tastes of their own.
- A batch cannot be destroyed. Only a wrong yeast temperature leaves it without alcohol, and then it is not accepted.
- If a job asks for no special style, the player may enter the product under any style it matches.
- A closed pot left standing as fermenter gives very strong bubbles.
- For little spoilage: move by tube, cool with the coil, use good vessels. To get 20 % on purpose (there is an achievement): ferment without a lid, pour half away, top up with water, pour back and forth.
- The counterflow cooler needs four tubes: tap to water in, water out to the sink, and the liquid from the pot through the cooler back into the same pot. No pump (comment of 2025).
- The levers for matching a style: strength by the amount of corn sugar; bitterness by a stronger hop or a shorter boil; colour by darker malt; bubbles by using a keg; flavour notes by boiling hops a little under 10 minutes and cooling fast."""),
 ("Five friends write letters with one or two goals each. Confirmed goals: make the first batch with extract;",
  "Five friends write 26 letter tasks (Jeff 6, Rosa 5, Pat 5, Mei 5, Kristoff 5; player guide on Steam, October 2022). When all are done, Jeff offers one last job. Confirmed goals: make the first batch with extract;"),
 ("| Number range | \"ABV is between 1.0 % and 3.0 %\" |",
  "| Number range | \"ABV is between 1.0% and 3.0%\" |"),
 ("| Pattern of flavours | \"At least 5 flavors of strength 5.0 or above\"; \"all flavours between 3 and 7\"; \"two notes differ by 1 at most and one of them is the strongest\" |",
  "| Pattern of flavours | \"Contains at least 5.0 Flavors of strength 5.0 or above\"; all flavours between 3 and 7, and at least five of them; one named flavour strongest and another weakest, at most 1 point apart (the last two from Chinese reviews, translated) |"),
 ("One contest per year. It is announced in the magazine and decided at the end of winter. The jury looks at style match, contamination and its own wishes, for example a weakness for caramel (043). Second place exists. First place is possible without meeting every wish, because the style match counts most (Steam review, 2026-05-13).",
  "One contest per year. It is announced in the magazine and decided at the end of winter. The jury looks at style match, contamination and its own wishes, for example a weakness for caramel (043) or a dislike of biscuit taste (072). There are prizes for three places (072). Who comes second meets the same contest again later until it is won; there are seven contests, and very hard ones appear after about 35 finished barrels (player guide). First place is possible without meeting every wish, because the style match counts most (Steam review, 2026-05-13)."),
 ("Four local companies place adverts and orders. Reputation with each of them grows through levels up to \"Partner\" and unlocks gifts and one \"commercial slot\": one of the player's products is then sold by that company, earns tokens again and again, and gets a public rating (the rating app Untappd is named as partner for this).",
  "Four local companies place adverts and orders. Reputation with each of them grows through the levels Unknown, Friend, Colleague and Partner and brings gifts (073). From Colleague on there is one \"commercial slot\": one of the player's products is then sold by that company, earns tokens again and again, and gets a public rating (the rating app Untappd is named as partner for this). The rating arrives in the next season; what it depends on is never explained (player guide)."),
 ("- **Winning:** there is no end credit in the usual sense. The story ends when all five letter chains are finished (achievement \"Brewer's Journey\"). After that the seasons go on.",
  "- **Winning:** the story has an end but no final scene that any source shows. When all five letter chains are finished, Jeff offers one last job, to brew anything one likes (\"The Joy of Brewing\", achievement \"Brewer's Journey\"). After that the seasons go on."),
])
