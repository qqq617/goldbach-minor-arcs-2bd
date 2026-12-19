#!/usr/bin/env python3
"""Reduced affine composite conductor support/corners, independent exact checks."""
from itertools import product
from fractions import Fraction as F
from math import gcd
def dlist(n):return [r for r in range(1,n+1) if n%r==0]
def main():
    ns=ne=nm=0
    P=23*29*31; r0=37
    for d,i,j,c in product((8,9,12,16,18,25),(0,1),range(-4,5),range(-5,6)):
        if not c or gcd(c,P)!=1:continue
        for eta in dlist(d):
            sig=r0**i*eta
            a=sig*j*c
            assert F(a,sig*P)==F(j*c,P)
            assert (a*pow(sig*c,-1,P)-j)%P==0; ns+=1
        for v,t in product(range(-8,9),range(-6,7)):
            if not (v and t):continue
            for f,r in product(dlist(d),dlist(d)):
                if gcd(f,r)!=1:continue
                delta=d//(f*r)
                assert f*r*delta==d
                if v*t%delta:continue
                assert any(v%u==0 and t%(delta//u)==0 for u in dlist(delta)); ne+=1
    for W in (7,19,39,100):
        for f in range(1,2*W+1):
            w=[d for d in range(W,2*W+1) if d%f==0]
            assert len(w)<=1+F(W,f)<=3*F(W,f)
            assert sum((F(1,d) for d in w),F(0))<=F(3,f)
            nm+=1
    ts=((".29989",".300185"),(".28995",".29005"),(".5624",".5625"),
       (".2899",".2903"),("0",".0085"),("0",".0054"),("0",".00275"))
    max_lo=max_hi=-1
    for s,z,q,B,h,b,g in product(*(tuple(map(F,x)) for x in ts)):
        f=z+s-q;K=z+s+q-1;X0=b+K+s-B-h
        assert X0+f<=F('.196255')<z-g
        max_lo=max(max_lo,(s+K-B-z)/2+F('.2300')/4)
        max_hi=max(max_hi,(s+K+h-B-z-f)/4+(z-F('.2300'))/4)
    assert max_lo==F('-.006015') and max_hi<=F('-.02152875')
    print("sigma cancellations, divisor assignments, conductor endpoints",ns,ne,nm)
    print("four-angle exponents",max_lo,max_hi)
if __name__=='__main__':main()
