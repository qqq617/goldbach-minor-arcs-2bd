#!/usr/bin/env python3
"""Arithmetic/finite checks for the native J transported right-frequency slit."""
from collections import Counter
from fractions import Fraction as F
from itertools import product


def klo(a, b, r):
    return Counter((a*pow(x, -1, r)+b*x) % r for x in range(1, r))


nt = nq = na = 0
for r in (5, 7, 11, 13, 17, 19):
    for u, v, m in product(range(1,r), range(r), range(r)):
        inv = pow(u, -1, r)
        v0 = v*inv*inv % r
        assert klo(m*inv, -v*inv, r) == klo(m, -v0, r)
        nt += 1
    for g, gp, v0 in product(range(1,r), repeat=3):
        a = v0*(pow(g, -1, r)-pow(gp, -1, r)) % r
        assert (a == 0) == (g == gp)
        na += 1
    for a, b in product(range(1,r), range(r)):
        counts = Counter((a*(x*x-y*y)+b*(x-y)) % r
                         for x,y in product(range(r), repeat=2))
        assert counts[0] == 2*r-1
        assert all(counts[t] == r-1 for t in range(1,r))
        # Cyclotomic evaluation for the squared complete Gauss modulus.
        assert counts[0]-counts[1] == r
        nq += 1

ceil = {}
corners = 0
for n,r,ell,b,a,q in product(*[tuple(map(F,s.split())) for s in (
        ".25995 .26005", ".29989 .300185", ".199815 .20006",
        ".06245 .0625", "0 .00262", ".5624 .5625")]):
    ss=r+b
    p=b-a
    v=ss-p
    h=n+ss+q-1
    f=n-ell
    d=3*v+h-b
    c0=n+r
    H = F(".0115")
    raw=h+(p-ss-b)/2
    E=n+2*r+H+2*p+max(2*n,d)
    E0=n+r+2*p+max(2*n,d)
    E0_non=n+2*r+2*p+max(2*n,d-r)
    Ebase=3*c0+p
    # Relative first-positive-factor costs M/V_b and F/V_b.
    nonzero=H-r+E-Ebase
    assert nonzero==2*H+p+max(2*n,d)-2*n-2*r
    zero=f-r+E0-Ebase
    zero_non=f-r+E0_non-Ebase
    vals=dict(gauss=r/2+f-n, nonzero=raw+nonzero/2,
              zero=raw+zero/2, zero_non=raw+zero_non/2,
              small_g=raw-3*F(".003")/2,
              initial_zero=b+h-v, initial_shape=3*h/2-n-p)
    for k,x in vals.items():
        ceil[k]=max(x,ceil.get(k,-1))
    corners += 1

assert ceil["gauss"] < F("-.049")
assert ceil["nonzero"] == F("-.0006375")
assert ceil["zero"] == ceil["zero_non"] == F("-.1321125")
assert ceil["small_g"] == F("-.0006075")
assert ceil["initial_zero"] < 0 and ceil["initial_shape"] < 0
print("transported Kloosterman phase counts", nt, "quadratic Gauss exact squares",
      nq, "g-distinctness", na)
print("rational corners", corners, "exponents", {k:str(v) for k,v in ceil.items()})
