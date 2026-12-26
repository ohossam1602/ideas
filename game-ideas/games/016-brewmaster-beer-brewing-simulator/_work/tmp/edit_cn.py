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
 ("- **Nothing is ever dirty.** Vessels clean themselves in the cupboard.",
  "- **Cleaning is almost nothing.** The larger vessels have a \"clean\" action at the sink (Steam review, 2025-01-05), and a dirty tub put into the cupboard comes out clean (Steam review, 2023-07-29). A player's guide warns that residue left in a pot raises spoilage in the next batch (Steam, 2023)."),
 ("**What was simplified on purpose:** no cleaning,",
  "**What was simplified on purpose:** hardly any cleaning,"),
 ("- The levers for matching a style: strength by the amount of corn sugar; bitterness by a stronger hop or a shorter boil; colour by darker malt; bubbles by using a keg; flavour notes by boiling hops a little under 10 minutes and cooling fast.",
  """- The levers for matching a style: strength by the amount of corn sugar; bitterness by a stronger hop or a shorter boil; colour by darker malt; bubbles by using a keg; flavour notes by boiling hops a little under 10 minutes and cooling fast.

**What a second guide adds (Traditional Chinese, 2023; translated):**

- Grain gives up sugar only between 61 and 69 °C, so 62 to 68 °C is good enough. Grain heated to 80 °C or more is lost: the batch is porridge. The soak is finished when the "undissolved" value stops falling.
- Boil with the lid off: spoilage then falls, but only down to a floor, and after that an open pot picks it up again. Batches from grain keep a small rest; batches from extract can reach 0.
- Spoilage grows at 30 to 50 °C, so fast cooling matters. Tubes and pumps spoil less than tipping a pot, which lets air in.
- In the fermenter spoilage rises while there is sugar, rests, then rises again when the sugar is gone. In the maturing barrel it rests, falls (often below 1 %), rests and rises. Experts skip day by day and stop at the right moment.
- Hop taste fades after 10 to 18 minutes of boiling. Between 83 and 93 °C it stays while bitterness still comes out. Hops added cold give taste and no bitterness.
- Several yeasts may go into one batch, and a heat mat can switch which of them works."""),
 ("- **Losing:** impossible. A bad batch costs only time, because ingredients never run out. One player left every lid off for weeks and still got a passable result (Steam review, 2022).",
  "- **Losing:** impossible. A bad batch costs only time, because ingredients never run out. One player left every lid off for weeks and still got a passable result (Steam review, 2022). The worst failure named is grain soaked too hot (above)."),
])

edit("02-content.md", [
 ("| | Brew kettle (small, medium) with copper rim, dial and sight glass; an antique copper kettle | Hold heat better |",
  "| | Brew kettle and premium brew kettle with copper rim, dial and sight glass; an antique copper kettle | Have a tap, so that a tube can be joined without lifting the lid (player guide, 2023) |"),
 ("| | Single gas ring; floor burners for large pots (055) | Heat |",
  "| | Single gas ring; portable burners of 5, 10 and 20 kW, floor burners for large pots (055) | Heat. Only the large burner takes a large pot (player guide, 2023) |"),
 ("| Soaking | Basic mash tun (orange picnic tub), premium mash tun with digital display (004) | Hold grain in warm water; the better one loses less heat |",
  "| Soaking | Picnic cooler (the first tun), basic mash tun (the orange tub in 017), premium mash tun with digital display (004) | Hold grain in warm water; each better one loses much less heat |"),
 ("| Fermenting | White plastic container with orange tap (012), glass carboy with airlock (018) | Yeast works here. Glass is prettier because one can see inside |",
  "| Fermenting | White plastic container with orange tap (012), glass carboy with airlock (018), steel fermenter, large conical fermenter | Yeast works here. Only the glass shows what happens inside; the conical one holds heat best |"),
 ("| Maturing | Plastic barrel (21 L small, 42 L medium), oak barrel, steel Cornelius keg |",
  "| Maturing | Plastic barrel (21 L small, 42 L medium, 80 L large), oak barrel, steel Cornelius keg |"),
 ("| Cooling | Immersion coil, counterflow chiller, wort plate chiller (basic and at least one better version) | Cool the liquid in minutes instead of hours |",
  "| Cooling | Immersion coil, counterflow chiller (basic, advanced), wort plate chiller (basic, advanced). The last is a story reward and is not sold | Cool the liquid in minutes instead of hours; each is faster than the one before |"),
 ("| Moving | Tubes, pumps | Move liquid without carrying |",
  "| Moving | Tubes; mini pump (8 gallons a minute), medium pump (18), large pump (50, can run backwards) | Move liquid without carrying and with less spoilage |"),
 ("| Warming | Heat mat in three sizes | Keeps a vessel warm |",
  "| Warming | Heat mat in three sizes (500, 750, 1000 W) | Keeps a vessel warm for yeasts that need more than room temperature |"),
 ("| Sugars and syrups | Corn sugar, honey, molasses, burnt sugar, brewer's caramel, several fruit syrups in glass bottles |",
  "| Sugars and syrups | Corn sugar, honey, molasses, burnt sugar, brown sugar, lactose (sweetens without feeding the yeast), sorghum syrup, brewer's caramel (colour only), several fruit syrups in glass bottles |"),
 ("black peppercorns, coffee powder,",
  "black peppercorns, hazelnut extract, coffee powder,"),
 ("and one job whose Russian title means \"Song of foam and malt\" (translated) |",
  "one job whose Russian title means \"Song of foam and malt\" (translated), and one a player calls Bold Decision (all tastes between 1 and 4) |"),
])

edit("03-progression-and-economy.md", [
 ("A product handed into a slot gets a public rating and \"royalties\" in the next season. What the rating depends on is never said; the guide's author got 4.57 at the first try.",
  "A product handed into a slot gets a public rating and \"royalties\" in the next season. What the rating depends on is never said; the guide's author got 4.57 at the first try. Another guide says it is no single sale: the company pays every season, more for a clean product in the style it likes (the Breweries page of the journal names each company's taste)."),
])

edit("09-what-players-disliked.md", [
 ("own recipes that can no longer be changed, chillers that behave differently, and pumps that no longer carry solids.",
  "own recipes that can no longer be changed, chillers that behave differently, and pumps that no longer carry solids (the last one the studio listed as a repair, 2022-10-27)."),
 ("- **What exactly:** Some printed recipes, followed exactly, give a drink of another style or a poor match. The haze or the strength is often a little wrong. The reference book shows ranges, the recipe only one value.",
  "- **What exactly:** Some printed recipes, followed exactly, give a drink of another style or a poor match. The haze or the strength is often a little wrong. The reference book shows ranges, the recipe only one value. A player's guide says the same: following a recipe goes well but rarely scores high."),
])
