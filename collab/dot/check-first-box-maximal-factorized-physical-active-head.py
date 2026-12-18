#!/usr/bin/env python3
"""Exact IE, active CRT, and closed-frame numerical bookkeeping."""
from fractions import Fraction as F
from itertools import product
from math import gcd
from random import Random

rng = Random(203411)
group_checks = 0
for _ in range(256):
    A, S = 3, 4
    x = {(a, s): complex(rng.randrange(-5, 6), rng.randrange(-5, 6))
         for a, s in product(range(A), range(S))}
    y = {(a, s): complex(rng.randrange(-5, 6), rng.randrange(-5, 6))
         for a, s in product(range(A), range(S))}
    ie = 0
    for ga, gs in product(range(2), repeat=2):
        exact = sum(x[a, s] * y[b, t].conjugate()
                    for a, s, b, t in product(range(A), range(S), range(A), range(S))
                    if (not ga or a == b) and (not gs or s == t))
        asgn = list(product((-1, 1), repeat=A)) if ga else [(1,) * A]
        ssgn = list(product((-1, 1), repeat=S)) if gs else [(1,) * S]
        got = sum(
            sum(ea[a] * es[s] * x[a, s] for a, s in x) *
            sum(ea[a] * es[s] * y[a, s] for a, s in y).conjugate()
            for ea, es in product(asgn, ssgn))
        assert exact * (len(asgn)*len(ssgn)) == got
        ie += (-1)**(ga+gs)*exact
        group_checks += 1
    assert ie == sum(x[a, s]*y[b, t].conjugate()
                     for a, s, b, t in product(range(A), range(S), range(A), range(S))
                     if a != b and s != t)

local_checks = 0
for d, q, p, px, a, b, g, s, t in product(
        (17, 19), (29, 31), (11, 13), (7, 11), (2, 3), (2, 3),
        (1, 5, 7), (19, 23, 29), (19, 23, 29)):
    v = d*q
    if a == b or s == t or gcd(v, p*px*s*t*g*a*b) != 1 or gcd(a*b, g) != 1:
        continue
    if px in (a, b) or v <= px*max(s, t):
        continue
    if (v-px*s) % (g*a) or (v-px*t) % (g*b):
        continue
    u, z = (v-px*s)//(g*a), (v-px*t)//(g*b)
    assert gcd(u*z, v*px) == 1 and u != z
    assert a*u-b*z == F(px*(t-s), g)
    for D1, h, hp in product((2, 3, 5, 7), range(-3, 4), range(-3, 4)):
        J = a*h*t-b*hp*s
        if J == 0:
            assert h == hp == 0
        old = g*J*pow(p*px*D1*s*t, -1, v)
        new = -pow(p*D1, -1, v)*(h*pow(u, -1, v)-hp*pow(z, -1, v))
        assert (old-new) % v == 0
        local_checks += 1
assert local_checks > 0

X = [F(".14995"), F(".15005")]
Y = [F(".25995"), F(".26005")]
D = [F(".199815"), F(".200060")]
Q = [F(".5624"), F(".5625")]
a = F(".018")
rows = []
for x, y, d, q in product(X, Y, D, Q):
    f = x+y+d-q
    h = 2*q+f-1
    spec = q+f+3*y/2-1
    rows.append((max(2*f+h-y-a, 2*h-q,
                     5*f/4+2*h-q+F(".25")-y/2-a,
                     spec-a/2+max(0,(1+f)/4-y)),
                 max(2*f+h-y-a, 2*h+a-q,
                     5*f/4+2*h-q+F(".25")-y/2-a/4,
                     spec+max(0,(1+f-a)/4-y)),
                 2*f-y))
equal, ordinary, zero = map(max, zip(*rows))
assert equal == F("-.006875")
assert ordinary == F(".000235")
assert zero == F("-.164530")
gross = equal+a
principal = ordinary-2*a
assert gross == F(".011125") and principal == F("-.035765")
assert (gross+zero)/2 == F("-.0767025")
assert (gross+principal)/2 == F("-.012320")
print("equal, ordinary, zero:", *map(str, (equal, ordinary, zero)))
print(f"Passed {group_checks:,} grouped identities, {local_checks:,} active checks, {len(rows)} corners.")
