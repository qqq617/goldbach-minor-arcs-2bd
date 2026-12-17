#!/usr/bin/env python3
from collections import Counter
from fractions import Fraction
from math import gcd

def inv(a, n):
    return pow(a, -1, n)

def ekey(a, n):
    return Fraction(a % n, n)

checks = 0
for D in (11, 13):
    for v in (4, 5, 8):
        if gcd(D, v) != 1:
            continue
        ell = D * v
        # A and t range over full units. k need not be a unit at v.
        for A in (1, 7):
            if gcd(A, ell) != 1:
                continue
            for t in range(1, ell):
                if gcd(t, ell) != 1:
                    continue
                for zv in range(1, v):
                    if gcd(zv, v) != 1:
                        continue
                    for k in range(-D + 1, D):
                        if k == 0:
                            continue
                        small = ekey(A * k * inv(D * t * zv, v), v)
                        observed = Counter()
                        for zD in range(1, D):
                            z = (zv + v * ((zD - zv) * inv(v, D) % D)) % ell
                            native = ekey(A * k * inv(t * z, ell), ell)
                            assert (native - small) % 1 == ekey(A*k*inv(v*t*zD,D),D)
                            observed[(native - small) % 1] += 1
                        # The complete D-th root sum is zero.  This exact
                        # multiset is therefore -1 times the retained v wave.
                        assert observed == Counter(Fraction(j,D) for j in range(1,D))
                        checks += 1

# Aggregation and projection commute with linear coefficients at fixed zv,
# including the negative coefficient of a preserved diagonal.
D, v = 11, 8
rows = [(3, 5, 2), (5, 3, -7), (7, 13, 9), (13, 17, -4)]
q = Counter()
for p,r,b in rows:
    q[p*r % D,p*r % v] += b
assert all(gcd(p*r,D*v) == 1 for p,r,_ in rows)
for zv in {p*r % v for p,r,_ in rows}:
    grouped = sum(q[z,zv] for z in range(1,D))
    assert grouped == sum(b for p,r,b in rows if p*r % v == zv)
    assert sum(Fraction(q[z,zv])-Fraction(grouped,D-1) for z in range(1,D)) == 0

qmax = Fraction(".5625")
Dmin = Fraction(".199815")
assert 4*qmax-2-2*Dmin == Fraction("-.149630")
print(f"{checks} signed CRT character multisets; weighted projection and exact corner passed")
