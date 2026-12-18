#!/usr/bin/env python3
"""Exact CRT, field centers, short determinant, and correlated corner checks."""
from fractions import Fraction as F
from itertools import product
from math import gcd, prod


def canon(v):
    return tuple(x - v[-1] for x in v[:-1])


def conv(v, w):
    r = len(v)
    out = [0]*r
    for i, x in ((i,x) for i,x in enumerate(v) if x):
        for j, y in ((j,y) for j,y in enumerate(w) if y):
            out[(i+j)%r] += x*y
    return out


def local_center(r, f, n, z):
    v = [0] * r
    if z % r:
        v[f*n*pow(z, -1, r) % r] += r-1
        v[0] -= r*(n % r == 0)-1
    return v


fourier_cases = 0
for r in (3, 5, 7, 11, 13):
    for f, n, nu in product(range(1, r), range(r), range(r)):
        got = [0] * r
        for z in range(1, r):
            cz = local_center(r, f, n, z)
            for i, a in enumerate(cz):
                got[(i+f*nu*z) % r] += a
        expected = [0]*r
        for z in range(1, r):
            expected[f*(nu*z+n*pow(z, -1, r)) % r] += r-1
        expected[0] -= (r*(nu == 0)-1)*(r*(n == 0)-1)
        assert canon(got) == canon(expected)
        if not n or not nu:
            assert not any(canon(got))
        fourier_cases += 1

crt_cases = 0
for primes in ((3, 5, 7), (5, 7, 3), (5, 7, 11)):
    c = prod(primes)
    for n, D1 in product(range(0, 2*c, 13), range(1, 2*c, 7)):
        # Work as cyclic polynomials in e_c with integer numerator;
        # equality of the lifted vectors is stronger than equality at a root.
        whole = [0]*c
        whole[0] = 1
        for r in primes:
            v = [0]*c
            inv = pow(c//r, -1, r)
            for i, a in enumerate(local_center(r, inv, n, D1)):
                v[i*(c//r)] += a
            whole = conv(whole, v)
        if gcd(D1, c) != 1:
            assert not any(whole)
            continue
        expanded = [0]*c
        for mask in product((0, 1), repeat=3):
            keep = prod(r for i, r in enumerate(primes) if not mask[i])
            cut = c//keep
            mult = prod(-(r*(n % r == 0)-1) if mask[i] else r-1
                        for i, r in enumerate(primes))
            f = n*pow(cut*D1, -1, keep) % keep if keep > 1 else 0
            expanded[f*cut] += mult
        assert whole == expanded
        crt_cases += 1

digit_cases = 0
for s, t, H, L in product((11, 13, 17), (19, 23, 29), (2, 3, 4), (5, 7, 31, 37)):
    seen = set()
    unit = gcd(s*t, L) == 1
    assert 2*H < min(s, t)
    for h, hp in product(range(-H, H+1), repeat=2):
        J = h*t-hp*s
        if not J:
            assert not h and not hp
        if h and hp and J % L == 0:
            u = J//L
            assert u and u not in seen
            if unit:
                assert gcd(u, s*t) == 1
            seen.add(u)
        digit_cases += 1
    assert len(seen) <= 2*(H*(s+t)//L)

xs = [F("0.14995"), F("0.15005")]
ys = [F("0.25995"), F("0.26005")]
ds = [F("0.199815"), F("0.200060")]
qs = [F("0.5624"), F("0.5625")]

rows = []
for x, y, delta, qgeom in product(xs, ys, ds, qs):
    n, p = x+y, F(".018")
    c = n+delta
    f, h = c-qgeom, c+qgeom-1
    rows.append({
        "double_X_D": 2*h-x-delta,
        "double_X_Y": 2*h-x-y,
        "double_Y_D": 2*h-y-delta,
        "zero_digit": 2*f-y,
        "harmonic_same_X": 2*f+h-2*x,
        "harmonic_distinct_X_empty": h-delta,
        "harmonic_distinct_D": f+h+2*y-delta-c,
        "harmonic_distinct_Y": f+h+2*y-y-c,
        "p_marked_distinct": p/2+3*f/2+h-delta-y/2,
        "p_marked_same": f+h-y,
        "p_marked_same_extra": f+2*h-y-delta,
        "p_marked_LS": 3*y+h-delta-2*n,
        "p_marked_R": x+delta-n,
    })
claims = {
    "double_X_D": "-.004790",
    "double_X_Y": "-.064780",
    "double_Y_D": "-.114790",
    "zero_digit": "-.164530",
    "harmonic_same_X": "-.032020",
    "harmonic_distinct_X_empty": "-.027400",
    "harmonic_distinct_D": "-.069800",
    "harmonic_distinct_Y": "-.129790",
    "p_marked_distinct": "-.076885",
    "p_marked_same": "-.039730",
    "p_marked_same_extra": "-.067130",
    "p_marked_LS": "-.067350",
    "p_marked_R": "-.059890",
}
for label, expected in claims.items():
    actual = max(row[label] for row in rows)
    assert actual == F(expected), (label, actual, expected)
    print(f"{label}: {float(actual):+.6f}")
print(f"Passed {fourier_cases:,} exact field transforms, {crt_cases:,} CRT expansions, "
      f"{digit_cases:,} determinant checks, and {len(rows)} corners.")
