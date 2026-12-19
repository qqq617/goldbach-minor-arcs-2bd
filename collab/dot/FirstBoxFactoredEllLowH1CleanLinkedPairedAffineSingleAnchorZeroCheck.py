#!/usr/bin/env python3
"""Exact single-zero anchor substitution, signed lift, and corners."""
from fractions import Fraction as F
from itertools import product
from math import gcd
def main():
    phases=ies=separated=0
    for r0,r,d in ((13,17,3),(17,13,5),(19,23,7),(23,19,11)):
        for B in range(-45,46):
            if not B: continue
            assert sum((-1)**(i+j) * (B%(r0**i*eta)==0)
                       for i,(j,eta) in product((0,1),enumerate((1,d))))==int(gcd(B,r0*d)==1)
            ies+=1
            if gcd(B,r0*r)>1: continue
            for k in range(-11,12):
                if k%r==0: continue
                m=abs(d*B)
                assert (r0*k*pow(r0*r,-1,m)-k*pow(r,-1,m))%m==0
                phases+=1
        P=r*29*31
        for eta,i,j,c in product((1,d),(0,1),range(-5,6),range(-9,10)):
            if c==0 or gcd(c,P)>1: continue
            sig=r0**i*eta
            a=sig*j*c
            assert (a*pow(sig*c,-1,P)-j)%P==0
            assert F(a,sig*P)==F(j*c,P)
            separated+=1
    Ts=((".29989",".300185"),(".28995",".29005"),(".5624",".5625"),
        (".2899",".2903"),("0",".0085"),("0",".0054"),("0",".00275"))
    a0=a1=-1
    for s,n,q,B,h,b,g in product(*(tuple(map(F,row)) for row in Ts)):
        f=n+s-q
        for K in (s/2,n+s+q-1):
            X0=b+K+s-B-h
            assert X0+f<=F('.196255')<n-g
            assert s-K>=F('.14745')
            a0=max(a0,s/2-B)
            a1=max(a1,(s+K+h-B-n-f)/4-(s-K)/2)
    assert a0==F("-.1398075")
    assert a1<=F("-.11026625")
    print("replacement, true IE, integral phases",phases,ies,separated)
    print("linear corners",a0,a1)
if __name__=='__main__': main()
