import sys, re
rows = {}
for line in open("images/index.md", encoding="utf-8"):
    m = re.match(r"\| (\d{3})-", line)
    if m:
        c = [x.strip() for x in line.split("|")]
        rows[m.group(1)] = f"{c[1]} :: {c[3]} || {c[4]}"
for n in sys.argv[1:]:
    print(rows[n])
