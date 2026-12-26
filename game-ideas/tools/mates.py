"""mates.py: what each teammate of the present run really does: model, steps, questions to the advisor and whether it answered, list-price cost so far. For the lead only; reads the session records.
  mates.py [since HH:MM]        one line per teammate begun since then (default: 09:00 today)
"""
import collections, datetime as dt, glob, json, os, re, sys
from concurrent.futures import ProcessPoolExecutor
SUB = r"C:\Users\ahdeb\.claude\projects\C--Windows-System32\2f177c99-18ac-4e7b-8039-2901ab16188f\subagents"
PRICE = {"sonnet": (2.0, 2.5, 0.1, 10.0), "opus": (4.0, 5.0, 0.2, 20.0)}      # dollars a million: new, written to memory, read again, output (from this account's own cost lines)


def one(p):
    r = dict(file=os.path.basename(p)[6:-6], no="?", kind="?", model=collections.Counter(), adv=0, ans=[], cost=0.0, advcost=0.0, first="", last="", mem=0)
    seen = {}
    for l in open(p, encoding="utf-8", errors="replace"):
        try:
            d = json.loads(l)
        except ValueError:
            continue
        t = d.get("timestamp") or r["last"]
        r["first"], r["last"] = r["first"] or t, t
        m = d.get("message") or {}
        c = m.get("content")
        if r["no"] == "?" and d.get("type") == "user":
            x = c if isinstance(c, str) else " ".join(b.get("text", "") for b in c or [] if isinstance(b, dict))
            k = re.search(r"\(game (\d{3})\)", x)
            if k:
                r["no"], r["kind"] = k[1], x.split()[0].lower()
        for b in c if isinstance(c, list) else []:
            if not isinstance(b, dict):
                continue
            if b.get("name") == "advisor":
                r["adv"] += 1
            if b.get("type") == "advisor_tool_result" or (b.get("type") == "tool_result" and "advisor" in str(b.get("tool_use_id"))):
                k = b.get("content")
                s = json.dumps(k, ensure_ascii=False)
                r["ans"].append(len(s) if "error" not in s[:120].lower() else 0)
        if d.get("type") == "assistant" and m.get("usage"):
            seen[m.get("id")] = (m.get("model") or "", m["usage"])      # the last record of a step holds its final figures
    for model, u in seen.values():
        if "claude" not in model:
            continue
        r["model"][model.replace("claude-", "")] += 1
        for i in u.get("iterations") or [u]:
            a = "advisor" in str(i.get("type"))
            pr = PRICE["opus" if a or "opus" in model else "sonnet"]
            x = (i.get("input_tokens", 0) * pr[0] + i.get("cache_creation_input_tokens", 0) * pr[1] + i.get("cache_read_input_tokens", 0) * pr[2] + i.get("output_tokens", 0) * pr[3]) / 1e6
            r["cost"] += x
            r["advcost"] += x if a else 0
        r["mem"] = u.get("input_tokens", 0) + u.get("cache_creation_input_tokens", 0) + u.get("cache_read_input_tokens", 0)
    return r


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    since = sys.argv[2] if len(sys.argv) > 2 else "09:00"
    t0 = dt.datetime.combine(dt.date.today(), dt.time.fromisoformat(since)).timestamp()
    fs = [p for p in glob.glob(SUB + r"\agent-*.jsonl") if os.path.getctime(p) >= t0]
    if len(fs) > 6:
        with ProcessPoolExecutor(6) as ex:
            R = list(ex.map(one, fs))
    else:
        R = [one(p) for p in fs]
    R = sorted((r for r in R if r["no"] != "?"), key=lambda r: (r["no"], r["first"]))
    L = lambda s: dt.datetime.fromisoformat(s.replace("Z", "+00:00")).astimezone().strftime("%H:%M")
    for r in R:
        print(f'{r["no"]} {r["kind"]:7} {L(r["first"])}-{L(r["last"])}  {dict(r["model"])}  asked {r["adv"]}, answers {r["ans"]}  memory {r["mem"] // 1000}k  ${r["cost"]:.2f} (advisor ${r["advcost"]:.2f})')
    print(f'{len(R)} teammates, ${sum(r["cost"] for r in R):.2f}, advisor ${sum(r["advcost"] for r in R):.2f}; not on Sonnet: {[r["no"] for r in R if any("sonnet" not in m for m in r["model"])]}; asked and got no answer: {[r["no"] for r in R if r["adv"] and not any(r["ans"])]}; never asked yet: {[r["no"] for r in R if not r["adv"]]}')
