import io
base='D:/Omar Games/games/020-electrician-simulator/'
E={}
def e(f,a,b): E.setdefault(f,[]).append((a,b))
e('00-overview.md',"The studio repaired exactly what players had complained about:","Several changes answer what players had complained about (my reading):")
e('01-gameplay.md',"## 18. The first 15 minutes, step by step\n","## 18. The first 15 minutes, step by step\n\nThe steps come from pictures and reviews; **the minutes are a guess** (only the 13:34 of the first lesson is read from a result screen).\n")
e('01-gameplay.md',"| Minute (about) | What happens |","| Minute (guess) | What happens |")
e('03-progression-and-economy.md',"the studio has taught its public to wait.","the studio has taught its public to wait (my reading).")
e('05-story-and-characters.md',"The VR version answered: customers phone during the job (Steam).","In the VR version customers phone during the job (Steam).")
e('08-what-players-liked.md',"about ten Turkish reviews thank for the Turkish text","about ten Turkish reviews thank for or praise the Turkish text")
e('09-what-players-disliked.md',"- **How often:** about 50 critical reviews name screws or solder points together with a word for tiring or boring (word search).","- **How often:** about 35 of the 103 critical reviews that mention screws or soldering complain that this work is slow or dull (judged passage by passage).")
e('09-what-players-disliked.md',"- **How often:** about 20 reviews, most of them Chinese (19 Chinese reviews name translation, word search; not all of them complain).","- **How often:** about 25 reviews complain of the translation (about 16 critical, 10 happy ones), two thirds of them Chinese (word search, then each passage judged).")
e('10-similar-games.md',"comes from phones, so it works with a finger (general knowledge).","comes from phones, so it works with a finger (its Steam page lists a mobile game award nomination).")
e('10-similar-games.md',"customers are visible and move, they phone you;","\"fully animated characters\" and phone conversations with clients;")
fail=0
for f,pairs in E.items():
    s=io.open(base+f,encoding='utf-8',newline='').read()
    crlf='\r\n' in s; s=s.replace('\r\n','\n')
    for a,b in pairs:
        if s.count(a)!=1: print('FAIL',f,s.count(a),a[:60]); fail+=1; continue
        s=s.replace(a,b)
    if crlf: s=s.replace('\n','\r\n')
    io.open(base+f,'w',encoding='utf-8',newline='').write(s)
print('fails',fail)
