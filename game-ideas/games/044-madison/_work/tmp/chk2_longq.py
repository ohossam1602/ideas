import re,glob,sys
sys.stdout.reconfigure(encoding='utf-8')
for f in sorted(glob.glob('*.md')):
    for i,line in enumerate(open(f,encoding='utf-8'),1):
        for q in re.findall(r'"([^"]{60,})"', line):
            ends=len(re.findall(r'[.!?。！？](\s|$|[一-鿿가-힣])', q))
            if ends>=3: print(f,i,ends,':',q[:220])
