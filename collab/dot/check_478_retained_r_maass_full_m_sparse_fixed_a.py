#!/usr/bin/env python3
from itertools import product
from math import gcd, isqrt

CENTRE = (146161, 147033, 147325, 499179, 60769, 147650)
ROWS = (
    (12000, 350, 1000, -35898, -85422, -8797330),
    (16000, 1250, 1000, -59898, -224622, -8680530),
    (18000, 1750, 1000, -55898, -284622, -8612530),
    (22000, 2700, 1000, -63898, -414222, -8486130),
    (26000, 3700, 1000, -55898, -534222, -8350130),
    (28000, 4200, 1000, -51898, -594222, -8282130),
    (26000, 3400, 2000, -73898, -577822, -8393730),
    (26000, 2500, 6000, -49898, -694622, -8510530),
    (25000, 1250, 10000, -59898, -800622, -8680530),
    (28000, 1000, 13000, -139898, -1040622, -8728530),
)

def corners():
    for off in product((-5, 5), repeat=6):
        a, b, c, pi, eta, s = (x + y for x, y in zip(CENTRE, off))
        nu, q = a + b + c, pi + eta
        f, h = nu - q + s, nu + q + s - 10**6
        yield nu, s, f, h, 2*s-h

def exponents(nu, s, f, h, r, g, d, z):
    # All outputs numerator over 128 times 10^6. θ = 7/64.
    base = 128*(h+2*s-nu) - 64*g + 14*(f-g) + 192*d - 50*z
    return (
        base + 128*max(0, d+r-s+z),
        base + 64*z,
        base - 64*s + 64*max(0, g+r-s+z),
    )

for gm, dm, zm, *target in ROWS:
    budget = [-10**10] * 3
    for nu, s, f, h, r in corners():
        assert gm <= f
        for g, d, z in product((gm, f), (0, dm), (0, zm)):
            budget = [max(a,b) for a,b in zip(budget, exponents(nu,s,f,h,r,g,d,z))]
    assert budget == target and max(budget) < 0, (gm, dm, zm, budget)
    print((gm, dm, zm), budget)
gcd_margin = max(1000000+3*f-8*s for _,s,f,_,_ in corners())
l0_margin = max(f+r-2*s+13000 for _,s,f,_,r in corners())
assert gcd_margin == -96437 and l0_margin == -106876, (gcd_margin,l0_margin)

# Fixed-v index injection and geometry divisors: same moduli under lcm.
def divisors(n):
    return sorted({j for i in range(1,isqrt(n)+1) if n%i==0 for j in (i,n//i)})
inject = crt = 0
for a0 in range(1,26):
    for q in range(3,20):
        if gcd(a0,q) != 1:
            continue
        for v in divisors(a0):
            bvals = [b for b in range(1,51) if b%v == 0 and gcd(b,q)==1]
            indices = [a0*b//v**2 for b in bvals]
            assert len(set(indices)) == len(indices)
            assert all(gcd(j,q)==1 for j in indices)
            inject += len(indices)
            for i,j in zip(indices, reversed(indices)):
                for e in divisors(gcd(i,j)):
                    assert gcd(q,e)==1
                    for c in range(1,2*q*e+1):
                        assert (c%q==c%e==0) == (c%(q*e)==0)
                        crt += 1
print("geometry exponents (2 millionth / millionth):", gcd_margin, l0_margin)
print("fixed-divisor injections/count of integer CRT checks:", inject, crt)
