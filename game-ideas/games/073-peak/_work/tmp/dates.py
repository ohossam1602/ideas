import re,glob
news=set(re.findall(r"^### (\d{4}-\d\d-\d\d)",open("_work/steam/news.md",encoding="utf-8").read(),re.M))
for f in sorted(glob.glob("*.md")):
    for i,l in enumerate(open(f,encoding="utf-8"),1):
        for m in re.finditer(r"news[^|()]*?((?:\d{4}-\d\d-\d\d(?:,? (?:and|to) |, )?)+)",l):
            for d in re.findall(r"\d{4}-\d\d-\d\d",m[1]):
                if d not in news: print(f,i,d,l[max(0,m.start()-80):m.end()+20])
