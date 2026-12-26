"""start.py: which job waits for each game, and the written order for the teammate who takes it. For the lead only.
  start.py            list of all jobs that wait, in the order they should start (nothing is written)
  start.py write      writes the orders to tools/start/NNN.md and keeps a copy of the text of every manual that will be repaired (for `gm changes`)
  start.py NNN        writes the order of this one game (and the copy) and prints the short start message for the Agent tool
"""
import glob, json, os, re, shutil, sys
ROOT = r"D:\Omar Games"
G = {f"{int(g['no']):03d}": g for g in json.load(open(ROOT + r"\tools\state\games.json", encoding="utf-8"))}
ORDER = {"second repair": 0, "check 3": 1, "check 2": 2, "first repair": 3, "third repair": 1, "check 1": 4, "finish": 5, "new": 6}


def jobs():
    out = []
    for l in open(ROOT + r"\progress.md", encoding="utf-8"):
        m = re.match(r"\| (\d{3}) \| (.*?) \| (.*?) \| (\w+) \| (.*?) \| (.*?) \| (.*) \|\s*$", l)
        if not m:
            continue
        no, name, _, state, _, _, note = m.groups()
        free = state == "waiting" or note.rstrip().endswith("KEPT BACK, nobody works on it yet")
        rep = sorted(glob.glob(rf"{ROOT}\checks\{no}-*.md"))
        last = int(rep[-1][-4]) if rep else 0
        t = open(rep[-1], encoding="utf-8", errors="replace").read() if rep else ""
        mended = "## Repaired" in t
        gaps = re.search(r"GAPS:\s*(\d+)", t)
        if state == "waiting":
            kind = "finish" if os.path.exists(rf"{ROOT}\games\{G[no]['folder']}\_work\handover.md") else "new"
        elif state == "repairing" and last and not mended:
            kind = {1: "first repair", 2: "second repair"}.get(last, "third repair")
        elif state == "checking" and (mended or not last):
            kind = f"check {last + 1}"
        elif state in ("done", "stuck"):
            continue
        else:
            kind = "LOOK: state and report don't fit"
        out.append(dict(no=no, name=name, kind=kind, last=last, gaps=int(gaps[1]) if gaps else 0, free=free))
    return sorted(out, key=lambda j: (ORDER.get(j["kind"], 9), j["gaps"] if "repair" in j["kind"] else 0, j["no"]))


def order(j):
    no, name, k, fo = j["no"], j["name"], j["kind"], G[j["no"]]["folder"]
    man, brief = rf"{ROOT}\games\{fo}", rf"{ROOT}\briefs\{fo}.md"
    if "repair" in k:
        second = k != "first repair"
        text = (f"# Order: {k}, {name} (game {no})\n\nYou repair the manual of ONE game. Read your whole brief first, {ROOT}\\tools\\repair-brief.md, and carry it out from start to end.\n\n"
                f"- The manual: {man}\n- Rules and tool: {brief}\n- The checker's gaps: {ROOT}\\checks\\{no}-{j['last']}.md\n\n"
                + (f"This is a **{k}**: the gaps are few and exact. Do what the brief says about a second repair: only these passages, no reading through, no further improvements.\n" if second else
                   f"Mend exactly those gaps, plus everything that `gm check {no}` names (points without a reason in 08 and 09, wrong US prices).\n")
                + "Look every fact up yourself first and keep everything else as it is. You work in advisor mode: ask the advisor only as the brief says. End with at most five lines, as the brief says.\n")
        msg = f"Repair the manual of ONE game: {name} (game {no}), {k}. Your written order is {ROOT}\\tools\\start\\{no}.md: read it first, then the brief it names, and carry both out from start to end. You work in advisor mode."
    elif k.startswith("check"):
        r = int(k[-1])
        text = (f"# Order: check round {r}, {name} (game {no})\n\nYou check the manual of ONE game. You didn't write or repair it. Read your whole brief first, {ROOT}\\tools\\check-brief.md, and carry it out from start to end"
                + (f", the way it describes for round {r}" if r > 1 else "") + f".\n\n- The manual: {man} (change nothing there)\n- Rules and tool: {brief}\n"
                + (f"- The report of round {r - 1}, with what was repaired: {ROOT}\\checks\\{no}-{r - 1}.md\n" if r > 1 else "") + f"- Your report: {ROOT}\\checks\\{no}-{r}.md\n\n"
                "You work in advisor mode: ask the advisor only as the brief says. Be strict and fair, prove every gap; PASS when every box of section 6 is true. End with at most five lines, as the brief says.\n")
        msg = f"Check the manual of ONE game: {name} (game {no}), round {r}. Your written order is {ROOT}\\tools\\start\\{no}.md: read it first, then the brief it names, and carry both out from start to end. You work in advisor mode."
    else:
        text = (f"# Order: the manual of {name} (game {no})\n\nYou make the manual for ONE game. Read your whole brief first, {brief}, and carry it out from start to end; it holds the task, the rules and the tools.\n\n- Your folder: {man} (write only there)\n"
                + ("- A teammate worked on it before: read `_work/handover.md` right after the brief, keep what is good, do nothing twice.\n" if k == "finish" else "")
                + "\nInvent nothing. You work in advisor mode: ask the advisor when the brief says so. End with at most ten lines, as the brief says.\n")
        msg = f"{'Finish' if k == 'finish' else 'Make'} the manual for ONE game: {name} (game {no}). Your written order is {ROOT}\\tools\\start\\{no}.md: read it first, then the brief it names, and carry both out from start to end. You work in advisor mode."
    return text, msg


def write(j):
    text, msg = order(j)
    os.makedirs(ROOT + r"\tools\start", exist_ok=True)
    open(rf"{ROOT}\tools\start\{j['no']}.md", "w", encoding="utf-8", newline="\n").write(text)
    if "repair" in j["kind"]:
        s, d = rf"{ROOT}\tools\state\snap\{j['no']}", rf"{ROOT}\games\{G[j['no']]['folder']}"
        shutil.rmtree(s, ignore_errors=True)            # only the lead's own earlier copy
        os.makedirs(s)
        for f in glob.glob(d + r"\[01][0-9]-*.md"):
            shutil.copy2(f, s)
        if os.path.exists(d + r"\images\index.md"):
            shutil.copy2(d + r"\images\index.md", s + r"\images_index.md")
        os.utime(s)
    return msg


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    J, a = jobs(), sys.argv[1:]
    if a == ["write"]:
        for j in J:
            if j["free"] and not j["kind"].startswith("LOOK"):
                write(j)
        print(len([j for j in J if j["free"]]), "orders written")
    elif a:
        j = next(j for j in J if j["no"] == a[0].zfill(3))
        print(("" if j["free"] else "SOMEBODY IS ENTERED ON IT ALREADY: ") + j["kind"] + "\n" + write(j))
    else:
        for k in sorted({j["kind"] for j in J}, key=lambda k: ORDER.get(k, 9)):
            v = [j for j in J if j["kind"] == k]
            print(f"{k} ({len(v)}): " + ", ".join(f"{j['no']} {j['name']}" + (f" [{j['gaps']}]" if "repair" in k else "") + ("" if j["free"] else " (running)") for j in v))
