#!/usr/bin/env python3
"""Finite CRT/geometry audit for the Type I simultaneous product class."""

from collections import Counter, defaultdict
from fractions import Fraction as F
from itertools import product
from math import gcd, isqrt


def inv(a, m):
    return pow(a, -1, m)


# Two actual raw products, not reduced rational denominators.
crt = zero_phase = partial = 0
for u, r in product((17, 19, 23), (5, 7, 8, 11, 12)):
    groups = defaultdict(list)
    for a, b in product(range(14, 37), repeat=2):
        q = a * b
        if gcd(q, u * r) == 1:
            groups[q % (u * r)].append((a, b, q))
    for records in groups.values():
        for (a, b, q), (c, d, qp) in product(records, repeat=2):
            if q == qp:
                continue
            assert (q - qp) % (u * r) == 0
            for h1, h2, h3, h4 in product((-2, -1, 1, 2), repeat=4):
                k, kp = h1 * b - h2 * a, h3 * d - h4 * c
                old = k * inv(q, r) - kp * inv(qp, r)
                assert (old % r == 0) == ((k - kp) % r == 0)
                if old % r:
                    continue
                reduced = (k - kp) // r
                raw = k * qp - kp * q
                assert raw % r == 0
                left = ((raw // r) * inv(q * qp, u)) % u
                assert left == reduced * inv(q, u) % u
                crt += 1
                if abs(reduced) < u:
                    assert (left == 0) == (k == kp)
                    zero_phase += 1
                # This also audits the extra left dilation at a sample.
                ell = 2 + (a + 2 * c) % (u - 2)
                x_u = -3 * inv(ell, u)
                assert (x_u * left - x_u * reduced * inv(q, u)) % u == 0
                partial += gcd(c, d) > 1
assert crt > 1000 and zero_phase > 1000 and partial > 100


# Exact affine-coset bound, without a coprime-pair hypothesis.
lattice = zero_vec = nonzero_vec = 0
for r in range(3, 28):
    for c, d in product(range(9, 21), repeat=2):
        if gcd(c * d, r) > 1:
            continue
        root = isqrt(r) + 1
        vectors = [(max(abs(v), abs(w)), v, w)
                   for v, w in product(range(-root, root + 1), repeat=2)
                   if (v or w) and (d * v - c * w) % r == 0]
        lam, v, w = min(vectors)
        assert lam <= root and lam > 0
        delta = d * v - c * w
        if delta == 0:
            assert gcd(c, d) * lam >= max(c, d)
            zero_vec += 1
        else:
            assert delta % r == 0
            nonzero_vec += 1
        for h in (1, 2, 4, 7, 11):
            counts = Counter((d * s - c * t) % r
                             for s, t in product(range(-h, h + 1), repeat=2))
            upper = (1 + 4 * h * lam // r) * (1 + 2 * h // lam)
            for count in counts.values():
                assert count <= upper
                lattice += 1
assert zero_vec and nonzero_vec


# Rank-one exact k comparison and the summed denominator gcd bound.
rank_one = 0
for c, d in product(range(7, 23), repeat=2):
    g = gcd(c, d)
    # Makes sense also for caps larger than the denominator.
    for h in (1, 4, 8, 15, 25):
        counts = Counter(d * s - c * t
                         for s, t in product(range(-h, h + 1), repeat=2))
        assert max(counts.values()) <= 1 + 2 * h * g // max(c, d)
        rank_one += len(counts)
for x in range(2, 51):
    exact = sum(gcd(a, b) for a, b in product(range(1, x + 1), repeat=2))
    multiples = sum(d * (x // d) ** 2 for d in range(1, x + 1))
    assert exact <= multiples <= x * x * sum(F(1, d) for d in range(1, x + 1))


names = ('large/1', 'large/H/L', 'large/H²/R', 'small/nonzero',
         'small/zero', 'same numerator')
actual = {name: F(-9) for name in names}
cuts = F('0.030')
for q, n, p in product(map(F, ('0.5624', '0.5625')),
                       map(F, ('0.28995', '0.29005')),
                       map(F, ('0.262265', '0.26306'))):
    sigma, f = q - p, n - p
    h = 2*q + f - 1
    assert h + f < min(n, sigma) and cuts < sigma
    at_zero = None
    for w in (F(0), f):
        start = h - (sigma + f)/2 - 2*w
        one = w + sigma - p - n/2
        vals = (one, one + h - cuts, one + 2*h + w - sigma,
                2*w + 2*cuts + h - p - n/2,
                w + cuts + h - p - n/2, w + sigma - n)
        exps = tuple(start + v/2 for v in vals)
        if w == 0:
            at_zero = exps
        else:
            assert all(a < b for a, b in zip(exps, at_zero))
        for name, exponent in zip(names, exps):
            actual[name] = max(actual[name], exponent)
expected = tuple(map(F, ('-0.0647525', '-0.00336', '-0.062085',
                         '-0.1084775', '-0.1234775', '-0.0061325')))
assert tuple(actual.values()) == expected
print(f"{crt} CRT matches ({zero_phase} in-scale left-axis tests, "
      f"{partial} noncoprime last denominator pairs)")
print(f"{lattice} affine lattice counts ({nonzero_vec} nonzero shortest "
      f"integers, {zero_vec} exact-zero shortest integers)")
print(f"{rank_one} exact rank-one value counts and 49 summed-gcd checks")
print("16 correlated corners:", ", ".join(f"{k}={float(v):.7f}"
                                          for k, v in actual.items()))
