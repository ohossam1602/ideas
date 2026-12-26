import sys
from pathlib import Path
FD = Path(r"D:\Omar Games\games\042-limbo")
E = {
"00-overview.md": [
 ("| 10 USD (search result only); list price today 12.49 USD (Deku Deals, 2026-12-25) | 221 MB, runs on Switch 2 as well |",
  "| 10 USD (search result only) | 221 MB, runs on Switch 2 as well; list price today 12.49 USD (Deku Deals) |"),
 ("App Store 3.99 USD; PS4 9.29 GBP |", "App Store 3.99 USD; PS4 9.29 GBP; Switch 12.49 USD, 1.99 USD in a sale (Deku Deals) |"),
],
"07-controls-and-interface.md": [
 ("- Walking slowly (needed at the mosquito, chapter 26) is easy with a stick; how it is done with keys",
  "- Walking slowly (needed at the mosquito, chapter 26): with a stick one holds it back a little (Gamer Guides, chapter 23); how it is done with keys"),
 ("60 by default, vertical sync always on; an extra program lifts the cap (PCGamingWiki). Players report higher rates without one:",
  "60 by default, vertical sync always on, and an extra program can lift the cap (PCGamingWiki). Players report more:"),
],
"09-what-players-disliked.md": [
 ("**Why:** the victim is a child, and the pictures of it are felt in the body; N546 writes of feeling ill in body and mind (translated).",
  "**Why:** it is the whole picture, not one scene: N357 names the cruel traps on the boy, the children's bodies and the flies on them (translated)."),
],
"images/index.md": [
 ("Hands and body close on the handle: the pose alone says \"you can grab this\".",
  "Hands stretch to the object: the body itself is the prompt for \"you can grab this\" (the makers put his arms out near things to pull)."),
],
"_work/keep.txt": [
 ("Hands and body close on the handle: the pose alone says \"you can grab this\".",
  "Hands stretch to the object: the body itself is the prompt for \"you can grab this\" (the makers put his arms out near things to pull)."),
],
}
bad, out = [], {}
for n, pairs in E.items():
    p = FD / n
    t = p.read_text("utf-8")
    for old, new in pairs:
        if t.count(old) != 1:
            bad.append(f"{n}: {t.count(old)}x {old[:70]}")
        else:
            t = t.replace(old, new)
    out[p] = t
if bad:
    print("NOTHING WRITTEN", *bad, sep="\n"); sys.exit(1)
for p, t in out.items():
    p.write_text(t, "utf-8", newline="\n")
print("written", len(out))
