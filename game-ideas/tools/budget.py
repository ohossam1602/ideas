"""budget.py: may another teammate be started, or does the rest of the owner's 50 % only just cover those who are running? For the lead only.
  budget.py [check|repair|new|finish]     how much the running ones still need, how much is left before the soft stop at 48 %, and whether one more of this kind fits
"""
import datetime as dt, glob, os, re, statistics as st, sys
from concurrent.futures import ProcessPoolExecutor
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mates import one, SUB
STATE = r"D:\Omar Games\tools\state"
STOP = 48.0
GUESS = {"finish": 7.0, "check": 9.0, "repair": 5.0, "new": 17.0, "make": 17.0}       # list-price dollars per teammate, until enough have finished


def ended(p):
    """Has this teammate handed back its report?"""
    with open(p, "rb") as f:
        f.seek(max(0, os.path.getsize(p) - 60000))
        return b'"SubagentHandback"' in f.read()


def both(p):
    r = one(p)
    r["ended"] = ended(p)
    return r


def run_start():
    """Moment the present run began: state/run-start.txt (seconds), otherwise nine o'clock this morning."""
    try:
        return float(open(STATE + r"\run-start.txt").read())
    except (OSError, ValueError):
        return dt.datetime.combine(dt.date.today(), dt.time(9, 0)).timestamp()


def inside(week, now, spent, per):
    """The account shows whole percents only. How far are we past the last step? Judged by what was spent since that step was first seen."""
    F, rows = STATE + r"\spent.tsv", []
    try:
        rows = [(float(a), float(b), w) for a, b, w, *_ in (l.rstrip("\n").split("\t") for l in open(F, encoding="utf-8"))]
    except (OSError, ValueError):
        pass
    with open(F, "a", encoding="utf-8") as f:
        f.write(f"{now}\t{spent:.2f}\t{week}\t{dt.datetime.now():%Y-%m-%d %H:%M}\n")
    rows = [r for r in rows if r[2] == week and r[1] <= spent + 0.01]
    same, before = [r[1] for r in rows if r[0] == now], [r[1] for r in rows if r[0] < now]
    if not same:
        return 0.0
    at = (max(before) + min(same)) / 2 if before else min(same)
    return max(0.0, min(0.95, (spent - at) / per))


def reading():
    """Last figure of the week, the figure at the run's start, the time and the name of the week."""
    rows = []
    for l in open(STATE + r"\usage-log.tsv", encoding="utf-8"):
        c = l.rstrip("\n").split("\t")
        try:
            rows.append((int(c[0]), float(c[1]), c[2]))
        except (ValueError, IndexError):
            pass
    week = [r for r in rows if r[2] == rows[-1][2]]
    t0 = run_start() + 120
    return week[-1][1], next((r[1] for r in week if r[0] >= t0), week[0][1]), week[-1][0], week[-1][2]


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    want = sys.argv[1] if len(sys.argv) > 1 else "check"
    t0 = run_start()
    with ProcessPoolExecutor(6) as ex:
        R = [r for r in ex.map(both, [p for p in glob.glob(SUB + r"\agent-*.jsonl") if os.path.getctime(p) >= t0]) if r["no"] != "?"]
    usual, spent = dict(GUESS), sum(r["cost"] for r in R)
    for k in usual:
        d = [r["cost"] for r in R if r["ended"] and r["kind"] == k]
        if len(d) >= 5:
            usual[k] = st.mean(d)
    run = [r for r in R if not r["ended"]]
    need = sum(max(1.2, usual.get(r["kind"], 9.0) - r["cost"]) for r in run)
    now, start, t, week = reading()
    per = spent / (now - start) if now - start >= 3 else 37.0                          # dollars that make one point of the week
    past = inside(week, now, spent, per)
    free = STOP - now - past
    kinds = {k: sum(r["kind"] == k for r in run) for k in usual if any(r["kind"] == k for r in run)}
    print(f'week {now:.0f} % (more exactly about {now + past:.1f}), ${per:.0f} a point | running {len(run)} {kinds}: need about {need / per:.1f} points | free before {STOP:.0f} %: {free:.1f} | '
          f'usual cost: {", ".join(f"{k} ${v:.1f}" for k, v in usual.items() if k in ("finish", "check", "repair"))}')
    rest = free - need / per
    print(f'one more {want} ({usual[want] / per:.2f} points): {"YES" if rest > usual[want] / per + (0.45 if past else 0.7) else "NO, it would not finish before the pause"}; after the running ones about {rest:.1f} points remain')
