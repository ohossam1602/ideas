exec(open('/home/claude/gmwork/games/099-the-witness/_work/tmp/ed1.py').read().split('# ---------- 08')[0])
import subprocess
ed('02-content.md',[('| Kepler and Newton, science and belief |','| Kepler and Newton, science and knowing |')])
s=open(B+'12-sources.md').read()
a=s.index('- **How they were read:**'); b=s.index('- **Middle play time**')
s=s[:a]+'''- **How they were read, plainly:** the reading portions show only the first 300 characters of a long review (1,300 of the most helpful ones). 1,351 of the 2,000 are shortened there. Two writers worked one after the other. The first read N1 to N1000 and P1 to P622 in these portions and was stopped early; the second read P623 to P1000 the same way and did not read the first 16 portions again, but tested 20 claims from the notes (right except for two small wordings). In the repair of 2026-12-28 both chance samples and every shortened review that this manual cited at that time were read to the last word. So today 1,065 reviews are read whole: 649 that were never shortened and 416 long ones. **Of 935 long reviews only the beginning was read**; their ends (about 820,000 characters) were only searched for words. A place, a fault or a thought that stands only there can be missing.
- **"How often" in 08 and 09:** 100 bad and 100 good reviews picked by chance (random seed 99), read to the last word and sorted by hand. A first count had rested on shortened texts and came out too low. The review numbers for each complaint and each merit stand in `_work/notes.md`. One reader's judgement: about 10 either way.
'''+s[b:]
w="forget (it|this|the|every|all)|(erase|wipe|lose|no) (my |of )?memory|play it again for the first|first time again|失忆|忘记.{0,12}(再|重)|忘掉.{0,12}(再|重)|забыть.{0,40}(снова|заново|ещё)|記憶を消|oublier"
s=s.replace('### Other games named\n','''
**Read hits.** The wish to forget the game and begin again (08-13): searched with `'''+"forget / erase / wipe / delete with memory / first time again / olvidar / 消除记忆 / 失忆 / 忘记 / 忘掉 / забыть / 記憶を消 / oublier"+'''`, then read; 17 good reviews really say it, named in 08-13.

### Other games named
''')
open(B+'12-sources.md','w').write(s)
for f in('images/index.md','_work/keep.txt'):
    s=open(B+f).read(); print(f,s.count('The harbour seen from the wall.'))
    s=s.replace('The harbour seen from the wall.','The harbour bay with its quay, seen from the wall of the castle where the game starts.')
    s=s.replace('Old paper on a table: a heart','Old paper on a table in sun and leaf shadow: a heart')
    open(B+f,'w').write(s)
# notes
out=subprocess.run(['/usr/bin/python3','-I',B+'_work/tmp/sort2.py'],capture_output=True,text=True).stdout
nm={'rep':'repeats one kind of puzzle / far too many (09-1)','story':'no story / no pay-off / no reason to go on (09-2)','rules':'rules not explained, guessing, lessons elsewhere (09-3)','pret':'pretentious, tiresome texts (09-4)','end':'ending (09-5)','slow':'slow machines, long ways, waiting, "wastes my time" (09-6)','price':'price, not worth the money (09-7)','sick':'sickness, headache, dizziness (09-8)','sense':'sound or colour tasks (09-9)','dist':'broken, spinning, flashing panels (09-10)','spot':'exact spot, pixel hunting (09-11)','phone':'like a phone game (09-13)','chal':'timed challenge (09-14)','lost':'lost, no map, no idea where to go (09-15)','music':'no music (09-16)','wait':'an hour of waiting (09-17)','redo':'failure sends back (09-18)','maker':'the maker as a person','beauty':'beauty of the island (08-1)','learn':'learning rules without words, aha (08-2, 08-3)','secret':'secrets, hidden pictures, lines in the landscape (08-4)','thought':'thoughts, texts, a work of art (08-5)','line':'so much out of one line (08-6)','free':'freedom, go elsewhere when stuck (08-7)','pride':'pride, "genius" (08-8)','calm':'calm, silence, relaxing (08-9)','stay':'stays in the head, lines in real life (08-10)','together':'played with others (08-12)','forget':'wants to forget it and begin again (08-13)'}
L=[]
for l in out.split('\n'):
    p=l.split()
    if not p: continue
    if p[0] in 'NP' and p[1]=='100': L.append('\n**'+{'N':'Negative','P':'Positive'}[p[0]]+', of 100:**'); continue
    if p[0] in nm: L.append(f"- {nm[p[0]]}: **{p[1]}** ({' '.join(p[2:])})")
new='''## Counts from the two chance samples (tmp/sort2.py, seed 99; 100 negative + 100 positive), sorted again on the WHOLE text, 2026-12-28
The first sort (tmp/sample.py) had cut each review at 1,300 characters (500 for Chinese, Japanese, Korean); 62 of the 200 were seen only in part. These lists replace it. One reader's judgement; several points per review. Point numbers are the new ones in 08 and 09.
'''+'\n'.join(L)+'''

Decisions: N391 writes that he has no 3D sickness and "threw up" from such tasks: taken as a figure of speech, not counted as sick. N222 went from "repeats" to "slow" (its "tedium" means running about and waiting). N473, N552 and N639 went from "rules" to "exact spot". Flashing is named in N84 N165 N390 N766 N974 N996. Nobody in the sample complains of a refused right answer.
Bad reviews of the sample that praise the look (43): N24 N44 N53 N89 N113 N137 N140 N147 N156 N176 N182 N184 N209 N218 N236 N258 N276 N338 N347 N372 N390 N398 N413 N432 N436 N473 N502 N542 N548 N628 N694 N701 N733 N734 N740 N747 N766 N811 N922 N924 N939 N961 N962.
Good reviews of the sample that tell or warn of sickness (7): P95 P222 P236 P414 P488 P623 P736.
'''
p=B+'_work/notes.md'; s=open(p).read()
a=s.index('## Counts from two chance samples'); b=s.index('Key-word counts (all 2,000')
s=s[:a]+new+s[b:]
open(p,'w').write(s)
