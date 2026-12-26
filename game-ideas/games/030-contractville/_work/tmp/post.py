import sys, re
from pathlib import Path
sys.stdout.reconfigure(encoding="utf-8")
t = Path(sys.argv[1]).read_text("utf-8")
start = int(sys.argv[3]) if len(sys.argv) > 3 else 0
for p in re.split(r"\n(?=### 20)", t):
    if re.match(r"\s*### " + sys.argv[2], p):
        print(p[start:])
