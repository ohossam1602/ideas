import re, sys
base = "D:/Omar Games/games/024-slime-rancher/"
tok = re.compile(r"wiki|TheGamer|Steam|GameSkinny|Almar|BlueStacks|TV Tropes|CGMagazine|patch|JP\b|PC Gamer|press|gameplay\.tips|Game Developer|\b[NP]\d{1,4}\b|Naavik|Vice|Wikipedia|store|Metacritic|OpenCritic|PCGamingWiki|Kinglink|Destructoid|Nintendo|Push Square|Unity|Fextralife|App Store|Google Play|interview|blog|guess|own sum|counted|estimate|\(\d{3}(?:[, ]+\d{3})*\)|\.jpg|\b\d{2}, section|own count|own look|our ")
digits = re.compile(r"(?<![\w.-])\d[\d,.]*(?![\w-])")
for f in sys.argv[1:]:
    lines = open(base + f, encoding="utf-8").read().split("\n")
    print("=====", f)
    i = 0
    while i < len(lines):
        l = lines[i]
        if l.startswith("|"):
            j = i
            while j < len(lines) and lines[j].startswith("|"):
                j += 1
            ctx = "\n".join(lines[max(0, i - 3): min(len(lines), j + 3)])
            if digits.search("\n".join(lines[i:j])) and not tok.search(ctx):
                print("TABLE line", i + 1, "|", lines[i][:120])
            i = j
            continue
        stripped = re.sub(r"^#+ |^\d+\. |^- |\*\*", "", l)
        if not l.startswith("#") and digits.search(stripped) and not tok.search(l):
            print(i + 1, ":", l[:200])
        i += 1
