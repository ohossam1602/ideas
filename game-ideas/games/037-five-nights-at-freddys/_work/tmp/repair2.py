import io, os, sys

G = r"D:\Omar Games\games\037-five-nights-at-freddys"
R = r"D:\Omar Games\checks\037-1.md"
E = {}


def rep(f, old, new):
    E.setdefault(f, []).append((old, new))


# 1 Foxy row
rep("04-art-and-look.md", "bare metal left hand, bare upper thighs, hook for a right hand",
    "bare metal left hand, bare metal shins (only in a magazine's whole figure, likely a later render: guess), hook for a right hand")
rep("04-art-and-look.md", "eye patch above or over the left eye (torn places, thighs and patch as Pocket Tactics describes them; the patch is flipped up in `017-foxy-attack-clean-picture.jpg`) |",
    "eye patch on the side of the hook, worn over the eye (Pocket Tactics) or flipped up (`017-foxy-attack-clean-picture.jpg`) |")
# 2 attack out of black
rep("04-art-and-look.md", "- **Attack out of black.** No room at all, only the lit figure, eyes as points, strong blur (",
    "- **Attack out of black.** No room at all, only the lit figure: head upright, big white eyes with blue rings, mouth open, arms spread, a soft blur on the arms (")
# 3 warning screen
rep("02-content.md", "(review P78). The screen's own words: not found (saved wiki and press pages, Wikiquote, three web searches) |",
    "(review P78). A Pocket Gamer review of the phone version speaks of a \"not for the faint hearted\" warning \"stamped firmly across the screen\"; whether these are the screen's own words is not clear. Its full wording: not found (saved wiki and press pages, Wikiquote, three web searches) |")
rep("01-gameplay.md", "(review P78: \"There's a warning at the start of this game.\"; its exact words: not found).",
    "(review P78: \"There's a warning at the start of this game.\"; Pocket Gamer mentions a \"not for the faint hearted\" warning on phones; its exact words: not found).")
rep("07-controls-and-interface.md", "the game itself shows a warning as it starts (P78; wording not found);",
    "the game itself shows a warning as it starts (P78; Pocket Gamer on phones; its wording, and whether it names flashes, is not known);")
rep("12-sources.md", "- The exact words of the warning screen at the start of the game (not in any saved wiki or press page, not on Wikiquote, not found by three web searches).",
    "- The exact words of the warning screen at the start of the game (Pocket Gamer's phone review mentions a \"not for the faint hearted\" warning, which may or may not be its text; nothing in the other saved wiki and press pages or on Wikiquote; three web searches gave none).")
rep("12-sources.md", "| https://www.pocketgamer.com/five-nights-at-freddys/review/ | Phone review |",
    "| https://www.pocketgamer.com/five-nights-at-freddys/review/ | Phone review; its mention of a start warning |")
# 4 resolution claims
rep("07-controls-and-interface.md", "The picture is cut off or stretched on some machines (N916, P221, P243).",
    "On some screens the picture does not fit: it is cut off (N471), sits in a black box (N479), is \"WAY too big\" (P221) or is stretched on ultra-wide screens (PCGamingWiki). One player asks for borderless mode and adjustable resolution (N916).")
rep("04-art-and-look.md", "| Resolution | Fixed 1280x720; on large screens soft or with a border (PCGamingWiki, P221, P243) |",
    "| Resolution | Fixed 1280x720 (PCGamingWiki); on some screens it does not fit: too big (P221, P243), in a black box (N479), stretched on ultra-wide screens (PCGamingWiki) |")
# 5 wording
rep("01-gameplay.md", "\"To just seeing that 6am\" is what players remember (P476)",
    "One player names \"to just seeing that 6am\" among what stays with them (P476)")
rep("03-progression-and-economy.md", "Nothing marks a good night: saved power or an unused door brings no reward, and players noticed (N137).",
    "Nothing marks a good night: saved power or an unused door brings no reward. One player writes that winning a level \"doesn't feel rewarding at all\" (N137).")
rep("07-controls-and-interface.md", "because he understood nothing and had to look up how to play (P186)",
    "because he does not understand English well and had to look up how to play (P186)")

# the report
rep(R, "Its own wording: not found (saved wiki and press pages, Wikiquote, three web searches); said there and in `12`.",
    "A second mention: Pocket Gamer's phone review (\"not for the faint hearted\"). Its full wording: not found (saved wiki and press pages, Wikiquote, three web searches); said there and in `12`.")
rep(R, "Foxy's torn places, thighs and patch now follow the Pocket Tactics text.",
    "Foxy's row follows what the pictures show (017, 063); his shins are marked as a guess from a magazine figure.")
rep(R, "`05` N602 is one player.",
    "`05` N602 is one player. After the advisor: `04` \"Attack out of black\" now describes picture 071 itself; `04` and `07` resolution lines cite reviews that say what is claimed (N471, N479); `01` P476, `03` N137 and `07` P186 reworded to what the one player says.")

bad = 0
new_texts = {}
for f, pairs in E.items():
    p = f if f == R else os.path.join(G, *f.split("/"))
    t = io.open(p, encoding="utf-8", newline="").read()
    for old, new in pairs:
        n = t.count(old)
        if n != 1:
            print("PROBLEM", f, n, old[:90])
            bad += 1
            continue
        t = t.replace(old, new)
    new_texts[p] = t
if bad:
    print(bad, "problems, nothing written")
    sys.exit(1)
for p, t in new_texts.items():
    io.open(p, "w", encoding="utf-8", newline="").write(t)
print("written", len(new_texts), "files,", sum(len(v) for v in E.values()), "changes")
