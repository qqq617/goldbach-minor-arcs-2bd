from fractions import Fraction as Q
from itertools import combinations, product
import sys
from pathlib import Path
sys.path.insert(0,sys.argv[1])
from check_445 import windows,join
from check_463 import samples

radius=Q('.0001')
eps=Q('.00001')

def extra(xs,p,e):
    q=p+e
    for size in (1,2,3):
        for ii in combinations(range(4),size):
            n=sum(xs[i] for i in ii)
            lo=q-n+eps
            hi=min(2-2*n-2*q-eps,1-q-n/3-eps/3)
            for g,k in ((0,0),(e,1)):
                yield lo-g,hi-g,'D',('528',ii,k)
                yield p-hi+g,p-lo+g,'V',('528',ii,k)
            # The other Dot's transfer: q>1/2 and f>0 imply h>0;
            # n<pi is f<v. Other two scale guards are explicit below.
            if n<p:
                lo=p-n+eps
                hi=min(2-2*n-2*e-2*q-eps,
                       1-q-(n+e)/3-eps/3,
                       p-n+Q('.1336')-eps,Q(2,3)-n-e-eps)
                yield lo,hi,'D',('transfer',ii,0)
                yield p-hi,p-lo,'V',('transfer',ii,0)

def box(a,rad):
    corners=[tuple(t+s*rad for t,s in zip(a,bits)) for bits in product((-1,1),repeat=6)]
    # Bound the complete screening reach by one slot/placement spanning [0.07, pi/3].
    split=[]
    for i,k in product(range(4),range(2)):
        m=[]
        for *xs,p,e in corners:
            t=xs[i]+k*e
            z=max(0,Q('.5')-2*t)
            m.append((t,4*t+e+2*p+z-Q('1.9998'),min(t-e-Q('.0002'),Q('.9998')-3*t-e-z)-p/3))
        if max(t for t,_,_ in m)<=Q('.30') and max(l for _,l,_ in m)<Q('.07') and min(h for _,_,h in m)>0:
            split.append((i,k))
    if not split: return None
    starts=min(v[4]/3 for v in corners)-Q('.0005'); ends=max(v[4]/2 for v in corners)
    allrows=[]
    for *xs,p,e in corners:
        # options from 445 do not have consistent labels for g,r as e varies; normalize them.
        row={}
        for l,h,w,key in list(windows(xs,p,e))+list(extra(xs,p,e)):
            if key[0]=='417':
                nm,ii,i,g=key; key=nm,ii,i,bool(g)
            elif key[0] not in ('528','transfer'):
                nm,ii,r,g=key; key=nm,ii,bool(r),bool(g)
            row[w,key]=(l,h)
        allrows.append(row)
    keys=set.intersection(*(set(r) for r in allrows))
    robust=[]
    for k in keys:
        lo=max(r[k][0] for r in allrows); hi=min(r[k][1] for r in allrows)
        if lo<=hi: robust.append((lo,hi,*k))
    edge,chain=join(robust,starts,ends)
    gaps=[]
    right=starts
    for low,high,*_ in sorted(robust):
        if high<=right:continue
        if right>=ends:break
        if low>right:gaps.append((right,min(low,ends)))
        right=high
    if right<ends:gaps.append((right,ends))
    return split, starts,edge,ends,chain,gaps
for name,a,_ in samples():
    if name not in ('31.06','31.18','47.20'): continue
    for rad in (radius,Q('.00001'),Q(0)):
        out=box(a,rad)
        if not out:
            print(name,float(rad),'no split');continue
        split,l,edge,h,c,gaps=out
        print(name,float(rad), 'split',split, 'start/end/reach', *map(float,(l,h,edge)), 'covered',edge==h)
        print("gaps",[(float(lo),float(hi)) for lo,hi in gaps])
