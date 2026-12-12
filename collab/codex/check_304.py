"""Rational regression cases for 304. Lean checks the continuous bounds separately."""
from collections import Counter
from itertools import combinations_with_replacement, product
from fractions import Fraction as Q
from check_296 import run_lean
from check_298 import inequalities
from check_303 import spectral

lo = Q(".1336")


def aux(n,s,q):
    h = n+q-1
    f = n-q
    th = Q(7,64)
    r = Q(".0001")
    assert n <= Q(".6") and 2*n-s <= 1
    assert q-s-r >= Q(".2")
    assert f-s <= -Q(".00039") and f+h/2-s <= -Q(".00019")
    assert h-s <= -Q(".0005")
    assert th-1+(n+q)/2+3*(s+r)/2 <= -Q(".010")
    assert th-Q(1,2)+3*(s+r)/2+th*(h+s+r) <= -Q(".006")


def four(x,y,z,w,b,e):
    q=b+e
    outer=x+w >= y+z
    n,s=(x+w,x) if outer else (y+z,y)
    m,t=(y+z,y) if outer else (x+w,x)
    if n==b:
        return "302"
    if n >= q+Q(".0005"):
        if s <= (Q(".23") if outer else Q(".219")):
            aux(n,s,q)
            return "aux"
        if outer:
            assert max(inequalities(n,q,Q(0),s))<-Q(".03")
            return "outer-full"
        if x <= Q(".173") and 2*q+6*x+Q(7,96)<=2-Q(".0003"):
            return "303-mark"
        assert 3*n-q-s-1 <= -Q(".009")
        if n+q>=1:
            assert spectral(n,s,q)<=-Q(".001")
        return "303-pair"
    if m>=b+Q(".00001"):
        assert max(inequalities(m,b,e,t+e if t<=Q(".192") else t))<=-Q(".0005")
        return "298-lower"
    if s>Q(".2583"):
        assert spectral(n,s,q,e)<=-Q(".014")
        return "303-split"
    if s>=Q(".153") or n<=Q(".521"):
        assert max(inequalities(n,b,e,s+e if s<=Q(".206") else s,True))<=-Q(".00007")
        return "304-upper"
    assert outer and w>=Q(".368") and w<=Q(".3919")
    return "304-long"


def check():
    counts=Counter()
    def profiles():
        for i,j,k in combinations_with_replacement(range(14,36,2),3):
            l=100-i-j-k
            if k<=l<=j+k:
                yield tuple(Q(t,100) for t in (i,j,k,l))
        for a in ((".15",".222",".253",".375"),(".2",".260",".262",".278"),
                  (".152",".22",".256",".372"),(".148",".240",".236",".376"),
                  (".153",".24",".235",".372"),(".1465",".2845",".2845",".2845"),
                  (".1582",".2806",".2806",".2806")):
            yield tuple(sorted(map(Q,a)))
    right = ((b,min(q-b,Q(1,16)))
             for b,q in product(map(Q,(".43359375",".45",".463",".47",".475",".48",".49",".5")),
                                map(Q,(".445",".465",".489",".51",".524",".525"))) if q>=b)
    for row,(b,e) in product(profiles(),right):
        assert sum(row)==1 and min(row)>=lo
        counts[four(*row,b,e)]+=1
    assert len(counts)==9,counts
    print("four slots:",sum(counts.values()),dict(counts))
    corr=Counter()
    for i,j,k,l in combinations_with_replacement(range(14,28),4):
        t=100-i-j-k-l
        if t<l or i+t>47:
            continue
        a,b,c,d,e=(Q(v,100) for v in (i,j,k,l,t))
        if b+e<=Q(".4995"):
            m,s=max(b+e,c+d),a
            n=1-m
            case=1 if b+e>=c+d else 2
        else:
            m,s=a+e,b
            n=1-m
            case=3
        assert m<=Q(".4995") and Q(".50049")<=n<=Q(".6") and 2*n-s<=1 and 3*s<=n
        aux(n,s,Q(111,256))
        corr[case]+=1
    assert len(corr)==3
    print("five slots:",sum(corr.values()),dict(corr))


if __name__ == "__main__":
    check()
    run_lean(304,"LowerHalfProducts","ShortPrimeMiddlePair","FourSlotProducts")
