#!/usr/bin/env python3
"""Exact CRT/routing and rational endpoint checks; not an analytic estimate."""
from collections import Counter
from fractions import Fraction as F
from itertools import product
from math import gcd


def phase(t):
    return t % 1


def cr(xu, xr, u, r):
    return (xu * r * pow(r, -1, u) + xr * u * pow(u, -1, r)) % (u*r)


rt = inj = diag = marked = 0
for u, r in ((7, 11), (11, 13), (13, 17), (17, 19)):
    c = u*r
    ri, ui = pow(r, -1, u), pow(u, -1, r)
    # Compact signed window strictly shorter than u, including nonunit zero.
    ls = range(-u//3, u//3)
    assert len(ls) < u
    cells = [(l, y) for l in ls if l % u for y in range(r) if (y+l) % r]
    physical = {cr(pow(l, -1, u), pow(y+l, -1, r), u, r) for l, y in cells}
    assert len(physical) == len(cells)
    inj += len(cells)
    for v, l in product(range(r), ls):
        assert phase(F(-v*ri*l, u) + F(v*l, c)) == phase(F(v*ui*l, r))
        rt += 1
    ms = (-7, -1, 0, 1, u, r, u*r+2)
    weights = {-k: (k % 3) - 1 for k in range(-u, u+1)}
    sub = {l % u: l for l in ls}
    for m in ms:
        for v in range(r):
            before, after = Counter(), Counter()
            # Complete one n period by ∑_n e_u(n(l-xu))/u = [l=xu].
            for x in range(c):
                if gcd(x, c) != 1 or x % u not in sub:
                    continue
                l = sub[x % u]
                before[phase(F(m*pow(x, -1, c)-v*x+v*l, c))] += weights[l]
            for l, y in cells:
                a = F(m*ri*pow(l, -1, u), u)
                b = F(m*ui*pow(y+l, -1, r)-v*ui*y, r)
                after[phase(a+b)] += weights[l]
            assert dict(before) == dict(after)
            diag += 1
    abstract = {(l, y): (l*y+3*l+2*y)%7-3 for l,y in cells}
    energy = sum(x*x for x in abstract.values())
    for shifts in ((0,), (-2, 1), (-3, 0, 2), tuple(range(-u, u+1))):
        for jagged in (False, True):
            s = sum(abs(x * abstract.get((l+t, y), 0))
                    for (l,y),x in abstract.items() for t in shifts
                    if not jagged or (l+2*t+3*y)%5)
            assert s <= len(shifts)*energy
            marked += 1

best = [F(-1)]*4
corner = 0
for n, vb, ell, eta, a, q in product(*[
    tuple(map(F, p.split())) for p in (
        ".25995 .26005", ".29989 .300185", ".199815 .20006",
        ".06245 .0625", "0 .00262", ".5624 .5625")]):
    s, rho = vb+eta, eta-a
    h, f, v = n+s+q-1, n-ell, s-rho
    c0, j = n+vb, n+vb-ell
    assert f+ell == n and j == f+vb and c0 == n+s-eta
    # B sqrt(C0 F) sqrt(C0^2 P_l R) V H /(C0 N R B V^2).
    w = eta+(c0+f)/2+(2*c0+ell+rho)/2+v+h-(c0+n+rho+eta+2*v)
    assert w == h+(rho-s-eta)/2
    vals = (w, w-F(".0083")/2, w-ell/2, 2*w)
    best = [max(x,y) for x,y in zip(best, vals)]
    corner += 1
assert best == list(map(F, (".0038925", "-.0002575", "-.096015", ".007785")))
print("exact reciprocity", rt, "injective CRT cells", inj,
      "post-Poisson finite routing", diag, "sparse rank-form checks", marked)
print("rational corners", corner, "W baseline / sparse .0083 / physical diagonal / square threshold",
      *best)
