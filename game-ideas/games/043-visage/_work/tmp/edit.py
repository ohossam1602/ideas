import re
G='/home/claude/gmwork/games/043-visage/'
F={}
def rd(f):
    if f not in F: F[f]=open(G+f,encoding='utf-8').read()
    return F[f]
def sub(f,a,b):
    t=rd(f); c=t.count(a)
    if c!=1: raise SystemExit('%s: %d times: %s'%(f,c,a[:80]))
    F[f]=t.replace(a,b)
f8,f9,f11='08-what-players-liked.md','09-what-players-disliked.md','11-how-ours-could-be-better.md'
# ---- 08
sub(f8,'''- **Counts** are our own hand counts from the first round, when long texts were still cut; read them as "about", not as exact figures. A word search by script over all complete English texts gives the same picture (table at the end of `09-what-players-disliked.md`). One review can name several points.''',
'''- **Counts** were made again on 2027-01-02 over the whole texts: a wide word list in up to twelve languages for each point, then every hit read in its place, doubtful ones in all their places. Only hits that really say it count. So the figures are one reader's judgement and lower limits: praise without a word of the list is missed. Where a line says "word count", nobody judged the hits. Word lists: `12-sources.md`, section 12; the review numbers behind each figure: `_work/notes.md`. One review can name several points.''')
H=[("about 615 of 997 (62%), the most named strength.","469 of 997 (47%) praise dread, tension or atmosphere; with point 2 the most named strength."),
("about 565 of 997 (57%) call it very frightening or the most frightening game they know.","502 of 997 (50%) call it very frightening or the most frightening game they know, or tell how it scared them."),
("about 305 of 997 (31%) praise house and graphics.","256 of 997 (26%) praise house or graphics."),
("about 250 of 997 (25%) use a word for sound or music (word count, not all of it praise).","234 to 247 of 997 (about 24%) use a word for sound or music, depending on the word list (word count, not all of it praise)."),
('about 150 of 997 (15%) name "P.T.", Silent Hills or the playable teaser (word count);','150 of 997 (15%) name "P.T.", Silent Hills or the playable teaser (word count; the 146 in `10-similar-games.md` come from a slightly narrower word list);'),
("roughly 120 of 997 (12%), an estimate: about 205 good reviews mention jump scares or cheap scares, and of 40 read, 23 praise the restraint.","98 of 997 (10%) praise the restraint; about 205 mention jump scares or cheap scares at all."),
("about 150 of 997 (15%).\n**Why:** the ghosts were people","182 of 997 (18%) praise the story or the stories.\n**Why:** the ghosts were people"),
("74 of 997 use words such as random or unpredictable (keyword count).","75 of 997 use words such as random or unpredictable (word count)."),
("about 90 of 997 (9%).","88 of 997 (9%)."),
("about 70 of 997 (7%).","66 of 997 (7%)."),
("101 to 117 of 997 use a word for lamp, candle or lighter, not all with praise (our word count over all languages; the higher figure also counts","91 to 117 of 997 use a word for lamp, candle or lighter, not all with praise (word count over all languages, depending on the word list; the highest figure also counts"),
("about 45 of 997 (5%).","56 of 997 (6%)."),
("about 40 of 997 (4%) tell such a story; 105 name friends or partners.","45 of 997 (5%) tell such a story; 10 more played it for viewers on a stream."),
("a small group, often those with many hours.","not counted; single reviews."),
("32 of 997 mention performance (keyword count).","31 of 997 use a word for performance (word count)."),
("see dislike 8 for the other side","see 09-11 for the other side")]
for a,b in H: sub(f8,a,b)
# ---- 09
sub(f9,'''- **Counts** are our own hand counts from the first round, when long texts were still cut: read them as "about" and as lower limits. A word search by script checks them (last table). One review can name several points.''',
'''- **Counts** were made again on 2027-01-02 over the whole texts: a wide word list in up to twelve languages for each point, then every hit read in its place, doubtful ones in all their places; the 116 negative reviews that no list caught were looked at too (their first 300 characters). Only hits that really say it count. So the figures are one reader's judgement and lower limits. Word lists: `12-sources.md`, section 12; the review numbers behind each figure: `_work/notes.md`. One review can name several points.''')
a=rd(f9).index('| Complaint | Negative'); b=rd(f9).index('## Players, most important first')
F[f9]=rd(f9)[:a]+'''| Complaint | Negative (of 995) | Also said by fans (of 997) |
|---|---|---|
| No idea what to do next | 490 (49%) | 243 (24%) |
| Boring or not frightening | 352 (35%) | not counted |
| Controls, inventory, doors | 281 (28%) | 122 (12%) |
| Bugs, crashes, lost saves | 220 (22%) | 98 (10%) |
| Slow walking, long scenes | 143 (14%) | not counted |
| Light and sanity as a chore | 128 (13%) | not counted |
| Story and ending | 123 (12%) | not counted |
| Unfair, random or repeated deaths | 118 (12%) | not counted |
| Price | about 80 (8%) | not counted |
| Too dark, flashes, headache | 73 (7%) | not counted |
| The same tricks again | 60 (6%) | not counted |

'''+rd(f9)[b:]
H=[("about 510 of 995, and a quarter of the fans. In each period the first complaint.","490 of 995 (49%), and 243 of 997 fans (24%). Among the first hundred negative reviews (Early Access) controls (37) and boredom (27) were named more often than this (23); in every later hundred it comes first."),
("about 275 of 995, and one in six fans.","281 of 995 (28%), and about one in eight fans (122 of 997)."),
("about 270 of 995 say boring or not frightening.","352 of 995 (35%) say boring, not frightening, or not frightening any more."),
("about 200 of 995, and one in eight fans, up to December 2026.","220 of 995 (22%), and about one in ten fans (98 of 997), up to December 2026."),
("about 105 of 995.","118 of 995 (12%)."),
("about 95 of 995.","143 of 995 (14%) name slow walking, long scenes, loading or long ways back."),
("about 70 of 995; also many fans.","123 of 995 (12%); fans say it too (P445), not counted."),
("strong in Early Access (about 10 of the first 110 negative reviews), later part of point 3.","60 of 995 (6%): 9 of the first 110 negative reviews, about 6 in each later hundred. It is also one cause of point 2."),
("about 55 of 995.","73 of 995 (7%)."),
("about 40 of 995; 122 use the word sanity.","128 of 995 (13%)."),
("named by about 20 negative and about 60 positive reviews (our count over the portions); one critic","45 of 995 negative (5%) and 43 of 997 positive reviews (4%); one critic"),
("a small number, but with strong words, and many jokes by fans.","11 of 995 negative and 15 of 997 positive reviews; few, but with strong words."),
("(word search over the whole texts, every hit read in its place)","(counted like the others)"),
("about 20 of the first 110 negative reviews; about 10 later ones on virtual reality; the missing repairs are named until today.","54 of 995 (5%): 20 of the first 110 negative reviews, 18 more up to November 2020, 16 later. 8 in all name the missing virtual reality (the last one N559). The missing repairs are named until today."),
("some in each portion, mostly fans.","19 of 995 negative and 11 of 997 positive reviews."),
("about 5 to 10 per hundred early reviews, less later.","53 of 995 (5%), early and late alike (6 of the first 110)."),
]
for a,b in H: sub(f9,a,b)
# ---- renumber
def renum(f,M):
    t=rd(f); i=t.index('### 1. '); j=t.index('\n## ',i)+1
    P=re.split(r'(?m)^(?=### \d+\. )',t[i:j])[1:]
    P={int(re.match(r'### (\d+)',p)[1]):p.rstrip('\n') for p in P}
    assert sorted(P)==sorted(M)==sorted(M.values())
    N={M[k]:re.sub(r'^### \d+',"### %d"%M[k],p) for k,p in P.items()}
    F[f]=t[:i]+'\n\n'.join(N[k] for k in sorted(N))+'\n\n'+t[j:]
M8={k:k for k in range(1,16)}; M8.update({7:5,5:6,6:7})
M9={1:1,3:2,2:3,4:4,6:5,10:6,7:7,5:8,13:9,9:10,8:11,16:12,11:13,14:14,15:15,12:16}
M9.update({11:12,16:13}) # second half 5% + 4% of the fans before borrowed ideas 5%
M9[14],M9[15]=14,15
renum(f8,M8); renum(f9,M9)
# ---- 11
sub(f11,'keep the house and the dread that 62% of the happy players love, and remove the lostness that 51% of the unhappy players complain about.','keep the house (praised by 26% of the happy players) and the dread (47%), and remove the lostness that 49% of the unhappy players complain about.')
sub(f11,'57% of the happy players call Visage very frightening','Half of the happy players (50%) call Visage very frightening')
t=rd(f11)
head=t.index('## Keep as an idea')
t=t[:head]+re.sub(r'\b(08|09)-(\d+)\b',lambda m:'%s-%d'%(m[1],(M8 if m[1]=='08' else M9)[int(m[2])]),t[head:])
# cross-check table in order
i=t.index('| 09-1 lost |'); j=t.index('\n\n',i); rows=t[i:j].split('\n')
out=[]
for r in rows:
    if ', 09-' in r:
        out+=['| 09-%d price | 24 |'%M9[13],'| 09-%d promises | 24 |'%M9[14]]
    else: out.append(r)
out.sort(key=lambda r:int(re.match(r'\| 09-(\d+)',r)[1])); assert len(out)==16
t=t[:i]+'\n'.join(out)+t[j:]
# sort number lists such as "09-3 and 09-2"
def srt(m):
    a,b=m[2],m[4]
    return m[0] if int(a)<int(b) else '%s-%s%s%s-%s'%(m[1],b,m[3],m[1],a)
t=re.sub(r'\b(08|09)-(\d+)((?:, | and ))\1-(\d+)\b',srt,t)
F[f11]=t
# ---- others
sub('00-overview.md','(our hand count)','(490 and 243, our count)')
sub('00-overview.md','then slowly down to 65% in October 2026.','then slowly down: 86% in 2021, 80% in 2023, 72% in 2026 (by year; single months go up and down: 65% in October 2026, 77% in November).')
sub('00-overview.md','Allison Road was cancelled in 2016 (Wiki).','Allison Road was cancelled in June 2016; its creator wanted to go on alone, but the last look in the Wiki article (2019) found no news since (Wiki).')
sub('01-gameplay.md','in about 95 of 995 negative reviews (our count)','in 143 of 995 negative reviews (our count, with long scenes and loading)')
sub('01-gameplay.md','Still, about 40 of 997 positive reviews','Still, 45 of 997 positive reviews')
sub('01-gameplay.md','and some players were killed with full sanity (N973), others hardly saw it matter (one had low sanity for the first time after six hours, N846).','one player complains that the ghosts still come with sanity full or nearly full (N973), another had low sanity for the first time after six hours (N846).')
sub('05-story-and-characters.md','about 150 of 997 positive','182 of 997 positive')
sub('05-story-and-characters.md','about 70 of 995 negative','123 of 995 negative')
sub('06-sound-and-music.md','Roughly 120 of 997 positive reviews (an estimate from a sample) praise','98 of 997 positive reviews (our count) praise')
sub('06-sound-and-music.md','About 250 of the 997 positive reviews we read name','234 to 247 of the 997 positive reviews we read (depending on the word list) name')
sub('03-progression-and-economy.md','| First chapter | 2 to 4 hours |','| First chapter | about 3 hours for two players who do not say which chapter (N460, P761); longer if you begin with Dolores (next line) |')
sub('03-progression-and-economy.md','A story scene can take the last lighter which the next mask piece needs (N656).','A story scene can take the last lighter which the next mask piece needs; the player searched the whole house and found another only later, on a high shelf on the top floor (N656).')
sub('04-art-and-look.md','hurts the eyes of some players (N906, N908, N960)','hurts the eyes (N906) or gives headaches (N234); one finds solving riddles by flash tiresome (N960)')
sub('04-art-and-look.md','always; can only be removed with a mod (PCGW)','always on; no switch in the settings we saw, a mod takes them off (PCGW)')
sub('07-controls-and-interface.md','(N118, N351, N519, N604, TSA)','(N118, N351, N519, TSA)')
sub('07-controls-and-interface.md','The two sanity signs are often misunderstood: red without brain, brain without red (N410).','The two sanity signs can be misread: one player could not tell what red without brain or brain without red meant (N410).')
sub('07-controls-and-interface.md','grain only removable by mod','no switch for the grain in the settings we saw (a mod takes it off, PCGW)')
sub('10-similar-games.md','29 kinds of ghosts, each','30 kinds of ghosts (Wikipedia, September 2026), each')
open('/tmp/x','w').close()
for f,t in F.items(): open(G+f,'w',encoding='utf-8').write(t)
print(sorted(F)); print(M8,M9)
