#!/usr/bin/env python3
"""Finite checks of the native quotient, signs, marker congruences, and corners."""
from fractions import Fraction as F
from itertools import product
from math import gcd
from random import Random


def check_line_and_phi():
    rng = Random(49138)
    n = shift = one_own = u_mark = j_mark = 0
    for _ in range(10000):
        a = rng.choice((2, 3, 5))
        g = rng.randrange(1, 6)
        u = rng.randrange(1, 25)
        w = rng.randrange(15, 330)
        v = w+a*g*u
        A = rng.randrange(20, 7000)
        K = A*a*g
        if gcd(v, w) != 1 or gcd(K, v*w) != 1:
            continue
        p, r = rng.sample((7, 11, 13, 17, 19, 23), 2)
        if gcd(v*w*A, p*r) != 1:
            continue
        D, B, M = rng.randrange(7, 36), rng.randrange(10, 25), rng.randrange(50, 500)
        P = F(3*a, 4)
        H = F(B*D**2, M)
        M1, B1, k = P*M, P*B, a*u
        t = H*M1/(k*p*r)
        b = F(a*A, v*k*p*r)*H
        assert B1*D**2/(H*M1) == 1
        z0 = K*pow(w, -1, v) % v
        zp0 = (w*z0-K)//v
        for m in (-2, 1, 5, 7, 21):
            z, zp = z0+v*m, zp0+w*m
            assert z and zp
            assert (z-zp) % (a*g) == 0
            y = (z-zp)//(a*g)
            assert v*y-u*z == w*y-u*zp == A
            assert y == (A+u*z)//v
            xi = -F(z, v*p*r)*H
            assert (b-xi)/t == F(a*y, M1)
            j = rng.randrange(-22, 23)
            Z, Zp, Y = z+v*j, zp+w*j, y+u*j
            assert Z and Zp
            assert v*Y-u*Z == w*Y-u*Zp == A
            assert (z % r == 0) == (m % r == -z0*pow(v, -1, r) % r)
            assert (zp % p == 0) == (m % p == -zp0*pow(w, -1, p) % p)
            if y % p == 0 and u % p:
                assert zp % p
                one_own += 1
            if y % r == 0 and u % r:
                assert z % r
                one_own += 1
            if u % p == 0:
                assert y % p != 0
                u_mark += 1
            if u % r == 0:
                assert y % r != 0
                u_mark += 1
            if j and j % p == 0:
                assert Zp % p == zp % p
                j_mark += 1
            if j and j % r == 0:
                assert Z % r == z % r
                j_mark += 1
            n += 1
            shift += bool(j)
    assert min(one_own, u_mark, j_mark)
    return n, shift, one_own, u_mark, j_mark


def check_corners():
    values = []
    for c in product((149950, 150050), (259950, 260050),
                     (199815, 200060), (562400, 562500)):
        x, y, d, q = map(lambda z: F(z, 1000000), c)
        h = x+y+d+q-1
        assert 2*d-h > d  # J has more than D points
        values.append((h-d, -d))
    out = tuple(max(xs) for xs in zip(*values))
    assert out == (F(-27400, 1000000), F(-199815, 1000000))
    return len(values), tuple(float(x) for x in out)


if __name__ == "__main__":
    print("quotient/test, shifts, own y, u marks, j marks:", check_line_and_phi())
    print("closed corners:", check_corners())
