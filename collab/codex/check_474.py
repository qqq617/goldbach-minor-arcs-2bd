"""Exact interval test on an ordered pair of prime slots."""
from fractions import Fraction as Q
from itertools import permutations,product
from check_473 import theta
from check_472 import data

m=Q(1,10000)


def interval(n,s,q,eps=m):
    f=n-q
    h=n+q-1
    if not (Q('.27')<=s<=Q('.31') and Q('.54')<=q<=Q('.5625')
            and 0<f<=Q('.045') and 2*s/5<=h<=3*s/5):
        return None
    lo=max(eps,2*n+3*s-2+eps)
    hi=min(f-eps,(2*s/5-eps)/7,(2*q-1-s/4-eps)/(Q(13,4)+theta))
    if lo<=hi:return lo,hi


def slots(pt,eps=m):
    *xs,p,e=pt
    for i,j in permutations(range(len(xs)),2):
        n=xs[i]+xs[j]
        it=interval(n,xs[i],p+e,eps)
        if it:yield i,j,*it


def old(n,s,q,a):
    f=n-q
    h=n+q-1
    return theta*(a+h)+(1-theta)*((Q(17,4)+theta)*a+s/4-h)+(1-3*theta)*(f-a)


def advance():
    for label,pt,g,r in data():
        yield label,pt,r,list(slots(pt))


def finite():
    hits={}
    rest=[]
    for label,pt,r,rows in advance():
        if rows:
            hits[label]=len(rows)
            print(label,rows)
            i,j,L,H=rows[0]
            assert (i,j)==(2,3)
            assert L<=Q({ '47.15':'.003', '47.16':'.009'}[label])<=H
            if label=='47.16':
                b=old(pt[i]+pt[j],pt[i],sum(pt[-2:]),L)
                assert b>Q('.0016')
                print('old cost at L',b)
        else:rest.append(label)
    assert hits=={'47.15':2,'47.16':1} and len(rest)==21
    print('remaining',len(rest))
    tested=accepted=0
    for n,s,q in product(range(57690,57711),range(28670,28721,2),range(56180,56251,2)):
        n,s,q=[Q(x,100000) for x in (n,s,q)]
        res=interval(n,s,q)
        assert bool(res)==(n+3*s+q<=2-2*m)
        if res:
            assert res[0]==2*n+3*s-2+m
            accepted+=1
        tested+=1
    print('continuous window',accepted,'/',tested)
    for raw in ((150,260,290,300),(156,267,287,290),(156,267,2867,2903)):
        pt=[Q(t,10000 if t>999 else 1000) for t in raw]+[Q(1,2),Q(1,16)]
        assert sum(pt[:4])==1
        assert bool(list(slots(pt)))==(raw[-1]==2903)
        n,s,q=sum(pt[2:4]),pt[2],sum(pt[-2:])
        print(raw,'floor',(n+3*s+q-2)/2,'choices',list(slots(pt)))
        if raw[0]==156 and raw[-1]==290:assert (n+3*s+q-2)/2==Q(1,4000)


if __name__=='__main__':
    from check_296 import run_lean
    finite()
    run_lean(474,'ExactResidueWindow')
