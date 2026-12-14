"""Multiplicity after enlarging to small nonzero line coordinates m."""
from collections import defaultdict
from itertools import product
from math import gcd


def finite():
    tests=shared=repeats=small=0
    for A in (15015, 32768, 60120):
        seen=defaultdict(set)
        labels=set()
        for d,r,l,n in product((11,13,17,19),(23,29,31),(3,4,5,6),range(-40,41)):
            if gcd(A,r*d)>1 or (A+l*r*n)%d:
                continue
            b=(A+l*r*n)//d
            for m,g in product((-3,-2,-1,1,2,3),(-4,-3,-2,-1,1,2,3,4)):
                u=m*d+g*l
                c,x=r*u,m*r*n+g*b
                k=gcd(c,x)
                assert c and x%r and u-m*d==l*g
                assert (A*m)%k==0 and (A*g)%k==0 and u%k==0
                assert (d*x-c*n)//A==g
                if 2*19*40*k<A:
                    seen[c,x].add((d,n))
                    assert len(seen[c,x])==1
                    short=(c,x,r,m)
                    assert short not in labels
                    labels.add(short)
                    small+=1
                shared+=k>1
                repeats+=(k>1 and A%k!=0)
                tests+=1
    print('pairs, nonunit gcd, gcd not dividing A, small cases',tests,shared,repeats,small)
    assert repeats and small
    for s,f,h in product((299890,300185),(27340,27835),(152240,152735)):
        assert 4295<=2*h-s<=5580
        assert 3*s-2*f>=844000 and 2*f+s-2*h>=49100
    print('scale corners',8)


if __name__=='__main__':
    from check_296 import run_lean
    finite()
    run_lean(542,'TheCountAfterAddingTheGaussianWeights')
