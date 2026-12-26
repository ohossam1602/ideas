p='../01-gameplay.md'
s=open(p,encoding='utf-8').read()
def r(a,b,c=1):
    global s
    n=s.count(a); assert n==c,(a,n); s=s.replace(a,b)
r('Cleaning alone gives 70 to 80%. Below about 75 to 80% you are fired and your office is emptied; from 95% the level counts as done; above 100% you become Employee of the Month (table with sources in 03).',
  'Cleaning alone gives 70 to 80%. Below 80% you are fired and your office is emptied (Wikipedia says 75%); from 95% the level counts as done; above 100% you become Employee of the Month (table with sources in 03).')
r('| Name chips of the dead (P.I.D.) | put them into the clocking machine: extra marks |','| Name chips of the dead (P.I.D.) | put them into the clocking machine: extra marks. One lies beside every body that is mostly whole (Steam guide 332986059) |')
r('- A tipped bucket with dirty water floods the clean floor with a new pool.','- A tipped bucket with dirty water floods the clean floor with a new pool.\n- Tricks: jump while you dip the mop and the bucket tips less often; the mop reaches far and sucks up dirt near the spot it touches, so a jump or a small box is enough for many ceilings (Japanese wiki).')
r('Up to about six body parts, or hundreds of casings. Overfull bins lose things on every bump. In the fire a bin can be tipped out and used again before it burns away.',
  'Up to about six body parts, or hundreds of casings. Overfull bins lose things on every bump. In the fire a bin can be tipped out and used again before it burns away. Good habits (Japanese wiki): leave a bin beside each machine for what it spits out, and let a dirty bucket carry small rubbish to the fire with it.')
r('On flesh it shrinks a big body to a lump that no longer drips, then burns it. It overheats','On flesh it shrinks limbs and heads, and even a whole body, to a lump that no longer stains anything, so lumps can simply be thrown; paper, guts, plants and glass splinters vanish; tins, buckets and bins only bend (Japanese wiki). It overheats')
r('seldom a lit bomb that must go into a water bucket (P467). Since 2019 at most five times in a row. There is no warning, and it can happen to the last bucket of the job. Players avoid the machine by tipping the same bin out in the fire several times (Japanese wiki).',
  'in the Santa level, seldom, also a lit bundle of dynamite that must go into a water bucket (Japanese wiki; one player tells it of the machines in general, P467). Since 2019 at most five times in a row. There is no warning, and it can happen to the last bucket of the job. Players avoid the machine by tipping the same bin out in the fire several times (Japanese wiki). In the speed mode the machines give no body parts at all (patch v0.34) and the vending machine prints no adverts (v0.36).')
open(p,'w',encoding='utf-8',newline='\n').write(s)
