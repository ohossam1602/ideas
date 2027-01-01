import sys,re
t=sys.argv[1]; y=set(open('yes_%s.txt'%t).read().split())
L=[l for l in open('h-%s.txt'%t) if l.strip()]
h={l.split()[0] for l in L}
R=[l for l in L if l.split()[0] not in y]
print(len(h),len(y),len(R),'in yes, not hit:',sorted(y-h,key=int)); print(''.join(R))
