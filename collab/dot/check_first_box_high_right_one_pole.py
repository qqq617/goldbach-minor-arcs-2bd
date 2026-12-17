#!/usr/bin/env python3
"""Exact CRT, signed reciprocity and shifted D-Poisson divisor checks."""
from fractions import Fraction as Q
from itertools import product
from math import gcd

def inv(a, q):
    return pow(a, -1, q) if q > 1 else 0

def crt(a, p, b, q):
    return a + p*((b-a)*inv(p,q) % q)

tests = zeros = hzeros = 0
for u,r,rp in ((5,7,11),(5,11,7),(7,13,17),(7,17,13)):
    R = r*rp
    for A,z,h in product((1,-1,2,-2,6,19,-38), range(-18,19), range(-4,5)):
        zp = z+u*h
        if not z or not zp or gcd(A,u*R)!=1:
            continue
        if gcd(z,u*R)!=1 or gcd(zp,u*rp)!=1:
            continue
        s = abs(z)
        eps = 1 if z>0 else -1
        q = s*rp
        x = crt((-eps*A*inv(u,s))%s,s,
                (-eps*A*h*inv(zp,rp))%rp,rp)
        assert 0 <= x < q
        if not h:
            assert x%rp==0
            hzeros += 1
        for D in (-37,-3,0,5,47):
            nu = (-D*inv(u*rp,r))%r
            nup = (D*inv(u*r,rp))%rp
            j, rem = divmod(D+u*(nu*rp-nup*r),R)
            assert rem==0 and j%u==D*inv(R,u)%u
            raw = Q(j*A*inv(z,u),u) - Q(nu*A*inv(z,r),r) + Q(nup*A*inv(zp,rp),rp)
            pole = Q(eps*A*D,u*q*r) + Q(D*x*inv(r,q),q)
            assert (raw-pole).denominator==1
            for a,ap in ((0,0),(1,-2),(-3,4),(8,-9)):
                X,Y = x+s*ap,x+s*(a+ap)
                shifted = raw-Q(a*D*inv(rp,r),r)+Q(ap*D*inv(r,rp),rp)
                theta = Q(X,q*r)+Q(eps*A,u*q*r)-Q(Y*inv(q,r),r)
                assert (shifted-D*theta).denominator==1
                for n in (-3,0,4):
                    J = Y*inv(q,r)+n*r
                    assert (Y-q*J)%r==0
                    assert theta-n==(Q(X,q)+Q(eps*A,u*q)-J)/r
                if Y%q==0:
                    assert A%s==0
                    zeros+=1
                tests+=1

corners=list(product(map(Q,(".28995",".29005")),map(Q,(".29989",".300185"))))
assert max(Q(".4096")+z+s-1 for z,s in corners)==-Q(".000165")
assert max(Q(".1196")+2*z+s-1 for z,s in corners)==-Q(".000115")
assert max(z+2*s-1 for z,s in corners)==-Q(".109580")
assert zeros and hzeros
print(tests, "exact phase/shift cases;",zeros,"zero-divisor-compatible cases;",hzeros,"h=0 tuples")
