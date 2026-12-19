#!/usr/bin/env python3
"""Exact q-zero reciprocity and three-prime long-clock corner."""
from fractions import Fraction as F
from itertools import product
from math import gcd
def main():
    p0,p1,p2=11,13,17; P=p0*p1*p2
    n_q=n_ie=n_slope=0
    for q,d,B,j in product((19,23),(3,5),range(-40,41),range(-3,4)):
        if not B:continue
        x=sum(bool(B%eta==0 and B%(q**i)==0)*(-1)**(h+i)
              for h,eta in enumerate((1,d)) for i in (0,1))
        assert x==int(gcd(B,d*q)==1); n_ie+=1
        if gcd(B,q)>1:continue
        assert (q*j*pow(q,-1,abs(d*B))-j)%abs(d*B)==0; n_q+=1
    for q,d in product((19,23),(3,5)):
        for sig in (1,q,d,q*d):
            assert gcd(sig,P)==1
            for a,c in product(range(-13,14),range(-7,8)):
                if c==0 or gcd(c,P)!=1:continue
                for p in (p0,p1,p2):
                    if a%(sig*c)==0:
                        assert a*pow(sig*c,-1,p)%p==(a//(sig*c))%p
                    else:
                        y=(-a*pow(sig*c,-1,p))%p
                        assert (a+sig*c*y)%p==0 and a+sig*c*y!=0
                    n_slope+=1
    val=max(3*F(s)/4-F(B) for s,B in product((".29989",".300185"),(".2899",".2903")))
    assert val==F("-.06476125")
    print("q-integer, IE, slopes",n_q,n_ie,n_slope,"corner",val)
if __name__=='__main__': main()
