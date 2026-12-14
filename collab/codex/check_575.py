"""Fourth Fourier energy of the actual two-coordinate sample."""
from collections import Counter
from itertools import product
from fractions import Fraction as F
from math import gcd,lcm,prod
from check_574 import samples,small_boxes


def difference(v):
    return v[0]+v[1]-v[2]-v[3]


def hit4(rows,u,r):
    A=Counter(((x+y)%u,(a+b)%r) for l,g,x,a in rows for h,d,y,b in rows)
    return sum(t*t for t in A.values())


def finite():
    cases=Counter()
    total=0
    for u,r,P,D in small_boxes():
        rows=list(samples(u,r,P,D))
        brute=0
        for vals in product(rows,repeat=4):
            l,g,a,b=zip(*vals)
            if difference(a)%u or difference(b)%r:
                continue
            R=difference([F(1,t) for t in l])
            d=[u-t*y for t,y in zip(l,g)]
            T=difference([F(y,v) for y,v in zip(g,d)])
            assert R.numerator%u==0 and T.numerator%r==0
            assert all(v!=u and (u-v)%h==0 for v,h in zip(d,g))
            if T==0:
                assert all(gcd(v,y)==1 for v,y in zip(d,g))
                assert lcm(*d)**2<=abs(prod(d))
                cases[0]+=1
            elif not R:
                assert lcm(*l)**2<=abs(prod(l))
                cases[1]+=1
            else:
                cases[2]+=1
            brute+=1
        assert hit4(rows,u,r)==brute
        total+=brute
    print('hits by rational identity, total',sorted(cases.items()),total)
    assert len(cases)==3


if __name__=='__main__':
    from check_296 import run_lean
    finite()
    run_lean(575,'AdditiveEnergyOfTheReciprocalSample')
