"""For the lead only. Reads the beginning and the end of the agents' session records and says who works on which game.
   lead.py agents            newest agent of every game: role, id, minutes since its last step, how it stands
   lead.py sync              writes the newest agents' ids into the column Teammate of progress.md
   lead.py pc                free memory, free disk space, size of the agents' records
"""
import sys, re, json, glob, os, time, shutil
from pathlib import Path
sys.stdout.reconfigure(encoding="utf-8")
ROOT = Path(r"D:\Omar Games")
REC = r"C:\Users\ahdeb\.claude\projects\C--Windows-System32\*\subagents\agent-*.jsonl"


def ends(p, a=60000, b=90000):
    with open(p, "rb") as f:
        head = f.read(a)
        f.seek(0, 2)
        f.seek(max(0, f.tell() - b))
        return head.decode("utf-8", "replace"), f.read().decode("utf-8", "replace")


def agents(since=0):
    out = {}
    for p in glob.glob(REC):
        if os.path.getmtime(p) < since:
            continue
        head, tail = ends(p)
        m = re.search(r"\(game (\d{3})", head)
        if not m:
            continue
        first = re.search(r'"timestamp":"([^"]+)"', head)
        w = re.search(r"(Finish|Check|Repair|Make) the ", head)
        st = "handed in" if '"name":"SubagentHandback"' in tail[-30000:] else ("LIMIT" if "hit your weekly limit" in tail[-6000:] or "usage limit" in tail[-6000:].lower() else "")
        r = dict(no=m.group(1), role=(w.group(1).lower() if w else "?"), id=Path(p).stem[6:], start=first.group(1) if first else "",
                 idle=(time.time() - os.path.getmtime(p)) / 60, mb=os.path.getsize(p) / 1e6, state=st)
        if r["no"] not in out or r["start"] > out[r["no"]]["start"]:
            out[r["no"]] = r
    return out


def main(cmd):
    if cmd == "pc":
        rec = sum(os.path.getsize(p) for p in glob.glob(REC)) / 1e9
        print(f"free: C {shutil.disk_usage('C:/').free / 1e9:.1f} GB, D {shutil.disk_usage('D:/').free / 1e9:.1f} GB; agents' records {rec:.1f} GB")
        return
    a = agents(time.time() - 86400 * 3)
    if cmd == "agents":
        for no in sorted(a):
            r = a[no]
            print(f"{no} {r['role']:7} {r['id']}  last step {r['idle']:5.1f} min ago  {r['mb']:6.1f} MB  {r['state']}")
    if cmd == "sync":
        p = ROOT / "progress.md"
        L = p.read_text("utf-8").splitlines()
        n = 0
        for k, x in enumerate(L):
            m = re.match(r"\| (\d{3}) \|", x)
            if m and m.group(1) in a and not a[m.group(1)]["state"]:
                c = [y.strip() for y in x.strip().strip("|").split("|")]
                if c[4] != a[m.group(1)]["id"]:
                    c[4] = a[m.group(1)]["id"]
                    L[k] = "| " + " | ".join(c) + " |"
                    n += 1
        t = p.with_suffix(".tmp")
        t.write_text("\n".join(L) + "\n", encoding="utf-8", newline="\n")
        os.replace(t, p)
        print(n, "teammates entered")


main(sys.argv[1] if len(sys.argv) > 1 else "agents")
