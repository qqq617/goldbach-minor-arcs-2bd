#!/usr/bin/env python3
"""Finite checks of physical full centers, signed CRT and exact frame margins."""
from fractions import Fraction as F
from math import gcd, lcm

A = 101
cs = (2, 3, 4, 5, 6, 8, 10, 12, 14, 15, 18, 21, 22, 26, 30, 33, 35)
Ulist = (5, 7, 11, 13, 17, 19, 23, 29, 35, 41)
def phi(x):
    return sum(gcd(j,x)==1 for j in range(x))
centers = crts = gcd_rows = 0
for c in cs:
    for cp in cs:
        g, L = gcd(c,cp), lcm(c,cp)
        phic, phicp, phig = phi(c), phi(cp), phi(g)
        for U in Ulist:
            for Up in Ulist:
                if gcd(U*Up,c*cp)!=1:
                    continue
                hc = hcp = both = dc = 0
                for m in range(L):
                    a, b = (U*m-A)%c==0, (Up*m-A)%cp==0
                    z, w = gcd(m,c)==1, gcd(m,cp)==1
                    hc += a*w
                    hcp += b*z
                    dc += z*w
                    both += a*b
                    if a and b:
                        assert (U-Up)%g==0
                kernel = F(both,L)-F(hc,L*phicp)-F(hcp,L*phic)+F(dc,L*phic*phicp)
                assert kernel == F(g,c*cp)*(int((U-Up)%g==0)-F(1,phig))
                centers+=1
                if gcd(c,cp//g)!=1 or (U-Up)%g!=0:
                    continue
                qp=cp//g
                m0 = next(m for m in range(L) if (U*m-A)%c==0 and (Up*m-A)%cp==0)
                for h in (-13,-4,-1,1,4,13):
                    aa = F(h*A*pow(U*qp,-1,c),c)
                    bb = F(h*A*pow(Up*c,-1,qp),qp) if qp>1 else 0
                    assert (F(h*m0,L)-aa-bb).denominator==1
                    crts += 1
for c in cs:
    for H in (1,2,5,10,21,64):
        tc=sum(c%d==0 for d in range(1,c+1))
        assert sum(gcd(c,h) for h in range(1,H+1)) <= H*tc
        gcd_rows+=1
assert F(".589900")-F(".562500")-F(".013000") == F(".014400")
assert F(".408300")+F(".002620")/2-F(".409900")==-F(".000290")
assert 2*F(".562500")-F(".589900")==F(".535100")
print(f"checked {centers} full centers, {crts} signed reciprocal CRT phases, {gcd_rows} nonzero divisor ranges, and three rational corners")
