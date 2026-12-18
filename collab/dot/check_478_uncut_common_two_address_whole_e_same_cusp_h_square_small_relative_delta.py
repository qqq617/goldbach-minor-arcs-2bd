#!/usr/bin/env python3
from itertools import product
from math import gcd
from random import Random
R = Random(478150)
for _ in range(8000):
    A = R.randrange(1, 540)
    u1, u2 = (R.randrange(2, 125) for _ in range(2))
    j = R.randrange(-70, 71)
    hs = [R.choice([h for h in range(-u, u+1) if gcd(h, u) == 1]) for u in (u1, u2)]
    z1, z2 = [(A*pow(h, -1, u)) % u + u*R.randrange(-12, 13)
              for u, h in zip((u1,u2), hs)]
    g = gcd(u1, u2)
    v1, v2 = u1//g, u2//g
    D = u2*z1-u1*z2+j*u1*u2
    assert D % g == 0
    for i, (v, z, y, h) in enumerate(zip((v1,v2),(z1,z2),(v2,-v1),hs)):
        assert gcd(y, v)==1 and (D//g-y*z) % v == 0
        a = gcd(A,v)
        assert gcd(z,v) == a
        m = v//a
        h0 = (A//a)*pow(z//a, -1, m) % m if m > 1 else 0
        assert (h-h0) % m == 0
        assert all((x*z-A) % v == 0 for x in (h0,h0+m,h0-m))
for A, U in product(range(1,90), (3, 7, 15, 31)):
    divisors = sum(A % a == 0 for a in range(1,A+1))
    mass = sum(gcd(u,v)*gcd(A,u//gcd(u,v))*gcd(A,v//gcd(u,v))
               for u,v in product(range(U,2*U+1),repeat=2))
    assert mass <= 4*divisors**2*U**2*sum(1/g for g in range(1,2*U+1))
print("8000 true quotient residue checks and 356 gcd-mass checks")
