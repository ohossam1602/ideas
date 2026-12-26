import hashlib,gzip,re,sys,pathlib,json
sys.stdout.reconfigure(encoding='utf-8')
u="https://jacobwklein.github.io/PC-Building-Simulator/HTML-Calculator/Current-Version/PC-Building-Simulator-HTML-Calculator.html"
p=pathlib.Path("D:/Omar Games/tools/state/cache")/(hashlib.sha1(u.encode()).hexdigest()+".gz")
d=gzip.decompress(p.read_bytes()).decode('utf-8','replace')
i=d.index('var sourceData = ')+len('var sourceData = ')
dec=json.JSONDecoder()
try:
    obj,end=dec.raw_decode(d[i:])
except Exception as e:
    print('err',e)
    # mend trailing commas
    j=d.index('</script>',i)
    s=d[i:j].strip().rstrip(';')
    s=re.sub(r',(\s*[}\]])',r'\1',s)
    obj=json.loads(s)
json.dump(obj,open('parts.json','w',encoding='utf-8'),ensure_ascii=False)
for k,v in obj.items():
    n=len(v)
    if isinstance(v,dict):
        hem=sum(1 for x in v.values() if isinstance(x,dict) and x.get('isHEMPart'))
        shop=sum(1 for x in v.values() if isinstance(x,dict) and not x.get('isHEMPart') and x.get('inShop')=='Yes')
        first=next(iter(v.values())) if v else None
        print(k,'| all',n,'| mod parts',hem,'| game parts',n-hem,'| in shop',shop)
        print('   ',json.dumps(first,ensure_ascii=False)[:900])
    else:
        print(k,type(v),str(v)[:300])
