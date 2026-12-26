def fix(p,a,b,c=1):
    s=open(p,encoding='utf-8').read()
    n=s.count(a); assert n==c,(p,a,n)
    open(p,'w',encoding='utf-8',newline='\n').write(s.replace(a,b))
fix('../01-gameplay.md','the Japanese player wiki, TV Tropes and 2,006 player reviews (N and P numbers).','the Japanese player wiki, TV Tropes, two Steam guides (addresses in 12) and 2,006 player reviews (N and P numbers).')
fix('../05-story-and-characters.md','Main sources: TV Tropes, the Japanese player wiki, players\' reviews, the makers\' own announcements (addresses in 12).','Main sources: TV Tropes, the Japanese player wiki, two Steam guides, players\' reviews, the makers\' own announcements (addresses in 12).')
fix('../07-controls-and-interface.md','the Japanese player wiki, texts read from pictures, reviews. The game was not played.','the Japanese player wiki, two Steam guides, texts read from pictures, reviews. The game was not played.')
