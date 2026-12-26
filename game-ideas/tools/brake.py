"""brake.py: the owner's hard pause at 50 % of the weekly quota. For the lead only.

  brake.py now             the weekly figure, live, how fast it rises, and whether the pause flag is up
  brake.py watch soft      looks every minute and ENDS (which wakes the lead) a few minutes before the limit;
                           raises the pause flag: every teammate's next `gm` command tells it to save and end
  brake.py watch hard      looks every minute and ENDS just before the limit is reached: the lead stops every teammate at once
  brake.py lift            takes the flag down (only after the weekly reset, or on the owner's word)

Run both watches in the background whenever teammates work; no teammate runs without them. Both also end, with the flag up,
when the figure can't be read for eight minutes, and (flag as it is) when a new week has begun.

The figure comes from the account itself: a one-word question to the smallest model, whose answer carries the weekly figure
(3 seconds, about 0.0007 dollars at list price). It counts the whole account, the owner's other sessions too.
A limit other than 50 for tests: BRAKE_LIMIT=9.
"""
import json, os, subprocess, sys, time
from pathlib import Path

LIMIT = float(os.environ.get("BRAKE_LIMIT", 50))
STATE = Path(__file__).resolve().parent / "state"
FLAG, LOG, QUIET = STATE / "PAUSE", STATE / "usage-log.tsv", STATE / "quiet"
CLAUDE = Path(os.environ["USERPROFILE"]) / ".local" / "bin" / "claude.exe"


def ask():
    QUIET.mkdir(exist_ok=True)      # an empty folder to start in, so that nothing else is loaded
    r = subprocess.run([str(CLAUDE), "-p", "Answer with the single word: ok", "--model", "haiku", "--effort", "low", "--output-format", "stream-json", "--verbose",
                        "--no-session-persistence", "--setting-sources", "project", "--strict-mcp-config", "--mcp-config", '{"mcpServers":{}}', "--tools", "", "--disable-slash-commands"],
                       cwd=QUIET, stdin=subprocess.DEVNULL, capture_output=True, text=True, encoding="utf-8", errors="replace", timeout=75, creationflags=0x08000000)
    for line in r.stdout.splitlines():
        if '"rate_limit_event"' in line:
            w = json.loads(line)["rate_limit_info"]["unifiedWindows"]["seven_day"]
            p, reset = round(w["utilization"] * 100, 2), int(w["resetsAt"])
            with open(LOG, "a", encoding="utf-8") as f:
                f.write(f"{int(time.time())}\t{p:g}\t{reset}\t{time.strftime('%Y-%m-%d %H:%M:%S')}\n")
            return p, reset
    raise RuntimeError("no weekly figure in the answer: " + (r.stdout[-200:] or r.stderr[-200:]).replace("\n", " "))


def log():
    out = []
    try:
        for x in LOG.read_text("utf-8").splitlines()[-200:]:
            try:
                a, b, c, *_ = x.split("\t")
                out.append((int(a), float(b), int(c)))
            except ValueError:
                pass                # a broken line never blinds the brake
    except OSError:
        pass
    return out


def figure():
    """The other watch's reading if it is fresh, else a new one."""
    L = log()
    return L[-1][1:] if L and time.time() - L[-1][0] < 40 else ask()


def speed():
    """Points a minute over the last quarter of an hour. Too little to go by: last night's top speed."""
    t = time.time()
    L = [x for x in log() if t - x[0] < 960]
    if len(L) < 3 or L[-1][0] - L[0][0] < 300 or L[-1][1] < L[0][1]:
        return 0.4
    return max(0.1, (L[-1][1] - L[0][1]) / ((L[-1][0] - L[0][0]) / 60))


def flag(level, why):
    FLAG.write_text(f"{level}: {why}, {time.strftime('%d.%m. %H:%M')}", "utf-8")


def watch(level):
    good, week = time.time(), None
    while True:
        try:
            p, reset = figure()
        except Exception as e:
            if time.time() - good > 480:
                flag("hard", "the weekly figure can't be read")
                return print(f"BLIND: {type(e).__name__}: {str(e)[:200]}. The flag is up. Stop every teammate until the figure can be read again.")
            time.sleep(25)
            continue
        good, v = time.time(), speed()
        if week and reset > week + 3600:
            return print(f"NEW WEEK: {p:g} % used, next reset {time.strftime('%d.%m. %H:%M', time.localtime(reset))}")
        week = reset
        top = p + 0.99                  # the figure comes without decimals: count the highest it can be
        if p >= LIMIT - 1 or top + 3 * v >= LIMIT:
            flag("hard", f"{p:g} % of the week's allowance is used")
            return print(f"HARD: {p:g} % of the week used, {v:.2f} points a minute. Stop every teammate NOW, start none until {time.strftime('%d.%m. %H:%M', time.localtime(reset))}.")
        if level == "soft" and (p >= LIMIT - 2 or top + 8 * v >= LIMIT):
            if not FLAG.exists():
                flag("soft", f"{p:g} % of the week's allowance is used")
            return print(f"SOFT: {p:g} % of the week used, {v:.2f} points a minute. The flag is up: teammates save and end. Start none. The hard watch goes on.")
        time.sleep(60)


if __name__ == "__main__":
    a = sys.argv[1:]
    if a == ["now"]:
        try:
            p, reset = ask()
            print(f"{p:g} % of the week used, {speed():.2f} points a minute (0.40 = not enough readings yet), reset {time.strftime('%d.%m. %H:%M', time.localtime(reset))}", end=" | ")
        except Exception as e:
            print(f"not readable: {type(e).__name__}: {str(e)[:200]}", end=" | ")
        print("FLAG UP: " + FLAG.read_text("utf-8") if FLAG.exists() else "no flag")
    elif a in (["watch", "soft"], ["watch", "hard"]):
        watch(a[1])
    elif a == ["lift"]:
        FLAG.unlink(missing_ok=True)
        print("the flag is down")
    else:
        print(__doc__)
