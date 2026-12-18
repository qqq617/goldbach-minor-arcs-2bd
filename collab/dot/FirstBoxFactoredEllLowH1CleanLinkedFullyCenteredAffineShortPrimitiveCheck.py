#!/usr/bin/env python3
"""Exact finite checks for the short primitive coordinate affine slice."""
from fractions import Fraction as F
from itertools import product
from math import gcd
def main():
    primes=(13,17,19,23)
    M=13*17*19*23
    A0,Z=29,31
    n_rec=n_car=n_div=n_volume=0
    for a,c in product(range(-41,42),repeat=2):
        if not c or a%c==0: continue
        t=gcd(a,c);u,v=a//t,c//t
        assert t>0 and u and abs(v)>1 and gcd(u,v)==1
        assert (a,c)==(t*u,t*v)
        n_rec+=1
        for y in range(-9,10):
            assert a-c*y
            n_div+=1
            if gcd(c,M)==1:
                assert all((Z*M*y-A0*c)%p for p in primes)
                n_car+=1
    for U,V in product((1,2,3,8,16),(1,2,3,8,16)):
        pairs=[(u,v) for u,v in product(range(-U,U+1),range(-V,V+1))
                   if max(2*abs(u)-U,0) and max(2*abs(v)-V,0)
                   and abs(v)>1 and gcd(u,v)==1]
        for D in (F(1,7),F(1),F(4,3),F(10),F(37),F(337)):
            n=sum(int(D/max(abs(u),abs(v))) for u,v in pairs)
            assert n<=8*D*min(U,V)
            n_volume+=1
    corners=((".28995",".29005"),(".29989",".300185"),(".5624",".5625"),(".2899",".2903"))
    ex=max((F(".3058")-b-(z+s-q))/2 for z,s,q,b in product(*(tuple(map(F,t)) for t in corners)))
    assert ex==F('-.00572') and F('-.0054')-ex==F('.00032')
    print(n_rec,n_div,n_car,n_volume,'worst',ex)
if __name__=='__main__': main()
