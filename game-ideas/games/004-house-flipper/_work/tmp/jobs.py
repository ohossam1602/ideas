"""Parse the saved jobs wiki page into one line per job."""
import io
import re
import sys

PAGE = "pages/bloxodes-com-wiki-house-flipper-1-jobs-ad48d.txt"


def parse():
    lines = [l.rstrip("\n") for l in io.open(PAGE, encoding="utf-8")]
    lines = [l.strip() for l in lines if l.strip()]
    jobs = []
    cur = None
    key = None
    for i, l in enumerate(lines):
        if l.startswith("### "):
            cur = {"name": l[4:]}
            jobs.append(cur)
            key = None
            continue
        if cur is None:
            continue
        if re.fullmatch(r"#\d+", l):
            cur["nr"] = l[1:]
        elif l in ("Client", "Task", "DLC"):
            key = l
        elif key and key not in cur:
            cur[key] = l
    return jobs


if __name__ == "__main__":
    for j in parse():
        print("%s | %s | %s | %s | %s" % (
            j.get("DLC", "?"), j.get("nr", "?"), j.get("name"),
            j.get("Client", "-"), j.get("Task", "-")))
