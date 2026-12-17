#!/usr/bin/env python3
"""Finite operator sign/normalization and exact corner for short-j update."""
from fractions import Fraction as Q
from itertools import product
import cmath

tests = 0
for u in (3, 5, 7, 11, 13):
    E = [cmath.exp(2j * cmath.pi * x / u) for x in range(u)]
    def e(x):
        return E[x % u]
    inv = {x: pow(x, -1, u) for x in range(1, u)}
    for j, c in product(range(-u, u + 1), range(1, u)):
        C = [sum(e(j*x+c*d*inv[x]) for x in inv) for d in range(u)]
        for s, lam in product(range(u), repeat=2):
            got = sum(C[(L-lam) % u] * e(s*L) for L in range(u))
            want = u * e(-j*c*inv[s]+s*lam) if s else 0
            assert abs(got-want) < 1e-8, (u,j,c,s,lam,got,want)
            tests += 1
rates = [Q(".1095") + (z+s-q) + (z+s+q-1) - z
         for z,s,q in product(map(Q,(".28995",".29005")),
                              map(Q,(".29989",".300185")),
                              map(Q,(".5624",".5625")))]
assert max(rates) == -Q(".000080")
print(tests, "finite eigenvalue checks; worst exponent", max(rates))
