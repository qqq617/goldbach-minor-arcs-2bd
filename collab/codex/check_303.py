"""Exact endpoints of (2)--(6) in note 303."""
from fractions import Fraction as Q
from itertools import product
from check_296 import run_lean


def spectral(n,s,q,r=Q(0)):
    h = n+q+r-1
    raw = n+r+3*s/2-1+max(Q(0),Q(1,4)+(n-q+r)/4-s)
    b = (10*s-27*h+40*max(Q(0),s/4-h))/67
    return raw+max(Q(0),min(2*h/3,b))/2


def check():
    x=Q(".173")
    p=Q(111,256)
    q=1-Q(7,192)-3*x
    h=x+p+q-1
    k=4*x+2*p-1
    e=-2+2*q+6*x
    low=e+7*k/32-h,e+Q(7,96)+7*(k-2*x)/32-h
    assert low[0] <= -Q(".0017") and low[1] <= -Q(".0044")
    print("two low-frequency costs:",*[str(u) for u in low])
    def bounds(q):
        t=(4+Q(7,96)+2*q+Q(".0003"))/18
        h=2*t+q-1
        base=7*t/2-1
        return base+h/3,base,base+(10*t-27*h)/134,base+(20*t-67*h)/134
    qs=tuple(map(Q,(".489",".525")))
    vals=[bounds(qs[0])[0]]+[max(bounds(q)[i] for q in qs) for i in range(1,4)]
    assert max(vals)<-Q(1,1000)
    print("four affine bounds:",*[str(u) for u in vals])
    count=0
    for i,j,k in product(range(91),range(12),range(12)):
        q=Q(".435")+Q(i,1000)
        t=max(1-Q(".173"),(4+Q(7,96)+2*q+Q(".0003"))/6)/3
        n=2*t-Q(j,500)
        s=n/2-Q(k,250)
        if n+q<1:
            continue
        assert spectral(n,s,q)<=-Q(1,1000)
        count+=1
    print("further rational samples:",count)


if __name__ == "__main__":
    check()
    run_lean(303,"ShortPrimeMiddlePair")
