#!/usr/bin/env python3
"""Finite reciprocity, true prime-gate, equality and rational frame checks.

This does not verify any analytic bound or the remaining signed covariance.
"""
from fractions import Fraction as F
from itertools import product
from math import gcd
from random import Random


def unit_inv(x, q):
    return pow(x, -1, q)


def check_reciprocity():
    rng = Random(179129)
    count = 0
    for _ in range(40000):
        v, w, p, r = (rng.randrange(3, 150) for _ in range(4))
        K = rng.randrange(1, 3000)
        h = rng.choice((-11, -5, -1, 1, 7, 12))
        if gcd(v*p, w*r) != 1:
            continue
        lhs = F(K*h*unit_inv(w*r, v*p), v*p)
        rhs = -F(K*h*unit_inv(v*p, w*r), w*r) + F(K*h, v*p*w*r)
        assert (lhs-rhs).denominator == 1
        count += 1
    return count


def check_true_peaks():
    rng = Random(819191)
    unit_peaks = shifted = 0
    for _ in range(10000):
        a = rng.choice((2, 3, 5))
        g = rng.randrange(1, 8)
        w = rng.randrange(12, 190)
        v = w + a*g*rng.randrange(1, 14)
        p, r, pp, rr = rng.sample((13, 17, 19, 23, 29, 31, 37), 4)
        A = rng.randrange(1, 7000)
        K = A*a*g
        if gcd(v, w) != 1 or gcd(K, v*w*p*r*pp*rr) != 1:
            continue
        if gcd(v*w, p*r*pp*rr) != 1:
            continue
        n0 = K*unit_inv(w*r, v) % v
        for j in (-2, -1, 0, 1, 2):
            n = n0 + v*j
            z = r*n
            assert (w*z-K) % v == 0
            zp = (w*z-K)//v
            assert zp != 0 and z != 0
            assert ((w*r*n-K) % (v*p) == 0) == (zp % p == 0)
            n1 = K*unit_inv(w*rr, v*pp) % (v*pp) - 2*v*pp
            Z = rr*n1
            Zp = (w*Z-K)//v
            assert (w*Z-K) % (v*pp) == 0
            assert Zp != 0 and Z != 0
            assert (Z-z) % v == 0
            j0 = (Z-z)//v
            assert Zp-zp == w*j0
            unit_peaks += 1
            shifted += int(j0 != 0)
    return unit_peaks, shifted


def check_zero_and_equality():
    primes = (5, 7, 11, 13)
    digits = (-2, -1, 1, 2)
    zeros = 0
    for labels in product(primes, repeat=4):
        if any(labels.count(p) == 1 for p in labels):
            for h in product(digits, repeat=4):
                assert F(h[0], labels[0])+F(h[1], labels[1]) != (
                    F(h[2], labels[2])+F(h[3], labels[3]))
        else:
            zeros += sum(
                F(h[0], labels[0])+F(h[1], labels[1]) ==
                F(h[2], labels[2])+F(h[3], labels[3])
                for h in product(digits, repeat=4)
            )
    graphs = 0
    for p, r, pp, rr in product(primes, repeat=4):
        if p == r or pp == rr:
            continue
        edges = (p == pp, r == rr, p == rr, r == pp)
        aligned = edges[0] and edges[1]
        reversed_pair = edges[2] and edges[3]
        assert aligned + reversed_pair <= 1
        assert sum(edges) - aligned - reversed_pair == int(any(edges))
        graphs += 1
    return zeros, graphs


def check_corners():
    R = lambda x: F(x, 1000000)
    axes = ((149950, 150050), (259950, 260050),
            (199815, 200060), (562400, 562500))
    vals = []
    for xs in product(*axes):
        x, y, d, q = map(R, xs)
        n, c = x+y, x+y+d
        f, h = c-q, c+q-1
        assert h < d
        vals.append((f/2+h-3*d/2, f/2+2*h-n/2-d, h-2*d,
                     f+2*h+c/2-n-2*d))
    res = tuple(max(t) for t in zip(*vals))
    assert res == tuple(map(R, (-103600, -35960, -227215, -112160)))
    return len(vals), res


if __name__ == "__main__":
    print("reciprocity:", check_reciprocity())
    print("unit peaks and nonzero shifts:", check_true_peaks())
    print("rational zeros and equality graphs:", check_zero_and_equality())
    n, corners = check_corners()
    print("correlated corners:", n, tuple(float(x) for x in corners))
