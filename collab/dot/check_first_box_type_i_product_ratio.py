#!/usr/bin/env python3
"""Exact arithmetic audit for short rational product ratios."""

from collections import Counter, defaultdict
from fractions import Fraction as F
from itertools import product
from math import gcd, isqrt

def inv(a, m):
    return pow(a, -1, m)

crt = good_left = equal_axis = exact_delta = negative_a = 0
for u, r in product((17, 19, 23), (5, 7, 8, 11, 12)):
    modulus = u * r
    groups = defaultdict(list)
    for s1, s2 in product(range(12, 32), repeat=2):
        q = s1 * s2
        if gcd(q, modulus) == 1:
            groups[q % modulus].append((s1, s2, q))
    for a, d in product((-3, -2, -1, 1, 2, 3), (1, 2, 3)):
        if gcd(abs(a), d) > 1 or gcd(a * d, modulus) > 1:
            continue
        for idx, tuples in groups.items():
            want = a * idx * inv(d, modulus) % modulus
            for (s1, s2, q), (s3, s4, qp) in product(tuples, groups.get(want, ())):
                delta = a * q - d * qp
                assert delta % modulus == 0
                if delta == 0:
                    assert a > 0 and q % d == 0 and qp % a == 0
                    assert q // d == qp // a == gcd(q, qp)
                    exact_delta += 1
                    continue
                for h1, h2, h3, h4 in product((-2, -1, 1, 2), repeat=4):
                    k, kp = h1*s2 - h2*s1, h3*s4 - h4*s3
                    raw = k*qp - kp*q
                    diff = a*k - d*kp
                    assert (raw % r == 0) == (diff % r == 0)
                    if raw % r:
                        continue
                    j = diff // r
                    left = (raw // r) * inv(q*qp, u) % u
                    assert left == j * inv(d*qp, u) % u
                    crt += 1
                    negative_a += a < 0
                    if abs(j) < u:
                        assert (left == 0) == (a*k == d*kp)
                        good_left += 1
                    if j == 0 and k:
                        assert k % d == 0
                        tau = k // d
                        assert kp % tau == 0 and kp // tau == a
                        equal_axis += 1
assert crt > 1000 and good_left > 1000 and equal_axis and exact_delta and negative_a

# Last-row AP and divisor-summed gcd control. Use both signs of h.
tail = 0
for t in range(1, 125):
    dn = sum(t % d == 0 for d in range(1, t + 1))
    for v, h in product((7, 12, 17), (2, 3, 7)):
        hs = list(range(-h, 0)) + list(range(1, h + 1))
        assert sum(gcd(abs(i), t) for i in hs) <= 2*h*dn
        count = sum((i*b-j*a) % t == 0
                    for i, j in product(hs, repeat=2)
                    for a in range(v, 2*v+1)
                    for b in range(v, 2*v+1))
        up = (v+1)*len(hs)*sum(1 + v*gcd(i, t)//t for i in hs)
        assert count <= up
        tail += 1

# First-row harmonic bound, keeping genuinely unequal sizes/signs.
harm = 0
for v, h in product((7, 11, 17), (2, 3, 5)):
    hs = list(range(-h, 0)) + list(range(1, h+1))
    total = F(0)
    coefficient = 0
    for i, j in product(hs, repeat=2):
        counts = Counter(i*b-j*a for a in range(v, 2*v+1) for b in range(v, 2*v+1))
        up = 1 + v*gcd(i,j)//max(abs(i),abs(j))
        assert max(counts.values()) <= up
        coefficient += up
        total += sum(F(multiplicity, abs(k)) for k, multiplicity in counts.items() if k)
        harm += len(counts)
    assert total <= 2*coefficient*sum(F(1,k) for k in range(1, 4*v*h+1))

l, t = F('0.100'), F('0.038')
actual = [F(-10)]*6
for q, n, p in product(map(F, ('0.5624', '0.5625')),
                       map(F, ('0.28995', '0.29005')),
                       map(F, ('0.262265', '0.26306'))):
    sigma, f = q-p, n-p
    h = 2*q+f-1
    assert 2*sigma-t > F('0.470')
    assert h+t+f < n and h+f < sigma and t < min(h, n, sigma-f)
    assert l < sigma and l < (sigma-f)/2
    before = None
    for w in (F(0), f):
        start = h-(sigma+f)/2-2*w
        a = w+sigma-p-n/2
        ratios = (a+2*t, a+h-l+2*t, a+2*h+w-sigma+2*t,
                  2*w+2*l+h-p-n/2+2*t, w+l+h-p-n/2+2*t,
                  w+2*h-n)
        vals = [start+r/2 for r in ratios]
        if w == 0:
            before = vals
        else:
            assert all(y < x for x,y in zip(before, vals))
        actual = [max(x,y) for x,y in zip(actual, vals)]
expected = list(map(F, ('-.0267525', '-.0003600', '-.0240850',
                        '-.0004775', '-.0504775', '-.0034650')))
assert actual == expected
print(f"{crt} CRT matches ({good_left} in-scale left-axis tests, {equal_axis} "
      f"nonzero exact-axis lifts, {negative_a} negative-a matches), "
      f"{exact_delta} exact-product gcd checks")
print(f"{tail} tail AP counts and {harm} first-row rank-one counts")
print("16 correlated corners:", ", ".join(f"{float(x):.7f}" for x in actual))
