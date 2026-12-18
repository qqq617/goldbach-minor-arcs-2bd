#!/usr/bin/env python3
"""Exact local algebra and closed-frame arithmetic; not an analytic proof."""
from fractions import Fraction as F
from itertools import product
from math import gcd


def canonical(v):
    """Represent a cyclic prime-root sum in the basis of degrees 0,...,p-2."""
    return tuple(x - v[-1] for x in v[:-1])


def centered_local(p, a, b):
    c_a = p * (a % p == 0) - 1
    c_b = p * (b % p == 0) - 1
    v = [0] * p
    for x in range(1, p):
        v[(a * x + b * pow(x, -1, p)) % p] += p - 1
    v[0] -= c_a * c_b
    return canonical(v)


def mellin_primitive_collapsed(p, a, b):
    # Orthogonality of all multiplicative characters minus the principal.
    v = [0] * p
    for x, y in product(range(1, p), repeat=2):
        v[(x + y) % p] += (p - 1) * (x * y % p == a * b % p) - 1
    return canonical(v)


local_tests = 0
for p in (3, 5, 7, 11, 13, 17, 19, 23):
    for a, b in product(range(p), repeat=2):
        expected = (mellin_primitive_collapsed(p, a, b)
                    if a and b else (0,) * (p - 1))
        assert centered_local(p, a, b) == expected
        if a:
            assert F(p * (b == 0) - 1, -(p - 1)) == (
                F(1, p - 1) - F(p, p - 1) * (b == 0))
        local_tests += 1

# Cyclic coefficient layer for the two different Poisson inverses.
# First layer completes all ν mod dL and selects physical D1 divisible by d.
# Second layer removes ν=d μ and has a 1/d scalar, no d gate on D1.
return_tests = 0
for d, q, p in ((3, 5, 7), (5, 3, 7), (7, 11, 13), (11, 7, 13)):
    L, c = q * p, d * q * p
    for z in range(1, L):
        if gcd(z, L) != 1:
            continue
        # e_L(ν * dbar * z) = e_c(ν * (d dbar z)).
        selected = d * (pow(d, -1, L) * z % L)
        for D1 in range(-1, c + 1):
            gate_A = int((D1 - selected) % c == 0)
            gate_B = F(int((D1 - z) % L == 0), d)
            assert gate_A == int(D1 % d == 0 and (D1 - z) % L == 0)
            if gate_A:
                Dtilde = D1 // d
                assert pow(d * z, -1, L) == pow(d * d * Dtilde, -1, L)
            if gate_B:
                assert pow(d * z, -1, L) == pow(d * D1, -1, L)
            expected = (1 - F(1, d) if gate_A else -F(1, d) if gate_B else 0)
            assert gate_A - gate_B == expected
            return_tests += 1

xs = [F("0.14995"), F("0.15005")]
ys = [F("0.25995"), F("0.26005")]
ds = [F("0.199815"), F("0.200060")]
qs = [F("0.5624"), F("0.5625")]

rows = []
for x, y, delta, qgeom in product(xs, ys, ds, qs):
    n = x + y
    f, h = n + delta - qgeom, n + delta + qgeom - 1
    rows.append({
        "multiple_Y": 2*f + h - 2*x,
        "second_Y": 2*f + h - 3*x,
        "second_X": 2*f + h - 2*y,
        "h_zero": 2*f - y,
        "double_principal": 2*h - n - delta/2,
        "rank_Y": F(3, 2)*y + 2*h - n - 2*delta,
        "rank_X": F(3, 2)*x + 2*h - n - 2*delta,
        "HS_over_L_Y": h - delta,
        "H_over_L_X": h - x - delta,
        "D_over_Y": delta - y,
    })
claims = {
    "multiple_Y": "-.032020",
    "second_Y": "-.182070",
    "second_X": "-.252020",
    "h_zero": "-.164530",
    "double_principal": "-.164810",
    "rank_Y": "-.074825",
    "rank_X": "-.239825",
    "HS_over_L_Y": "-.027400",
    "H_over_L_X": "-.177450",
    "D_over_Y": "-.059890",
}
for label, want in claims.items():
    actual = max(row[label] for row in rows)
    assert actual == F(want), (label, actual, want)
    print(f"{label}: {float(actual):+.6f}")
print(f"Passed {local_tests:,} exact local and {return_tests:,} lift checks; {len(rows)} corners.")
