import re
ids=lambda f,k:[x for i in range(1,k) for x in re.findall(r'^\[([NP]\d+) ',open(f'/home/claude/gmwork/games/099-the-witness/_work/tmp/{f}{i}.txt').read(),re.M)]
N='''6 rep story phone
8 rules
24 story pret end
38 story end
44 rep story pret music
53 rep story rules pret price
83 rep story
84 rep story end price dist phone
85 story end slow spot
89 rep story rules
90 rep pret slow price dist
92 rules slow
113 rules sense spot
133 rules sick
137 story rules pret music
140 rep rules
147 rep slow
156 rep story
165 dist sick price
176 rep slow phone
181 rules pret story
182 rules story end sick rep chal
184 story
203 rep price
205 rep rules
209 phone
218 rep end price
222 slow rules pret sense end spot
236 rules pret price story
255 rules
258 rep story end price
276 rep
318 rep story pret dist
324 rep rules
338 story
347 rep phone
367
372 rep
383 rep story rules
390 story pret end dist spot rules
391 dist end sense
393 pret end story sense
398 pret sense story end
413 rep pret price
414 slow rules
430 pret price
432 pret story end
436 rules sick
453 rep story end
473 rep end sense spot
474 sick
481 pret price
486 rep story phone price
502 rules sick redo pret
516 rep slow
532 rules price
542 rep phone
544 rep
548 story
552 spot
572 rep story
581 rep story rules end
603 rep chal
610 price
614 rep story pret end
621 rules
628 end price story
633 slow
639 spot
648 slow sense wait
677 maker
694 pret phone slow
699 rep rules story
701 rep rules story music lost
718 story
733 slow
734 rules sense chal
740 story pret slow end wait sense
747 rep slow rules
766 sick dist music
779 sick
794
808 rep
811 rules lost
812 slow redo end
840 rules pret maker
843 rules slow
871 rules pret wait spot
883 story
922 rep chal sick
924 story pret end
939 story
944 sick
961 rep story lost
962 pret maker
974 sense sick dist slow pret spot
986 pret
991 lost
996 dist sick
998 sick slow'''
P='''12 free
39 beauty learn line pride
49 learn beauty thought
57 thought pride
58 secret line free
75
95 learn pride thought
99 beauty learn secret line
109 secret thought learn
121 beauty stay learn line
122 beauty line
128 learn free thought pride
130 secret
135
148 beauty free pride secret
150 beauty secret
155 beauty secret free
179
182 line secret free
186 secret
191 thought learn
206
213 learn pride
217
222
232 learn pride beauty secret together forget
236 beauty
240 secret
264 learn line
295 beauty secret learn free together thought calm
304 thought line
319 beauty free
327 beauty learn
345 beauty pride secret
346 pride
363 beauty learn line secret stay calm thought free pride
371 secret calm together
380 beauty line free secret thought
382
387 beauty learn calm
396 learn thought free
409 learn pride thought free
414
416 beauty calm free secret
419 beauty learn stay pride
420 pride
425 beauty learn
454 beauty learn
455
488
512 beauty line
514 line beauty pride stay
536 beauty learn secret stay
548 learn free secret
559 beauty secret thought
575 beauty thought calm
600
615 thought
623 secret beauty
656 learn free secret thought
670 line thought
671 beauty secret
695 beauty line secret
705
712 thought free
736 learn line
738 learn
739 beauty
757 learn
766 beauty learn secret
783 thought secret
790 beauty
798 secret
807 secret
818 line
832 stay thought
834
843
845 beauty learn free calm together secret
853 beauty learn secret thought line
867 learn
875 learn beauty
878 learn stay
879
885
896 beauty thought
901 beauty secret calm
902 learn beauty free secret thought stay
911 beauty calm free line
917 stay secret thought
922 learn stay
928 free
932 beauty secret line calm thought
945 beauty calm stay
946
947 beauty calm thought
954
964 learn secret thought beauty calm
984 learn line stay
991'''
for L,T,k in(('N',N,6),('P',P,8)):
    d={};a=[]
    for l in T.split('\n'):
        w=l.split();a.append(L+w[0])
        for t in w[1:]:d.setdefault(t,[]).append(L+w[0])
    s=ids('wn' if L=='N' else 'wp',k)
    print(L,len(a),len(s),set(a)^set(s))
    for t,v in sorted(d.items(),key=lambda x:-len(x[1])):print(t,len(v),' '.join(v))
