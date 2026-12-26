import sys
from pathlib import Path
FD = Path(r"D:\Omar Games\games\042-limbo")
E = {
"00-overview.md": [("apart from a HOTEL sign on a roof.", "apart from a HOTEL sign.")],
"07-controls-and-interface.md": [("with a stick one holds it back a little (Gamer Guides, chapter 23); how it is done with keys", "with a stick it can be done; how it is done with keys")],
"09-what-players-disliked.md": [
 ("**Why:** the extras ask for more exactness than the game and give little back: no hidden scene after the secret level (N526, translated), and the five-deaths achievement",
  "**Why:** the extras ask for more exactness than the game and give little back: the secret level ends without a hidden scene, and the five-deaths achievement"),
 ("**Why:** it is the whole picture, not one scene: N357 names the cruel traps on the boy, the children's bodies and the flies on them (translated).\n**Players:** the children's deaths have no reason in the story (N360, translated); one felt sick and quit (N357, translated).",
  "**Why:** the harm is done to a child, and the story gives no reason for it (N360, translated); it is not one scene but the whole picture: the traps on the boy, the children's bodies, the flies on them (N357, translated).\n**Players:** one felt sick and quit (N357, translated)."),
 ("another sees only a way to make the game longer (N405).", "to another the slugs seemed like artificial difficulty, put in to make the game longer (N405)."),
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
