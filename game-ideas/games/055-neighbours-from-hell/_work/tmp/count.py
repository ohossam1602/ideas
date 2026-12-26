import json, re, sys
sys.stdout.reconfigure(encoding="utf-8")
W = r"D:/Omar Games/games/055-neighbours-from-hell/_work/"
orig = []
for line in open(W + "reviews/raw.jsonl", encoding="utf-8"):
    e = json.loads(line)
    orig.append((e["n"], e["text"]))
rem = []
for f in ["remaster-negative.txt", "remaster-negative-2.txt", "remaster-negative-3.txt",
          "remaster-positive.txt", "remaster-helpful-en.txt"]:
    for line in open(W + f, encoding="utf-8"):
        m = re.match(r"\[(R[A-Z]?\d+)\+? \| ([^\]]*)\] ?(.*)", line)
        if m:
            rem.append((m.group(1), m.group(3)))
pats = {
    "tom_jerry": r"tom.{0,8}jerry|tom y jerry|том.{0,5}джерри|тома и джерри|猫和老鼠|tom i jerry|tom ve jerry",
    "clay_wallace": r"wallace|gromit|claymation|plasticine|plasticina|пластилин|黏土|粘土|plastelin",
    "home_alone": r"home alone|один дома|小鬼当家|sam w domu|evde tek|solo en casa|kevin allein",
    "laugh_track": r"laugh ?track|закадров|за кадром|观众|audience|laughter|笑声|śmiech w tle",
    "back_crack": r"back.{0,14}(crack|snap|break)|(crack|snap|break)\w*.{0,14}back|闪腰|折断腰|腰",
    "hide_tension": r"heart|tension|nervous|adrenalin|scar(y|ed)|сердц|напряж|страшн|紧张|刺激|gerilim|emoci",
}
for name, rx in pats.items():
    c = re.compile(rx, re.I)
    a = [n for n, t in orig if c.search(t)]
    b = [n for n, t in rem if c.search(t)]
    print(name, "orig", len(a), "remaster", len(b), "| sample", " ".join(a[:8]), "|", " ".join(b[:5]))
print("orig", len(orig), "remaster", len(rem))
