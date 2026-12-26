import hashlib,gzip,re,sys,pathlib,json
sys.stdout.reconfigure(encoding='utf-8')
u="https://jacobwklein.github.io/PC-Building-Simulator/HTML-Calculator/Current-Version/PC-Building-Simulator-HTML-Calculator.html"
p=pathlib.Path("D:/Omar Games/tools/state/cache")/(hashlib.sha1(u.encode()).hexdigest()+".gz")
d=gzip.decompress(p.read_bytes()).decode('utf-8','replace')
code=d[3617800:]
open('calc_code.js','w',encoding='utf-8').write(code)
for kw in ('298','164','0.85','0.15','harmon','coreClockMultiplier','memChannelsMultiplier','GT1Single','partRanking','overclock','Overclock','sellPrice','hardmode','budget','Budget'):
    for m in list(re.finditer(re.escape(kw),code))[:3]:
        print('##',kw,m.start(),code[max(0,m.start()-160):m.end()+260].replace('\n',' ')[:430])
