import sys
def r(f,a,b):
    s=open(f,encoding='utf-8').read()
    if s.count(a)!=1: print("PROBLEM",f,s.count(a),a[:60]); return
    open(f,'w',encoding='utf-8').write(s.replace(a,b))
r('09-what-players-disliked.md','crashes after Father\'s Promise; story things leaked into the classic game | N226, news 2017-12 |','after Father\'s Promise the game would not start for some or crashed at certain places (airport); story things leaked into the classic game | N244, N263; news 2017-11-22 and 2017-12-20 |')
r('09-what-players-disliked.md','the game shrank to about 10 MB and did not start','after a new download the game was only ten-odd MB big and did not start')
r('05-story-and-characters.md','soldiers come and kill him (`031-soldiers-in-the-studio.jpg`).','soldiers come and kill him (`031-soldiers-in-the-studio.jpg`). If he names the rebels, the rebels take him away (N380).')
r('07-controls-and-interface.md','N129, P172, P934, P920, N388, N680','N129, N234, P934, P920, N680')
r('07-controls-and-interface.md','loss of the mouse after Alt+Tab (N393, P492).','the game locks up after Alt+Tab, every second time for good (N393); it is thrown out of its window and hangs (P492); a black screen at the start, cured for N226 by deleting the folder `11bitstudios` under AppData/Roaming.')
