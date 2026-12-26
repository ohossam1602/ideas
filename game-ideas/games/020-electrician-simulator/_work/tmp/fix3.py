import io
base='D:/Omar Games/games/020-electrician-simulator/'
E={}
def e(f,a,b): E.setdefault(f,[]).append((a,b))
f='07-controls-and-interface.md'
e(f,"PCGamingWiki, whose page has no key or settings pictures, and reviews).","PCGamingWiki, whose page has no key or settings pictures, reviews and a web search). \"GamesKeys\" marks a key from one third-party list of January 2024, not checked against the game.")
e(f,"| I (N81), delete an item with Z* |","| I (N81), delete an item with Z* (X says GamesKeys) |")
e(f,"| Jump, crouch | not found |","| Jump, crouch | Space, Ctrl (GamesKeys) |")
e(f,"| Run | not found |","| Run | Shift (GamesKeys) |")
e(f,"A-to-J Connections says that you can run, dash and crouch; no source names the key for running.","A-to-J Connections says that you can run, dash and crouch; only the GamesKeys list names the PC keys for them, and it names no drop key.")
e('01-gameplay.md',"**the minutes are a guess** (only the 13:34 of the first lesson is read from a result screen).","**the minutes are a guess**. The only measured time is 13:34 for the first lesson alone, one run on a Switch result screen (`images/020-certificate-1-result.jpg`), so a new player may well need longer than 15 minutes.")
e('09-what-players-disliked.md',"about 45 of the 100 critical reviews that mention screws or soldering find this work slow, dull or repetitive (judged passage by passage).","about 45 of roughly 100 critical reviews that mention screws or soldering find this work slow, dull or repetitive (judged passage by passage; for example N202, N223, N392, N505, N564, N720, N732).")
e('12-sources.md',"| https://www.dekudeals.com/items/electrician-simulator , https://cubiq.ru/gametime/electrician-simulator/ |","| https://gameskeys.net/electrician-simulator-controls-guide/ | Third-party list of PC keys (January 2024), read during the repair |\n| https://www.dekudeals.com/items/electrician-simulator , https://cubiq.ru/gametime/electrician-simulator/ |")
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
