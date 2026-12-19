#!/usr/bin/env python3
"""Exact anchor vs singleton B nonunits and their true shared d clocks."""
from fractions import Fraction as F
from itertools import product
from math import gcd
def main():
    a0=a1=a2=car=0
    r,s,p,u=13,17,19,23
    q=r*s
    for d,mark,b,v,da,db in product((3,5,7,11),(r,s,p,u),range(-3,4),range(-19,20),(-3,-1,1,4),(-4,-2,2,3)):
        if not (b and v) or q*v%d==0:continue
        B=mark*b
        w=q*v
        if mark in (r,s):
            z=w//mark
            assert z%d and z*mark==w
            assert q//mark and z%(q//mark)==0
            for pp,delta in ((p,da),(u,db)):
                assert (w-d*B*delta)%pp==0 if (z-d*b*delta)%pp==0 else (w-d*B*delta)%pp!=0
                assert z-d*b*delta
                car+=1
            a0+=1
        else:
            pp,delta=(u,db) if mark==p else (p,da)
            assert (w-d*B*delta)%d==w%d!=0
            if v%mark==0:
                z=w//mark
                assert z%d and z%q==0
                assert ((w-d*B*delta)%pp==0)==((z-d*b*delta)%pp==0)
                assert z-d*b*delta
                a1+=1
            assert (w%(mark)==0)==(v%mark==0)
            a2+=1
    ex=max((F(h)-F(s)/2)/2 for h,s in product(("0",".0085"),(".29989",".300185")))
    gap=max(F(h)+F(B)-F(s) for h,B,s in product(("0",".0085"),(".2899",".2903"),(".29989",".300185")))
    assert ex==F('-.0707225') and gap==F('-.00109')
    print("anchor, marked spike, marked harmonic, carriers",a0,a1,a2,car)
if __name__=='__main__':main()
