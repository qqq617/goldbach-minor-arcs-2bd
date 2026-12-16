#!/usr/bin/env python3
"""Exact checks: CRT collision/factor count and independent 47.18 exponents."""
from collections import Counter
from fractions import Fraction as Q
from itertools import product
from math import gcd, isqrt

def prime(n):
    return n > 1 and all(n % k for k in range(2, isqrt(n) + 1))

def count_on(u, r, X):
    c = u*r
    samples = [(l,g,d) for l,g,d in X if gcd(g*d,c)==1]
    pairs = [(l1*l2,g1*g2,d1*d2) for (l1,g1,d1),(l2,g2,d2)
             in product(samples, repeat=2)]
    actual = Counter(g*pow(d,-1,c)%c for _,g,d in pairs)
    exact_rationals = Counter((g,d) for _,g,d in pairs)
    E4 = sum(n*n for n in actual.values())
    diagonal = sum(n*n for n in exact_rationals.values())
    explicit = 0
    for (l1,g1,d1),(l2,g2,d2) in product(pairs, repeat=2):
        delta = g1*d2-g2*d1
        if delta and not delta%c:
            assert not delta%r and not (l1-l2)%u
            explicit += 1
        elif not delta:
            assert (g1,d1)==(g2,d2)
    assert E4==diagonal+explicit
    return explicit

total=0
for u in (109,127):
    X = [(l,g,u-l*g) for l in range(2,15) for g in range(2,10)
         if u-l*g > 11 and prime(u-l*g)]
    for r in (11*13,13*17,11*19):
        total += count_on(u,r,X)
assert total>0
print("nonzero true sample CRT collisions checked:", total)

corners = ((266975,267177),(498325,498527),(61649,61851),
           (211499,215501),(0,1965))
vals = []
for y,pi,eta,d,cj in product(*corners):
    q=pi+eta
    ell=d+cj
    s=q-ell
    h=y+s+q-10**6
    f=y-ell
    vals.append((Q(y-s,10**6),Q(2*f-s,10**6),Q(2*h-s,2*10**6)))
assert max(v[0] for v in vals)==Q("-.075331")
assert max(v[1] for v in vals)==Q("-.237119")
m2=max(v[2] for v in vals)
assert m2==Q(".0019945")
assert m2-Q(".0021")==Q("-.0001055")
assert m2-Q(".0061")/3==Q(-233,6000000)
print("exact E4, rectangular and joint gates: passed")

