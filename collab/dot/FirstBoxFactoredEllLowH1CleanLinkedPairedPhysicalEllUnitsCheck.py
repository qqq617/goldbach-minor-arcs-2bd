#!/usr/bin/env python3
"""Literal paired ell-IE carriers and the surviving-slot zero exclusion."""
from fractions import Fraction as F
from itertools import product
from math import gcd
def main():
    checks=n_zero=n_ell=0
    for d,rs,q0,p3,p4 in ((5,13,17,19,23),(9,11,13,17,19),(7,17,19,23,29)):
        q=rs*q0
        for s,k,t in product((1,rs,q0),(1,d),range(-6,7)):
            if t==0:continue
            ell=s*k*t
            qp=q//s
            n_ell+=1
            for z,da,db in product(range(-30,31),range(-6,7),range(-6,7)):
                if not (z and da and db) or da==db or abs(da-db)>=min(p3,p4):continue
                A=qp*z+d*k*t*da; B=qp*z+d*k*t*db
                assert ((q*z+d*ell*da)%p3==0)==(A%p3==0)
                assert ((q*z+d*ell*db)%p4==0)==(B%p4==0)
                if A==0 and B%p4==0: assert z%p4==0; n_zero+=1
                if B==0 and A%p3==0: assert z%p3==0; n_zero+=1
                checks+=1
        # Construct actual zero cases excluded by the retained other z-unit.
        for z1, da in product((-3,-2,-1,1,2,3),(-2,-1,1,2)):
            t=p4*qp*z1
            z=-d*k*p4*z1*da
            assert qp*z+d*k*t*da==0
            assert (qp*z+d*k*t*(da+1))%p4==0 and z%p4==0
            n_zero+=1
    ba=max(F(s)-F(B) for s,B in product((".29989",".300185"),(".2899",".2903")))
    assert ba==F('.010285') and ba-F('.0320')/2==F('-.005715')
    S0=max(F(s)/2-F(B) for s,B in product((".29989",".300185"),(".2899",".2903")))
    assert S0==F('-.1398075')
    print("carriers, vanishing constructions, ell records",checks,n_zero,n_ell)
if __name__=='__main__':main()
