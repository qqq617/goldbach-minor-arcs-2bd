"""One-dimensional exact coverage of a right divisor for four or five slots."""
from fractions import Fraction as Q
from itertools import combinations
from collections import Counter
from check_444 import L,K,DEN,sample,direct,passed,covers

B=Q('.0002')
C=Q('.0005')
A=Q('.9998')
P=Q('.25')


def join(windows,start,end):
    """Return the right end reached from start and one chain of closed intervals."""
    edge=start
    chain=[]
    for lo,hi,*tag in sorted(windows):
        if lo>edge or edge>=end:
            break
        if hi>edge:
            edge=hi
            chain.append((lo,hi,*tag))
    return min(edge,end),chain


def complete(xs,p,e):
    windows=[]
    for i,s in enumerate(xs):
        for r in (0,e):
            t=s+r
            if t>Q('.30'):
                continue
            z=max(0,Q('.5')-2*t)
            lo=4*t+e+2*p+z-(1+A)
            hi=min(t-e-B,A-3*t-e-z)
            windows.append((lo,hi,i,r))
    edge,_=join(windows,Q('.07'),p/3)
    return edge-C


def mark(s,q):
    """Full 417 inequality solved for f, including markers above .279."""
    h=2*q-1
    b=A-q-3*s/2
    return min((A+s-2*q)/3,(4*(K-q)-2*s)/5,b,
               (134*b-10*s+27*h)/107,(134*b-20*s+67*h)/67)


def rights(n,r,q):
    """Allow the logarithm of s_0 to vary and hold r_0 fixed."""
    v=n+r
    if n+q>A:
        return
    lo=q+L-v
    hi=min(A-2*v,(1+A-2*v-q)/2)
    if v+q<=Q('.995'):
        yield lo,min(hi,P),'398'
    z=1+A-v-q-Q(7,96)
    yield lo,min(hi,z/4,(3*z-1)/8),'307'
    yield max(lo,2-2*v-2*q),min(hi,3*(q-v)/2,(1+A-v-q)/4,
              (Q('1.4998')-v-q)/2,17*A/62,17*(A-2*P)/28),'389'


def options(xs,p,e):
    """The variable in a forward window is log_A D, in a reflected one log_A V."""
    q=p+e
    labels=range(len(xs))
    for size in (1,2,3):
        for ii in combinations(labels,size):
            n=sum(xs[h] for h in ii)
            for i in ii:
                u=mark(xs[i],q)
                for g in (0,e):
                    yield n-g-u,n-g-L,('417',ii,i,g)
            if size>=3:
                continue
            for r,g in ((0,0),(0,e),(e,0)):
                for lo,hi,name in rights(n,r,q):
                    yield lo-g,hi-g,(name,ii,r,g)


def windows(xs,p,e):
    for lo,hi,key in options(xs,p,e):
        if hi<lo:
            continue
        yield lo,hi,'D',key
        yield p-hi,p-lo,'V',key


def gap(xs,p,e,detail=False):
    limits=complete(xs,p,e),p/2
    both=list(windows(xs,p,e))
    lo,hi=limits
    gaps=[]
    if detail:
        edge,chain=join(both,lo,hi)
        print('reach',lo,edge,'out of',hi)
        for row in chain:
            print(*row)
    for u,v,*_ in sorted(both):
        if v<=lo:
            continue
        if lo>=hi:
            break
        if u>lo:
            gaps.append((lo,min(hi,u)))
        lo=v
    if lo<hi:
        gaps.append((lo,hi))
    return gaps


def reduced(seed):
    for v in sample(seed,5000):
        if direct(v) or passed(v):
            continue
        pt=tuple(Q(k,DEN) for k in v)
        if not covers(pt):
            yield pt


def compare():
    from random import Random
    rng=Random(445)
    freq=Counter()
    for _ in range(6000):
        q=Q(rng.randrange(52900,56251),100000)
        s=Q(rng.randrange(13938,38000),100000)
        z=mark(s,q)
        f=z+Q(rng.choice((-1,0,1)),10000000)
        h=2*q+f-1
        assert (f<=z)==(3*f+2*q-s<=A and q+5*f/4+s/2<=A-P and
                q+f+3*s/2+max(0,(10*s-27*h)/134,(20*s-67*h)/134)<=A)
        n=Q(rng.randrange(24000,43500),100000)
        r=Q(rng.choice((0,0,rng.randrange(4000,6251))),100000)
        b=n+r
        for lo,hi,key in rights(n,r,q):
            for g in (lo,hi,lo-Q(1,10**7),hi+Q(1,10**7)):
                f=b+g-q
                h=b+g+q-1
                ok=(f>=L and n+q<=A and 2*b+g<=A and 2*b+q+2*g<=1+A)
                if key=='307':
                    ok=ok and b+q+4*g+Q(7,96)+Q(4,3)*max(0,P-g)<=1+A
                if key=='398':
                    ok=ok and b+q<=Q('.995') and g<=P
                if key=='389':
                    ok=ok and 3*f<=g<=2*h and b+q+4*g+2*max(0,P-g)+max(0,11*g/17-h)<=1+A
                assert ok==(lo<=g<=hi)
                freq[key]+=1
    print('boundary checks',dict(freq))


def finite():
    compare()
    for a in ((1500,2600,2900,3000,5000,625),
              (1500,1500,1500,2600,2900,5000,625),
              (1560,2670,2870,2900,5000,625),
              (1550,2500,2950,3000,5000,625)):
        *xs,p,e=[Q(k,10000) for k in a]
        gaps=gap(xs,p,e)
        if a[0]==1500:
            assert gaps==[(Q(5923,30000),Q(4003,20000))]
        if a[0]==1560:
            assert gaps==[(Q(4087,20000),Q(4203,20000))]
        print('test',a,gaps)
    for seed in (31,47):
        seen=Counter()
        for *xs,p,e in reduced(seed):
            seen['prior']+=1
            old=bool(gap(xs,p,e))
            seen['covered']+=not old
            seen['long remaining']+=old and xs[3]>=Q('.3746')
        print(seed,dict(seen))
        assert tuple(seen.values())=={31:(40,18,8),47:(41,14,5)}[seed]


if __name__=='__main__':
    from check_296 import run_lean
    finite()
    run_lean(445,'RightIntervalUnion')
