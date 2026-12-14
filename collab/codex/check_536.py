"""Primitive integral slopes in a sublattice of non-squarefree index."""
from math import gcd
from itertools import product


def finite():
    rows=nonplane=excluded=0
    for A,d,n in product((45,60,96,119,128,450,385,1024),(3,5,7,11),range(-20,20)):
        if gcd(d,n*A)>1:
            continue
        a=-A*pow(n,-1,d)%d
        b=(A+a*n)//d
        for k in range(-31,32):
            c=A//gcd(A,d*k-n)
            x=c*k
            i=(b*c-a*x)//A
            g=(d*x-n*c)//A
            assert (i*d+g*a,i*n+g*b)==(c,x)
            assert gcd(i,g)==1 and g!=0
            assert c*(d*abs(k)+abs(n))>=A
            nonplane+=c>1
            for t in range(1,5):
                y,z=t*c,t*x
                assert gcd((b*y-a*z)//A,(d*z-n*y)//A)==t
            if c>1:
                assert (d*(c-1)*k-n*(c-1))%A
                excluded+=1
            rows+=1
    print('integral directions, non-plane, excluded predecessors',rows,nonplane,excluded)
    assert 0<nonplane<rows and excluded
    n=0
    for s,f,h in product((299890,300185),(27340,27835),(152240,152735)):
        assert 2*s<=600370 and f+s+2*h<=633490
        assert 2*s+2*h-2*(s-f)<=361140 and 3*s>=899670
        n+=1
    print('corners',n)


if __name__=='__main__':
    from check_296 import run_lean
    finite()
    run_lean(536,'IntegralSlopesInAnIndexLattice')
