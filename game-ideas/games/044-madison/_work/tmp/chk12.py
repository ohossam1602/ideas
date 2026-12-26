import glob,re,sys,os
sys.stdout.reconfigure(encoding='utf-8')
pages={os.path.basename(f):open(f,encoding='utf-8',errors='replace').read() for f in glob.glob('D:/Omar Games/games/044-madison/_work/pages/*.txt')}
def norm(s): return re.sub(r'[^\w]+',' ',s.lower().replace('’',"'").replace("'",'')).strip()
np={k:norm(v) for k,v in pages.items()}
Q=['made me laugh or cringe every single time','goofy','a standout','tedious slog','felt cheated','absolutely nails the horror vibes','probably the closest thing to P.T.','might just be one of the best horror games I','I like the tension of shaking a Polaroid to see what big revelation appears','I eventually stopped jumping at the same door-closing sound effect','a county fair haunted house with a broken record player','after the 400th time','100% more important than the direct depiction','shocked and horrified','carries on doing the ritual for her','a square of darkness','a little rough','exercise in frustration','the only real music','a really clever way of keeping you on edge','Alyssa needed the job. The Maxwells needed someone','MADiSON is not a horror game with an instant camera','climbing a staircase of increasing horror','the best in class','Hundreds of thousands','A team of two','a square with a handful of paths','companion','ease up on the puzzles','Blue knees is behind and will find what he has been looking for','Phenomenal','sparsely used']
for q in Q:
    n=norm(q); hits=[k for k,v in np.items() if n in v]
    print(('OK ' if hits else 'NO '),q,'->',[h[:40] for h in hits][:3])
