import io,sys
sys.stdout=io.TextIOWrapper(sys.stdout.buffer,encoding='utf-8')
P='D:/Omar Games/checks/001-1.md'
t=open(P,encoding='utf-8',newline='').read()
head,sep,tail=t.partition('## Repaired')
new={
'1. ':'1. Done. "I want my money back" is no longer a customer line (06); 01, section 8, now says that a wrong note can be taken back (P156). Whether the game has such a shout, and which key does it, was not found (patch notes, saved guides, PCGamingWiki pictures, one web search; destructoid refused).',
'8. ':'8. Done. 01, section 11: about 20 of 998 (own recount); "most disliked" (05) and "several players dislike" (08-7) replaced: N345 and N489 object to hitting as such, N343 and N519 to the chore of it. 08-7 no longer calls these texts the most shared.',
'12. ':'12. Done. 02, section 3, rewritten from a recount without the fruit sold by weight (mean 3.0 $ up to licence 9, 6.3 $ for 10 to 19, 6.0 $ for 20 to 29: prices rise, then stop rising).',
'Same kind of mistake':'Same kind of mistake elsewhere, also mended: unproven "most/greatest/main" claims softened or marked as our judgement (01, 03, 04, 07, 11); 03 had the price verdict backwards (Vaporlens finds about 20 $ too high); N636\'s hours at writing (61, not 108) in 03; the 100-tills share no longer read as progress (03); P86\'s edited save labelled (03).',
}
lines=tail.split('\n'); done=set()
for i,l in enumerate(lines):
    for k,v in new.items():
        if l.startswith(k) and k not in done: lines[i]=v; done.add(k)
print(len(done),'of',len(new),'report lines replaced')
open(P,'w',encoding='utf-8',newline='').write(head+sep+'\n'.join(lines))
