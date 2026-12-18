#!/usr/bin/env python3
"""Exact finite product-center and correlated-frame checks; not an analytic proof."""
from fractions import Fraction as F
from itertools import product
from math import gcd, isqrt
from random import Random


def prime(n):
    return n >= 2 and all(n % d for d in range(2, isqrt(n)+1))


def field_root(p, r):
    Q = p*r
    ell = Q+1
    while not prime(ell):
        ell += Q
    for b in range(2, ell):
        t = pow(b, (ell-1)//Q, ell)
        if pow(t, p, ell) != 1 and pow(t, r, ell) != 1:
            return ell, t
    raise AssertionError((p, r))


def test_ap_and_center():
    rng = Random(177618)
    AP = center = 0
    for p, r in ((5, 7), (5, 11), (7, 13), (11, 13)):
        Q = p*r
        ell, root = field_root(p, r)
        invp = pow(p, -1, ell)
        invr = pow(r, -1, ell)
        powers = [pow(root, i, ell) for i in range(Q)]
        for b, c in product(range(r), range(p)):
            both = next(m for m in range(Q) if m % r == b and m % p == c)
            hh = list(range(-min(p, r)+1, min(p, r)))
            hh += [rng.randrange(-2*Q, 2*Q) for _ in range(5)]
            for h in hh:
                for d, e in ((1, 0), (p, c), (r, b)):
                    lhs = sum(powers[h*m % Q] for m in range(e, Q, d)) % ell
                    rhs = ((Q//d)*powers[h*e % Q] if h % (Q//d) == 0 else 0) % ell
                    assert lhs == rhs
                    AP += 1
                lhs = sum((((int(m % p == c)-invp)*(int(m % r == b)-invr)
                            *powers[h*m % Q])) for m in range(Q)) % ell
                rhs = powers[h*both % Q] if h % p and h % r else 0
                assert lhs == rhs
                center += 1
    return AP, center


def test_shift_count():
    rng = Random(179195)
    count = 0
    for _ in range(2400):
        r, rr, p, pp = rng.sample((5, 7, 11, 13, 17, 19), 4)
        v, w, K = (rng.randrange(50, 240) for _ in range(3))
        if gcd(v, w) != 1 or gcd(K, v*w) != 1 or gcd(v*w, r*rr*p*pp) != 1:
            continue
        z0 = K*pow(w, -1, v) % v
        zp0 = (w*z0-K)//v
        j = rng.randrange(-22, 23)
        for m in range(-13, 14):
            z, zp = z0+v*m, zp0+w*m
            Z, Zp = z+v*j, zp+w*j
            assert z and zp and Z and Zp
            assert w*z-v*zp == w*Z-v*Zp == K
            assert (z % r == 0) == (m % r == -z0*pow(v, -1, r) % r)
            assert (Z % rr == 0) == (m % rr == (-z0*pow(v, -1, rr)-j) % rr)
            assert (zp % p == 0) == (m % p == -zp0*pow(w, -1, p) % p)
            assert (Zp % pp == 0) == (m % pp == (-zp0*pow(w, -1, pp)-j) % pp)
            count += 1
    return count


def test_corners():
    vals = []
    for ints in product((149950, 150050), (259950, 260050),
                        (199815, 200060), (562400, 562500)):
        x, y, d, q = (F(z, 1000000) for z in ints)
        h = x+y+d+q-1
        vals.append((d-h, 2*(h-d)+F(545, 10000)))
    lower = min(a for a, _ in vals)
    upper = max(b for _, b in vals)
    assert lower == F(274, 10000)
    assert upper == -F(3, 10000)
    return len(vals), lower, upper


if __name__ == "__main__":
    print("AP and product centers:", test_ap_and_center())
    print("true line shift cells:", test_shift_count())
    n, lo, hi = test_corners()
    print("corners:", n, float(lo), float(hi))
