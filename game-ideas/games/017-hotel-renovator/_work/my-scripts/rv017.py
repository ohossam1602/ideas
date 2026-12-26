# Prints full reviews of game 017 (Hotel Renovator) by their number, e.g. P499 N12
import json,sys
sys.stdout.reconfigure(encoding="utf-8")
p="D:/Omar Games/games/017-hotel-renovator/_work/reviews/raw.jsonl"
want=set(sys.argv[1:])
for l in open(p,encoding="utf-8"):
    d=json.loads(l)
    if d["n"] in want:
        print(f'[{d["n"]} | {d["date"]} | {d["hours_then"]} h | {d["language"]} | helpful {d["helpful"]}]',d["text"].replace("\n"," / "))
        print()
