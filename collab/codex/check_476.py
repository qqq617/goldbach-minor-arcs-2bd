"""Linear window obtained by preserving the second right factor."""
from fractions import Fraction as Q
from itertools import combinations,product
from check_474 import advance
m=Q('.00015')
from check_472 import complete,windows,added


def branches(n,q):
    # Admissible exponents of S.
    if n+q>1-m:return
    lo=max(q-n+m,(1-n-q+m)*25/18)
    hi=min(q-n+Q('.1336')-m,Q(2,3)-n-m)
    for i,j in product(range(2),repeat=2):
        hi=min(hi,(2-n-q-Q(i,2)+j*(1-2*n)-m)/(6-3*i+j))
    if lo<=hi: return lo,hi


def ex(n,s,q):
    h=n+s+q-1
    f=n+s-q
    return [m-f,f+m-Q('.1336'),n+s+m-Q(2,3),7*s/25-h+m,n+q-1+m,
            n+6*s+q-2+max(0,Q(1,2)-3*s)+max(0,2*n+s-1)+m]


def insert(xs,p,e):
    for i in (1,2,3):
        for idx in combinations(range(len(xs)),i):
            n=sum(xs[j] for j in idx)
            bounds=branches(n,p+e)
            if not bounds:continue
            lo,hi=bounds
            for shift in (0,e):
                tag=('475',idx,shift)
                yield lo-shift,hi-shift,'D',tag
                yield p-hi+shift,p-lo+shift,'V',tag


def new_gap(xs,p,e):
    start,end=complete(xs,p,e),p/2
    extra=list(added(xs,p,e))+list(insert(xs,p,e))
    res=[]
    for l,r,*_ in sorted(list(windows(xs,p,e))+extra):
        if r<=start or start>=end:continue
        if l>start:res.append((start,min(l,end)))
        start=r
    if start<end:res.append((start,end))
    return res


def step():
    for label,pt,r,rows in advance():
        if rows: continue
        *xs,p,e=pt
        yield label,pt,r,new_gap(xs,p,e)


def finite():
    from random import Random
    rng=Random(476)
    accepted=count=0
    for _ in range(2000):
        n=Q(rng.randint(35000,47500),100000)
        q=Q(rng.randint(52900,56250),100000)
        band=branches(n,q)
        pts=[Q(rng.randint(8000,25500),100000)]
        if band:
            l,r=band
            v=Q(1,10**9)
            pts.extend((l-v,l,r,r+v))
            accepted+=1
        for s in pts:
            assert bool(band and band[0]<=s<=band[1])==(max(ex(n,s,q))<=0)
            count+=1
    print('nonempty',accepted,'comparisons',count)
    for n,s,q in product([435,436],[130,150],[5615,5625]):
        n,s,q=Q(n,1000),Q(s,1000),Q(q,10000)
        costs=ex(n,s,q)
        assert max(costs)<=0 and costs[-1]-m<=Q('-.0295')
        assert 2*n+s>=1
    rows=list(step())
    assert len(rows)==21
    print('changed at matched margin',[(l,r,z) for l,pt,r,z in rows if r!=z])
    for idx,(n,s) in enumerate(((410,200),(423,207))):
        n,s,q=Q(n,1000),Q(s,1000),Q(9,16)
        ratio=(ex(n,s,q)[-1]-m)/2
        assert ratio==[Q('.09625'),Q('.14025')][idx]
        print('test',idx+1,'diagonal',n+q-1,'off',ratio)


if __name__=='__main__':
    from check_296 import run_lean
    finite()
    run_lean(476,'ShortRightCriterion')
