#!/usr/bin/env python3
"""Double-anchor integer phase, exact three unit factors, full-aperture corners."""
from fractions import Fraction as F
from itertools import product
from math import gcd
def main():
    nc=ni=0
    for r,s,d in ((13,17,3),(19,23,5),(29,31,7)):
        q=r*s
        for B in range(-115,116):
            if B==0:continue
            assert sum((-1)**(i+j+k)*(B%(r**i*s**j*d**k)==0)
                       for i,j,k in product((0,1),repeat=3))==int(gcd(B,q*d)==1)
            ni+=1
            if gcd(q,B)!=1:continue
            for j0 in range(-9,10):
                assert (q*j0*pow(q,-1,abs(d*B))-j0)%abs(d*B)==0
                nc+=1
    tt=((".29989",".300185"),(".28995",".29005"),(".5624",".5625"),(".2899",".2903"),
        ("0",".0085"),("0",".0054"),("0",".00275"))
    xmax=dmax=-1
    for s,n,q,B,h,b,g in product(*(tuple(map(F,row)) for row in tt)):
        D2=b+s-B-h
        assert -D2<=F('.0090')
        k=n+s+q-1
        xmax=max(xmax,k+b-B-h)
        dmax=max(dmax,D2+2*s+n-g)
    assert xmax==F('-.131765')
    assert dmax==F('.906105')
    print('integer clock, unit IE',nc,ni)
    print('c aperture and full a aperture',xmax,dmax)
if __name__=='__main__': main()
