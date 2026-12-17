#!/usr/bin/env python3
"""Exact Laurent-frequency/shift algebra, with composite p/δ and both local regimes."""
from fractions import Fraction as Q
from itertools import product
from math import gcd

tests=orbits=0
for d,p in ((7,12),(7,18),(11,21),(11,32),(5,27)):
    j=d*p
    gs=[g for g in (-3,-2,-1,1,2,3) if gcd(g,p)==1]
    for delta in [v for v in range(1,p+1) if p%v==0]:
        e=p//delta
        for k in (1,d,e,d*e):
            J=j//k
            assert J%delta==0
            ps=[m*J%p for m in range(k)]
            ds=[m*J%d for m in range(k)]
            if k in (1,d):
                assert set(ps)=={0}
            else:
                assert set(ps)==set(range(0,p,delta))
                assert all(ps.count(a)==k//e for a in set(ps))
            if k in (1,e):
                assert set(ds)=={0}
            else:
                assert set(ds)==set(range(d))
                assert all(ds.count(a)==k//d for a in set(ds))
            orbits+=1
            for g,gp in product(gs,repeat=2):
                hg=-d*(pow(g,-1,p)-pow(gp,-1,p))
                for x,xp in ((0,0),(1,j-1),(j-1,2),(d,p)):
                    lam=x-xp+hg
                    h=lam%J
                    assert (h%delta==0)==(lam%delta==0)
                    for m in (-2,0,3):
                        y=x+hg-h+m*J
                        assert (y-xp)%J==0
                        for s in (0,delta-1):
                            nu=k*3
                            v=nu+s*j//delta
                            lhs=Q(v*(x-xp),j)+Q(v*hg,j)
                            rhs=Q(nu*h,j)+Q(s*lam,delta)
                            assert (lhs-rhs).denominator==1
                        tests+=1
assert Q(".29005")+2*Q(".300185")-1+Q(".2190")/2==-Q(".000080")
print(tests,"shifted phase cases;",orbits,"exact local m-orbits")
