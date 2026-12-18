#!/usr/bin/env python3
"""Exact principal-CRT, subtraction, and correlated corner checks."""
from fractions import Fraction as F
from itertools import product
from math import gcd

crt_cases, cut_cases = 0, 0
for px, L1, s, t, p in product((7, 11, 13), (8, 9, 25, 45),
                                 (17, 19), (23, 29), (5, 7, 11)):
    M1 = L1*s*t
    if gcd(px, M1) != 1 or gcd(px*M1, p) != 1:
        continue
    M = px*M1
    for v, B in product((1, 2, 5, 7, 11, 13, 19, 43), range(1, 21)):
        if gcd(v*p*B, M) == 1:
            direct = B*pow(v*p, -1, M)
            split = (M1*B*pow(M1*v*p, -1, px)
                     +px*B*pow(px*v*p, -1, M1))
            assert (direct-split) % M == 0
            # Principal average of the primitive local additive inverse.
            # Summing each nonzero residue exactly once gives -1.
            local = {(B*pow(M1*v*p*u, -1, px)) % px
                     for u in range(1, px)}
            assert local == set(range(1, px))
            crt_cases += 1
    for d, J in product((7, 11, 13, 23), range(-30, 31)):
        if not J:
            continue
        lhs = int(d != px and J % px != 0)
        # Exact order of the two artificial exclusions.
        rhs = 1-int(d == px)-int(d != px and J % px == 0)
        assert lhs == rhs
        if d == px:
            for chi, eta in product(range(12), repeat=2):
                assert ((-chi-eta)+(-chi+eta)) % 12 == (-2*chi) % 12
        cut_cases += 1

X = [F(".14995"), F(".15005")]
Y = [F(".25995"), F(".26005")]
D = [F(".199815"), F(".200060")]
Q = [F(".5624"), F(".5625")]
a, eta, Glow = F(".018"), F(".222"), F(".013")
rows = []
for x, y, d, q in product(X, Y, D, Q):
    n=x+y
    c=n+d
    f,h=c-q,c+q-1
    rows.append((a+f+2*y+h-3*c/2+eta-x/2+Glow/2,
                 a+f+2*h-c-y+eta, f+h-y, f-h))
assert tuple(map(max, zip(*rows))) == tuple(map(F, (
    "-.003345", "-.237230", "-.039730", "-.124800")))
print("nonprincipal, principal, line and digit margins:",
      *map(str, map(max, zip(*rows))))
print(f"Passed {crt_cases:,} unit principal CRT checks, {cut_cases:,} exclusion "
      f"checks, and {len(rows)} exact corners.")
