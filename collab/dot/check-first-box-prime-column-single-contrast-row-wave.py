#!/usr/bin/env python3
from fractions import Fraction as Q
from itertools import product
from math import gcd

def ep(z, p): return Q(z % p, p)
def mod_rat(x, p): return (x.numerator * pow(x.denominator, -1, p)) % p
def phase_crt(A, B, u, r, g, d):
    return ep(A * mod_rat(B, u*r) * g * pow(d, -1, u*r), u*r)

L = 0
for r, u in product((53, 59, 61, 67), (23, 29, 31, 37)):
    for ell, g, gp in product(range(1, 10), range(1, 5), range(1, 5)):
        d, dp = u-ell*g, u-ell*gp
        if min(d,dp) <= 0 or gcd(d*dp,u*r) != 1: continue
        for B in (Q(3,5), Q(-4,7), Q(3,11)-Q(2,13)):
            A = 42
            pu = ep(-A*mod_rat(B,u)*pow(r*ell,-1,u),u)
            pr = ep(A*mod_rat(B,r)*g*pow(u*d,-1,r),r)
            assert (phase_crt(A,B,u,r,g,d)-pu-pr).denominator == 1
            assert (phase_crt(A,B,u,r,g,d)-phase_crt(A,B,u,r,gp,dp)
                    - ep(A*mod_rat(B,r)*(g-gp)*pow(d*dp,-1,r),r)).denominator == 1
            if g != gp:
                h = g-gp
                assert dp % abs(h) == d % abs(h)
                assert (dp-d)//h == ell and (g*dp-gp*d)//h == u
                BP = Q(-3,17)
                assert (phase_crt(A,B,u,r,g,d)-phase_crt(A,BP,u,r,gp,dp)
                        - ep(A*mod_rat(B,r)*h*pow(d*dp,-1,r),r)
                        - phase_crt(A,B-BP,u,r,gp,dp)).denominator == 1
            L += 1

F = 0
for r, k in ((5,1),(7,2),(11,3),(13,7)):
    for x,z in product(range(r), repeat=2):
        counts = [0]*r
        for y in range(r): counts[k*(x-z)*y % r] += 1
        assert counts == ([r]+[0]*(r-1) if x==z else [1]*r)
        F += 1

boxes = tuple(product((Q('.28995'),Q('.29005')),
                      (Q('.29989'),Q('.300185')),
                      (Q('.5624'),Q('.5625'))))
assert max(z+Q(5,2)*s-2*q for z,s,q in boxes) == Q('-.0842875')
assert min(z+s-q for z,s,q in boxes) == Q('.027340')
print(L, 'CRT/change-of-variable checks;', F, 'additive Fourier Gram entries;', len(boxes), 'exact corners')
