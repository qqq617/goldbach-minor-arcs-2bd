#!/usr/bin/env python3
"""Exact check of signed contents, sparse Poisson congruences, and corners."""
from fractions import Fraction as F
from itertools import product
from math import gcd
def main():
    m=13*17*19*23
    nz=n_red=n_phase=n_zero=n_end=0
    for a,c in product(range(-33,34),repeat=2):
        if c==0 or a%c==0: continue
        t=gcd(a,c)*(1 if c>0 else -1)
        u,v=a//t,c//t
        assert t!=0 and v>=2 and gcd(u,v)==1 and (a,c)==(t*u,t*v)
        assert (gcd(c,m)==1)==(gcd(t,m)==gcd(v,m)==1)
        if gcd(c,m)==1:
            for p in (13,17,19,23):
                assert (a*pow(c,-1,p)-u*pow(v,-1,p))%p==0
        n_red+=1
    for d,delta in product((3,5,7,11),(1,13,17,19,23)):
        m1=m//delta
        for nu in range(-d+1,d):
            if not nu: continue
            for v in range(2,29):
                if gcd(v,m)!=1: continue
                for k in range(-3,4):
                    assert ((-29*nu*v*delta*k*pow(31*m,-1,d))%d
                            ==(-29*nu*v*k*pow(31*m1,-1,d))%d)
                    n_phase+=1
                for y in range(-2*d,2*d+1):
                    carrier=31*m1*y-29*nu*v
                    beta=(29*nu*v*pow(31*m1,-1,d))%d
                    assert carrier and (carrier%d==0)==(y%d==beta)
                    if y==0:
                        assert (carrier%d==0)==(v%d==0)
                        n_zero+=1
                    else: nz+=1
    for w,T in product((F(3,4),F(5),F(17),F(37)),(F(1,11),F(3,4),F(2),F(7),F(91))):
        assert 2*int(w/T)*T<=2*w
        n_end+=1
    ts=((".29989",".300185"),(".28995",".29005"),(".2899",".2903"),("0",".0085"),
         ("0",".0054"),("0",".00275"))
    q0=q1=-1
    for s,n,B,h,b,g in product(*(tuple(map(F,x)) for x in ts)):
        W=n-g
        U=b+2*s-B
        assert U-s-h-F('.3058')<=F('-.290115')
        assert s+U-h-F('.3058')<=F('.310255')
        q0=max(q0,(F('.8798')+h-3*s)/2)
        q1=max(q1,(F('.4399')-B-W)/2)
    assert q0==F('-.005685') and F('-.0054')-q0==F('.000285')
    assert q1==F('-.0686')
    print('checks',n_red,n_phase,nz,n_zero,n_end,'powers',q0,q1)
if __name__=='__main__': main()
