"""Continuous projection of the enlarged dilation window onto a divisor."""
from itertools import combinations
from fractions import Fraction as Q
from check_470 import goal,lam,coverage,new_lines,solve
from check_445 import gap,join,complete,windows


def poly(s,q,l=lam,m=-goal):
    h=2*q-1
    # Affine lower and upper bounds on alpha as functions of f.
    down=[(m,0),(h-s+m,3),(8*h-4*q+1-2*s+4*m,13),
          (4*q+2*s-3+4*m,5)]
    up=[(-m/2,Q(1,2)),((l-m)/3,0),(Q(2,3)-q-m,-1),
        (q-2*h-m,-2),((s-m)/8,0),((h-m)/4,Q(1,4)),(h-7*s/25-m,1),
        ((9*(s-h)-16*m)/23,-Q(9,23)),(Q(2,3)*(h-s/4-m),0)]
    lo=Q(0)
    hi=min(l-m,1-m-q-3*s/2)
    for b,d in down:
        for c,r in up:
            if d>r:
                hi=min(hi,(c-b)/(d-r))
            if d<r:
                lo=max(lo,(c-b)/(d-r))
            if d==r and b>c:
                return None
    if lo<=hi:
        return lo,hi


def added(xs,p,e,m=-goal):
    q=p+e
    for size in (2,3):
        for ii in combinations(range(len(xs)),size):
            n=sum(xs[i] for i in ii)
            for j in ii:
                if xs[j]>Q('.43'):continue
                bounds=poly(xs[j],q,m=m)
                if not bounds:continue
                lo,hi=bounds
                for r in (0,e):
                    tag=('471',ii,j,r)
                    yield n-r-hi,n-r-lo,'D',tag
                    yield p-n+r+lo,p-n+r+hi,'V',tag


def complement(xs,p,e,m=-goal):
    start,end=complete(xs,p,e),p/2
    extra=list(added(xs,p,e,m))
    res=[]
    for l,r,*_ in sorted(list(windows(xs,p,e))+extra):
        if r<=start or start>=end:continue
        if l>start:res.append((start,min(l,end)))
        start=r
    if start<end:res.append((start,end))
    return res


def data():
    for label,pt,gg,t,lo,hi,keys,tag in coverage():
        if t<=goal:continue
        *xs,p,e=pt
        yield label,pt,gg,complement(xs,p,e)


def basic(s,q,f):
    return list((u,v,k) for u,v,k in new_lines(s,Q(0),q,f) if k!='t')


def box():
    from itertools import product
    from check_445 import mark
    costs={}
    count=0
    for raw in product((1490,1510),(2590,2610),(2950,3090),
                       (4990,5000),(615,625)):
        x,y,w,p,e=(Q(v,10000) for v in raw)
        q=p+e
        assert complete([x,y],p,e)>=Q('.1538')
        for d in (Q('.1538'),Q('.195')):
            assert Q('.00015')<=y-d-e<=mark(y,q)
        top=1-x-5*y/2+goal
        assert Q('.195')<top<Q('.21')
        for d in (Q('.195'),top):
            f=x+y+d-q
            for u,r,name in basic(y,q,f):
                val=u+r*Q('.018')
                costs[name]=max(costs.get(name,val),val)
                assert val<=goal,(raw,d,name,val)
        for d in (p-w+Q('.00015'),p/2):
            assert w+e+d-q>=Q('.00015') and 2*(w+e)+d<=Q('.9998') and w+e+q<=Q('.995')
        gg=complement((x,y,1-x-y-w,w),p,e)
        assert all(top<=l<r<=p-w+Q('.00015') for l,r in gg)
        count+=1
    print('box vertices',count,'maxima',[(k,round(float(v),7)) for k,v in costs.items()])


def finite():
    from random import Random
    rng=Random(472)
    n=hits=0
    for _ in range(1500):
        s=Q(rng.randint(13938,43000),100000)
        q=Q(rng.randint(52900,56250),100000)
        it=poly(s,q)
        tests=[Q(rng.randint(-100,12000),100000)]
        if it:
            hi=Q(1,10**9)
            tests.extend((it[0]-hi,it[0],it[1],it[1]+hi))
            hits+=1
        for f in tests:
            rows=basic(s,q,f)
            assert bool(it and it[0]<=f<=it[1])==(solve(rows)[0]<=goal)
            n+=1
    print('bands',hits,'checks',n)
    box()
    rows=list(data())
    assert len(rows)==23 and all(g==r for _,_,g,r in rows)
    print('unchanged diagnostics',len(rows))
    p,e=Q('.5'),Q('.0625')
    for i,pt in enumerate(((150,260,290,300),(150,150,150,260,290),
                           (156,267,287,290),(150,260,289,301))):
        xs=tuple(Q(v,1000) for v in pt)
        gg=gap(xs,p,e)
        z=complement(xs,p,e)
        assert z==[[(Q('.1999'),Q('.20015'))],[(Q('.1999'),Q('.20015'))],
                   [(Q('.20435'),Q('.21015'))],[]][i]
        assert gg
        print(pt,gg,'->',z)


if __name__=='__main__':
    from check_296 import run_lean
    finite()
    run_lean(472,'LongDivisorBand')
