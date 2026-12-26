"""wrap.py: builds games/INDEX.md, games/GAPS.md and progress-report.md from the manuals and the check reports. For the lead only."""
import collections, glob, json, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from start import jobs, G
sys.stdout.reconfigure(encoding="utf-8")
R = r"D:\Omar Games"
BACK = json.load(open(sys.argv[1], encoding="utf-8")) if len(sys.argv) > 1 else {}
rd = lambda p: open(p, encoding="utf-8", errors="replace").read() if os.path.exists(p) else ""
one = lambda s: re.sub(r"\s+", " ", re.sub(r"\[([^\]]+)\]\([^)]+\)", r"\1", s.replace("**", "").replace("`", ""))).replace("|", "/").strip()


def cut(s, n):
    s = one(s)
    return s if len(s) <= n else s[:n].rsplit(" ", 1)[0].rstrip(",;:.") + " ..."


def sentence(s, n=260):
    s = one(s)
    m = re.match(r"(.{40,}?[.!?])(?= [A-Z\"(]|$)", s)
    return cut(m[1] if m else s, n)


def section(t, rx):
    m = re.search(rf"^##+ [^\n]*(?:{rx})[^\n]*\n(.*?)(?=^## |\Z)", t, re.M | re.S | re.I)
    return m[1].strip() if m else ""


def fact(t, *names):
    for n in names:
        m = re.search(rf"^\|\s*\**\s*{n}[^|]*\|\s*(.+?)\s*\|", t, re.M | re.I)
        if m:
            return m[1]
    return ""


def para(t):
    for l in t.splitlines():
        l = l.strip()
        if len(l) > 50 and not re.match(r"[#|>!]|Research|Short |All |Picture|Read|Codes|Source|Numbers|Full", l):
            return re.sub(r"^([-*]|\d+\.)\s+", "", l)
    return ""


heads = lambda t: [cut(re.sub(r"\s*\(.*?\)\s*$", "", h), 110) for h in re.findall(r"^### \**(?:\d+[.:)]|\d+ )\s*(.+?)\**$", t, re.M)]
J = {j["no"]: j for j in jobs()}
STATE = {"first repair": "checked once, repair open", "check 2": "repaired, second check open", "second repair": "checked twice, last small repair open", "check 3": "repaired twice, last look open"}
idx, gaps, rows, W, P, L, D = [], [], collections.defaultdict(list), 0, 0, {}, {}
for no in sorted(G):
    d, name, j = rf"{R}\games\{G[no]['folder']}", G[no]["name"], J.get(no)
    files = glob.glob(d + r"\[01][0-9]-*.md")
    if len(files) < 13:
        rows["new"].append((no, name, j, G[no]))
        continue
    t0, t4, t8, t9, t12 = (rd(glob.glob(d + rf"\{k}-*.md")[0]) for k in ("00", "04", "08", "09", "12"))
    L[no], D[no] = heads(t8), heads(t9)
    five = section(t0, "five sentences")
    special = section(t0, "makes it special")
    special = special or section(t0, "is special")
    b = re.search(r"\*\*(.+?)\*\*", special)
    best = b[1] if b and len(b[1]) > 12 else sentence(para(special), 170)
    best = best.rstrip(":")
    look = sentence(para(t4[t4.find("\n## ") + 4:]) or para(t4), 200)
    idx.append(f"| {no} | [{name}]({G[no]['folder']}/00-overview.md) | {sentence(para(five))} | {cut(fact(t0, 'Genre', 'Type', 'Kind', 'What it is', 'Sort'), 110)} | {cut(fact(t0, 'Camera', 'View'), 90)} | {look} | {cut(best, 170)} | {(D[no] or [''])[0]} | {STATE.get(j['kind'], j['kind']) if j else 'finished'} |")
    miss = []
    for m in re.finditer(r"^##+ ([^\n]*(?:not found|not be found|refus|missing|still open|paused|were gone|not there)[^\n]*)\n(.*?)(?=^##+ |\Z)", t12, re.M | re.S | re.I):
        for l in m[2].splitlines():
            l = l.strip()
            if re.match(r"[-*] |\d+\. ", l) or (l.startswith("|") and not re.match(r"\|[\s:|-]+$", l)):
                miss.append("- " + cut(re.sub(r"^([-*]|\d+\.)\s+", "", l.strip("| ")), 260))
    gaps.append(f"## {no} {name}\n" + ("\n".join(dict.fromkeys(miss[:16])) if miss else "- See `12-sources.md` in the game's folder; the manual marks single facts as \"not found\" where they come up.") + "\n")
    w = sum(len(rd(f).split()) for f in files)
    p = len([x for x in glob.glob(d + r"\images\*") if x.lower().endswith((".jpg", ".png"))])
    W, P = W + w, P + p
    revs = rd(d + r"\_work\reviews\raw.jsonl").count("\n")
    m = re.search(r"most important[^:]*:\s*(.+?)(?:\\n|\n|$)", BACK.get(no, ""), re.I)
    main = re.sub(r"[;,.]?\s*(report|Report)( complete)?( at)?:? D:.*$|\s*\(finished at the owner's pause\).*$", "", m[1].replace("\\\\", "\\").replace('\\"', '"').rstrip('"}')) if m else ""
    rows[j["kind"] if j else "done"].append((no, name, j, w, p, cut(main, 330)))
open(R + r"\games\INDEX.md", "w", encoding="utf-8", newline="\n").write(
    f"# Index of the finished manuals\n\n{len(idx)} games, 25 December 2026. Each line is taken from the game's own manual. The full picture is in each game's folder; `LESSONS.md` puts all of them side by side.\n\n"
    "| No. | Game | In one sentence | Genre | Camera | Look | Best idea in it | Biggest complaint | State |\n|---|---|---|---|---|---|---|---|---|\n" + "\n".join(idx) + "\n")
open(R + r"\games\GAPS.md", "w", encoding="utf-8", newline="\n").write(
    "# What could not be found or opened, per game\n\nCollected from the source lists of the manuals, 25 December 2026. Mistakes found by the checkers are a different thing: they stand in `checks/`.\n\n" + "\n".join(gaps))
json.dump(dict(L=L, D=D), open(R + r"\tools\state\points.json", "w", encoding="utf-8"), ensure_ascii=False)
json.dump({k: v for k, v in rows.items()}, open(R + r"\tools\state\wrap.json", "w", encoding="utf-8"), ensure_ascii=False)
print(len(idx), "in the index;", f"{W:,} words, {P:,} pictures;", {k: len(v) for k, v in rows.items()}, "empty cells:", sum(x.count("|  |") for x in idx))


def row(r, what):
    no, name, j, w, p, main = r
    rep = f"checks/{no}-{j['last']}.md"
    return f"| {no} | [{name}](games/{G[no]['folder']}/00-overview.md) | {w:,} | {p} | {what(j, main)} | [{no}-{j['last']}]({rep}) |"


up = lambda s: s[:1].upper() + s[1:] if s else ""
Z, A, B, C, N = rows["check 3"], rows["second repair"], rows["check 2"], rows["first repair"], rows["new"] + rows["finish"]
ALL = len(Z) + len(A) + len(B) + len(C)
head = lambda t: f"| No. | Game | Words | Pictures | {t} | Report |\n|---|---|---|---|---|---|\n"
T = f"""# Progress report: the game manuals

State: 25 December 2026, 13:00. Every manual is a folder in `games/` with 13 files (`00-overview.md` to `12-sources.md`) and `images/` with an index.

## In short

| | Games |
|---|---|
| **Written completely** (all 13 files, 50 to 100 pictures each) | **{ALL} of {len(G)}** |
| checked at least once by somebody who didn't write it | {ALL} |
| repaired after the first check | {len(Z) + len(A) + len(B)} |
| checked a second time | {len(Z) + len(A)} |
| of these repaired again, so that only a short last look is missing | {len(Z)} |
| **Passed** (a check found nothing more to mend) | **{len(rows['done'])}** |
| **Not started** | **{len(N)}** |

Together the {ALL} manuals hold {W:,} words and {P:,} pictures.

## Done

- **{ALL} complete manuals**, numbers 001 to 064. They can be read and used now; the tables below name what is still open in each.
- [games/INDEX.md](games/INDEX.md): all written games side by side: one sentence, genre, camera, look, best idea, biggest complaint.
- [games/LESSONS.md](games/LESSONS.md): what players love and hate again and again across these games, and 30 ideas for new games.
- [games/GAPS.md](games/GAPS.md): what could not be found or opened, per game.
- `checks/`: the check reports, with every gap, its proof, and what was repaired.

## In progress: {ALL} manuals, written but not passed

No manual has passed its check yet. The owner's rule is strict: one wrong fact is enough for another round. Numbers such as 02 or 09 in the tables mean the file of the manual; codes such as N136 or P72 are single player reviews.

### Group 1: nearly finished ({len(Z) + len(A)})

**1a. Repaired twice ({len(Z)}).** Every mistake that two checks found is mended. **What remains for each: one short last look by a fresh checker.**

{head('Mended after the second check')}""" + "\n".join(row(r, lambda j, m: f"{j['gaps']} points" + ("; the battery complaints now stand as \"at least 46\", a full recount was not made" if r[0] == "035" else "")) for r in Z) + f"""

**1b. Repaired once, checked twice ({len(A)}).** All mistakes of the first check are mended; the second check found a few smaller ones. **What remains for each: mend the listed points, then one short last look.**

{head('Points still open')}""" + "\n".join(row(r, lambda j, m: f"**{j['gaps']}**, most important: {up(m)}") for r in A) + f"""

### Group 2: repaired, second check still to come ({len(B)})

Every mistake that was found is mended, and nothing known is open. **What remains for each: a second check, a small repair, one short last look.** In group 1 the second check found 3 to 11 more small mistakes per manual, so expect the same here.

{head('Mended after the first check')}""" + "\n".join(row(r, lambda j, m: f"{j['gaps'] or 'all'} points" + ("; four review counts (lights, crook, runs badly, beginners) should be counted once more" if r[0] == "008" else "")) for r in B) + f"""

### Group 3: checked once, repair still to come ({len(C)})

The points of the first check are known but **not yet mended**: look into the report before you rely on one of these manuals. **What remains for each: the repair, a second check, a small repair, one short last look.**

{head('Points still open')}""" + "\n".join(row(r, lambda j, m: f"**{j['gaps']}**, most important: {up(m)}") for r in C) + f"""

## Not started: {len(N)} games

Their Steam facts, player reviews and pictures are already collected in the game's folder (`_work`), but no manual is written.

""" + ", ".join(f"{r[0]} {r[1]}" for r in N) + f""".

## How it goes on

- Nothing runs, and nothing starts by itself. The start that was planned for 26 December is cancelled.
- To go on, open this project and say "continue". A written order for every waiting job lies ready in `tools/start/`; `progress.md` is the working list with the exact steps.
- Rough size of the rest, as an estimate from today's costs: finishing the {ALL} written manuals takes about 30 % of one week's quota, the 41 new ones about 50 %.
- The `_work` folders hold the research material. They are needed to go on and can be deleted when everything has passed.
"""
open(R + r"\progress-report.md", "w", encoding="utf-8", newline="\n").write(T)
print("progress-report.md:", len(T.split()), "words")
