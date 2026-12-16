#!/usr/bin/env python3
"""Finite algebra and exact affine exponent checks, not a proof of Weil."""
from collections import Counter, defaultdict
from fractions import Fraction as Q
from itertools import product
from math import tau
import cmath


def leg(a, p):
    a %= p
    if not a:
        return 0
    return 1 if pow(a, (p - 1) // 2, p) == 1 else -1


def e(t):
    return cmath.exp(1j * tau * t)


def weight(h, n):
    if max(abs(h), abs(n)) > 3:
        return 0
    return (4 - abs(h)) * (4 - abs(n)) + 1j * (h - n)


def fd(d):
    return 0 if abs(d) > 3 or not d else e(d / 7)


cases = 0
for p, q, V, B in [(43, 47, 3, 2), (73, 79, 4, 3), (101, 103, 5, 4)]:
    assert 4 * V * B < min(p, q)
    for sp, sq in [(0, 0), (p - 2, q - 4), (7, 11), (p // 2, q // 2)]:
        mu = Counter()
        h_lifts, n_lifts = defaultdict(set), defaultdict(set)
        for t, h, n in product(range(1, B + 1), range(-V, V + 1), range(-V, V + 1)):
            x, y = ((h + sp) * pow(t, -1, p) % p, (n + sq) * pow(t, -1, q) % q)
            mu[x, y] += 1
            for a in range(1, 4):
                assert leg(h + sp + a * t, p) == leg(t, p) * leg(x + a, p)
                assert leg(n + sq + a * t, q) == leg(t, q) * leg(y + a, q)
                assert fd((n + a * t) - (h + a * t)) == fd(n - h)
                cases += 1
        for t, j, h, h2 in product(range(1, B + 1), range(1, B + 1),
                                    range(-V, V + 1), range(-V, V + 1)):
            if ((h + sp) * j - (h2 + sp) * t) % p == 0:
                h_lifts[t, j].add(h * j - h2 * t)
            if ((h + sq) * j - (h2 + sq) * t) % q == 0:
                n_lifts[t, j].add(h * j - h2 * t)
        assert all(len(z) == 1 for z in list(h_lifts.values()) + list(n_lifts.values()))
        assert sum(mu.values()) == (2 * V + 1) ** 2 * B
        assert sum(m*m for m in mu.values()) <= 20 * V * V * B
        if sp == sq == 0:
            assert mu[(0, 0)] >= B

# The amplitude shifts, admissible F only contains the difference, and the
# additive modulation of the new point acquires the +at(θ+ϑ) factor.
p, q, sp, sq = 43, 47, 17, 31
for a, t in product(range(1, 4), range(1, 3)):
    at = a*t
    theta, vartheta = 3/17, -5/19
    src = sum(weight(h, n)*fd(n-h)*e(theta*h+vartheta*n+at*(theta+vartheta))
              *leg(h+sp+at, p)*leg(n+sq+at, q)
              for h, n in product(range(-3, 4), repeat=2))
    dst = sum(weight(h-at, n-at)*fd(n-h)*e(theta*h+vartheta*n)
              *leg(h+sp, p)*leg(n+sq, q)
              for h, n in product(range(at-3, at+4), repeat=2))
    assert abs(src-dst) < 1e-10

# A singleton has exponent ±1 in the rational function used at both primes.
for L, k in [(3, 2), (3, 3), (4, 4)]:
    no_singleton = 0
    for a in product(range(L), repeat=2*k):
        multiplicity = Counter(a)
        single = [j for j in multiplicity if multiplicity[j] == 1]
        if single:
            exponents = Counter(a[:k])
            exponents.subtract(a[k:])
            assert all(abs(exponents[j]) == 1 for j in single)
        else:
            no_singleton += 1
            assert len(multiplicity) <= k
    assert no_singleton <= (2*k)**(2*k) * L**k


def exps(v, sigma, l, b, k, mod):
    return (v+b-sigma, l+b-v,
            ((sigma+l*mod)-2*v-b)/(2*k),
            ((2*sigma+l*mod)-2*v-b-k*l)/(2*k))

vertices = list(product([Q('.28995'), Q('.29005')],
                        [Q('.29989'), Q('.300185')],
                        [Q('.5624'), Q('.5625')],
                        [Q(0), Q('.0027')]))
for l, b, k, mod, expected in [
        (Q('.0751'), Q('.064'), 4, 0,
         (Q('-.08554'), Q('-.00835'), Q('-.007339375'), Q('-.00736625'))),
        (Q('.0376'), Q('.10'), 8, 1,
         (Q('-.04954'), Q('-.00985'), Q('-.0035696875'), Q('-.003608125')))]:
    values = [exps(1-z-q+low, sigma, l, b, k, mod) for z, sigma, q, low in vertices]
    assert tuple(map(max, zip(*values))) == expected
print(f'{cases} exact affine shifts, multiplicity/Weil gates, and {2*len(vertices)} exact corners')

