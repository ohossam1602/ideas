# -*- coding: utf-8 -*-
"""Move dislike point 12 (others do it better) to place 6 after recounting it, renumber all references,
and put name-search counts into the table of similar games."""
import json, re, sys, pathlib

sys.stdout.reconfigure(encoding="utf-8")
ROOT = pathlib.Path(r"D:\Omar Games\games\035-outlast")

def read(n):
    return (ROOT / n).read_text("utf-8").replace("\r\n", "\n")

def write(n, t):
    (ROOT / n).write_text(t, "utf-8", newline="")

def once(t, old, new, where):
    n = t.count(old)
    if n != 1:
        sys.exit(f"{where}: found {n}x: {old[:90]!r}")
    return t.replace(old, new)

rows = [json.loads(l) for l in open(ROOT / "_work" / "reviews" / "raw.jsonl", encoding="utf-8")]
def names(pattern):
    r = re.compile(pattern, re.I)
    neg = sum(1 for x in rows if x.get("n", "").startswith("N") and r.search(x.get("text", "")))
    pos = sum(1 for x in rows if x.get("n", "").startswith("P") and r.search(x.get("text", "")))
    return neg, pos

five = names(r"amnesia|амнези|失忆症|失憶症|암네시아|アムネシア|penumbra|пенумбра|alien\s*[:\-–]?\s*isolation|чужой\s*[:\-]?\s*изоляц|异形[：:\s]*隔离|\bsoma\b|сома\b|layers of fear|层层恐惧")
print("negative/positive naming one of the five:", five)

# ---- 09 ----
NEW = {1: 1, 2: 2, 3: 3, 4: 4, 5: 5, 12: 6, 6: 7, 7: 8, 8: 9, 9: 10, 10: 11, 11: 12}
for k in range(13, 20):
    NEW[k] = k

t = read("09-what-players-disliked.md")
t = once(t, "- **How often:** about 42 reviews, 4 %.\n",
         f"- **How often:** about 90 reviews, 9 %. {five[0]} of the 1,000 negative reviews name Amnesia, Penumbra, Alien: Isolation, SOMA or Layers of Fear (name search); in about 90 of them that game is held up as the better one (judged by hand from the lines around each name).\n", "09 point 12")
head_end = t.index("### 1. ")
tail_start = t.index("\n## Bugs that players name")
head, body, tail = t[:head_end], t[head_end:tail_start], t[tail_start:]
blocks = {}
for b in re.split(r"(?m)^(?=### \d+\. )", body):
    if not b.strip():
        continue
    num = int(re.match(r"### (\d+)\.", b).group(1))
    blocks[num] = b.rstrip("\n") + "\n\n"
assert sorted(blocks) == list(range(1, 20)), sorted(blocks)
out = {}
for old, b in blocks.items():
    out[NEW[old]] = re.sub(r"^### \d+\.", f"### {NEW[old]}.", b)
body = "".join(out[i] for i in range(1, 20))
write("09-what-players-disliked.md", head + body.rstrip("\n") + "\n" + tail)

# ---- 08 ----
t = read("08-what-players-liked.md")
t = once(t, "dislike number 8", "dislike number 9", "08")
write("08-what-players-liked.md", t)

# ---- 11 ----
t = read("11-how-ours-could-be-better.md")
def sub(m):
    return f"09-{NEW[int(m.group(1))]}"
t, n = re.subn(r"09-(\d+)", sub, t)
print("11: references renumbered:", n)
write("11-how-ours-could-be-better.md", t)

# ---- 10 ----
t = read("10-similar-games.md")
t = once(t, "| 8 no answer to attacks |", "| 9 no answer to attacks |", "10 summary")
t = once(t, "| 11 lost in the dark |", "| 12 lost in the dark |", "10 summary")

COUNTS = {
    "Amnesia: The Dark Descent": r"amnesia|амнези|失忆症|失憶症|암네시아|アムネシア",
    "Alien: Isolation": r"alien\s*[:\-–]?\s*isolation|alien\s+izolyat|чужой\s*[:\-]?\s*изоляц|异形[：:\s]*隔离|異形[：:\s]*孤立|에이리언\s*아이솔레이션|エイリアン\s*アイソレーション|(?<!the )(?<!of )\bisolation\b(?=[^.]{0,40}(amnesia|outlast|soma))|\balien\b(?=[^.]{0,30}(amnesia|isolation|soma))",
    "SOMA": r"\bsoma\b|сома\b",
    "Outlast 2": r"outlast\s*(2|ii)\b|аутласт\s*2|逃生\s*2|아웃라스트\s*2|アウトラスト\s*2",
    "The Outlast Trials": r"outlast\s*(:\s*)?trials|the trials\b|\btrials\b(?=[^.]{0,30}(outlast|multiplayer|coop|co-op))|outlast[^.]{0,30}\btrials\b|试炼|試煉",
    "Amnesia: The Bunker": r"bunker|бункер|地堡",
    "Penumbra: Overture": r"penumbra|пенумбра|半影",
    "Darkwood": r"darkwood",
    "Visage": r"\bvisage\b",
    "Layers of Fear": r"layers of fear|层层恐惧|層層恐懼",
    "P.T.": r"\bP\.T\.|\bPT\b|silent hills",
    "Slender: The Arrival": r"slender|слендер",
    "Resident Evil 7": r"resident evil|\bre\s?7\b|biohazard|резидент|生化危机|惡靈古堡|惡靈",
}
t = once(t, "| Game | Year | Studio | Score | Hero can fight? | Named by Outlast players |",
         "| Game | Year | Studio | Score | Hero can fight? | Reviews that name it (of 1,993) |", "10 head")
for game, pat in COUNTS.items():
    neg, pos = names(pat)
    note = ""
    if game == "Amnesia: The Dark Descent":
        note = ", any Amnesia game"
    if game == "Resident Evil 7":
        note = ", any Resident Evil"
    cell = f"{neg + pos} ({neg} bad, {pos} good{note})"
    m = re.search(r"(?m)^\| " + re.escape(game) + r" \|[^\n]*\|\s*$", t)
    if not m:
        sys.exit(f"10: row not found for {game}")
    parts = m.group(0).rstrip().split("|")
    parts[-2] = f" {cell} "
    t = t[:m.start()] + "|".join(parts) + t[m.end():]
    print(game, cell)
t = once(t, "What players compare comes from the 1,993 read Steam reviews of Outlast.",
         "What players compare comes from the 1,993 read Steam reviews of Outlast; the last column of the table is a search for the name in those reviews (a name, not always a comparison).", "10 intro")
t = once(t, "one of the chasers can only be stopped by holding the torch on her face.",
         "one of the chasers can only be stopped by holding the torch on its face.", "10 slender")
write("10-similar-games.md", t)
print("done")
