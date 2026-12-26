import glob,re,sys
for f in sorted(glob.glob('store-steampowered-com-app-*.txt')):
    L=[l.strip() for l in open(f,encoding='utf-8') if l.strip()]
    def after(k):
        for i,l in enumerate(L):
            if l.rstrip(':').lower()==k and i+1<len(L): return L[i+1]
        return ''
    title=next((l for l in L if l.startswith('# ')),'')
    allrev=next((l for l in L if 'Reviews (' in l or re.search(r'(Positive|Negative|Mixed) \(\d',l) ),'')
    price=next((l for l in L if re.search(r'discounted to \$|^\$\d+\.\d\d',l)),'')
    print(f.split('app-')[1][:12],'|',title[2:70],'|',after('release date'),'|',after('developer'),'|',allrev[:70],'|',price[:80])
